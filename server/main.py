"""AniDeck Cloud Backend Server (FastAPI + Uvicorn + SQLite).

Deployable in 2 clicks on Render (via render.yaml) or run locally:
    uvicorn server.main:app --host 0.0.0.0 --port 8000

Endpoints:
  Public:
    GET  /                              AniDeck Public Website (served from docs/ or website/)
    GET  /health                        Health check (for Render & UptimeRobot keep-warm pings)
    GET  /api/catalog                   Full AniDeck-compatible catalog JSON (with live downloads)
    GET  /api/wallpapers                Search, filter, paginate & sort (trending/downloads/default)
    GET  /api/wallpapers/{id}/download  Tracked download counter -> 302 redirect to GitHub CDN ZIP
    GET  /api/download/app              Tracked AniDeck Windows ZIP download -> 302 redirect
    GET  /api/trending                  Top trending wallpapers & top categories
    GET  /api/stats                     Live public metrics
    GET  /api/version                   Auto-update version check endpoint
  Admin (Header: X-Admin-Token):
    GET  /admin                         Liquid-Glass Admin Dashboard UI
    GET  /api/admin/overview            Full analytics, top wallpapers, recent events, release info
    POST /api/admin/refresh-catalog     Force sync catalog.json from GitHub Releases
    POST /api/admin/wallpapers          Add or update a custom wallpaper entry
    POST /api/admin/wallpapers/{id}/hide  Hide/unhide a wallpaper in catalog
    DELETE /api/admin/wallpapers/{id}   Delete a custom wallpaper
    PUT  /api/admin/release             Update latest app version / download URL / release notes
"""
from __future__ import annotations

import hashlib
import os
import secrets
import threading
import time
from collections import Counter
from typing import Any, Dict, List, Optional

import httpx
from fastapi import Depends, FastAPI, Header, HTTPException, Query, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, HTMLResponse, JSONResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from .db import AniDeckDB

SERVER_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT_DIR = os.path.dirname(SERVER_DIR)

UPSTREAM_CATALOG_URL = os.environ.get(
    "ANIDECK_UPSTREAM_CATALOG",
    "https://github.com/Dhivyan738/anideck-wallpapers/releases/download/catalog/catalog.json",
)
ADMIN_TOKEN = os.environ.get("ANIDECK_ADMIN_TOKEN", "anideck-local-admin")
DB_PATH = os.environ.get("ANIDECK_DB_PATH", os.path.join(SERVER_DIR, "data", "anideck.db"))
CATALOG_TTL_SEC = int(os.environ.get("ANIDECK_CATALOG_TTL", "1800"))

# Locate public website folder: Render repo uses `<root>/docs`, local dev uses `D:\WallDeck\website`
def _find_web_dir() -> Optional[str]:
    for cand in [
        os.environ.get("ANIDECK_WEB_DIR", ""),
        os.path.join(ROOT_DIR, "docs"),
        os.path.join(ROOT_DIR, "website"),
        r"D:\WallDeck\website",
    ]:
        if cand and os.path.isfile(os.path.join(cand, "index.html")):
            return cand
    return None

WEB_DIR = _find_web_dir()
START_TIME = time.time()
db = AniDeckDB(DB_PATH)

SEARCH_ALIASES: Dict[str, List[str]] = {
    "jjk": ["jujutsu kaisen", "gojo", "sukuna", "yuji", "yuta", "choso"],
    "aot": ["attack on titan", "eren", "levi", "mikasa"],
    "snk": ["attack on titan", "eren", "levi"],
    "op": ["one piece", "luffy", "zoro", "shanks"],
    "ds": ["demon slayer", "tanjiro", "giyu", "shinobu", "rengoku"],
    "kny": ["demon slayer", "tanjiro", "giyu"],
    "sl": ["solo leveling", "jinwoo", "igris", "iron"],
    "solo": ["solo leveling", "jinwoo", "igris", "iron"],
    "dbz": ["dragon ball", "goku", "vegeta"],
    "dbs": ["dragon ball", "goku", "vegeta"],
    "mha": ["my hero academia", "deku", "bakugo", "all for one"],
    "hxh": ["hunter x hunter", "killua", "gon"],
    "csm": ["chainsaw man", "denji", "makima"],
    "wistoria": ["wistoria: wand and sword"],
    "tensura": ["tensura (slime)", "slime", "rimuru"],
    "slime": ["tensura (slime)"],
    "gs": ["goblin slayer"],
    "sakamoto": ["sakamoto days"],
    "jigokuraku": ["hell's paradise"],
    "wb": ["wind breaker"],
    "winbre": ["wind breaker"],
    "mashle": ["mashle"],
}


class CatalogCache:
    def __init__(self) -> None:
        self._lock = threading.RLock()
        self.items: List[Dict[str, Any]] = []
        self.by_id: Dict[str, Dict[str, Any]] = {}
        self.last_sync: float = 0.0
        self.last_error: str = ""

    def ensure_loaded(self, force: bool = False) -> None:
        with self._lock:
            now = time.time()
            if not force and self.items and (now - self.last_sync) < CATALOG_TTL_SEC:
                return
        try:
            with httpx.Client(follow_redirects=True, timeout=30.0) as client:
                resp = client.get(UPSTREAM_CATALOG_URL, headers={"User-Agent": "AniDeck-Cloud/1.2"})
                resp.raise_for_status()
                data = resp.json()
            raw_items = data.get("items") or data.get("wallpapers") or []
            cleaned = [it for it in raw_items if isinstance(it, dict) and it.get("id")]
            with self._lock:
                self.items = cleaned
                self.by_id = {it["id"]: it for it in cleaned}
                self.last_sync = time.time()
                self.last_error = ""
        except Exception as e:
            with self._lock:
                self.last_error = str(e)

    def merged_items(self, include_hidden: bool = False, public_base: str = "") -> List[Dict[str, Any]]:
        self.ensure_loaded(force=False)
        counts = db.get_all_download_counts()
        hidden = db.get_hidden_ids()
        custom = db.list_custom_wallpapers()
        custom_map = {c["id"]: c for c in custom}

        with self._lock:
            base_list = list(self.items)

        out: List[Dict[str, Any]] = []
        seen = set()

        # Custom wallpapers first (newest additions appear prominently)
        for c in custom:
            wid = c["id"]
            if not include_hidden and wid in hidden:
                continue
            seen.add(wid)
            row = dict(c)
            row["downloads"] = counts.get(wid, 0)
            row["isCustom"] = True
            row["isHidden"] = wid in hidden
            if public_base and row.get("bundleUrl"):
                row["upstreamBundleUrl"] = row["bundleUrl"]
                row["bundleUrl"] = f"{public_base}/api/wallpapers/{wid}/download"
            out.append(row)

        for it in base_list:
            wid = it["id"]
            if wid in seen or wid in custom_map:
                continue
            if not include_hidden and wid in hidden:
                continue
            row = dict(it)
            row["downloads"] = counts.get(wid, 0)
            row["isCustom"] = False
            row["isHidden"] = wid in hidden
            if public_base and row.get("bundleUrl"):
                row["upstreamBundleUrl"] = row["bundleUrl"]
                row["bundleUrl"] = f"{public_base}/api/wallpapers/{wid}/download"
            out.append(row)
        return out

    def find_upstream_item(self, wid: str) -> Optional[Dict[str, Any]]:
        for c in db.list_custom_wallpapers():
            if c.get("id") == wid:
                return c
        self.ensure_loaded(force=False)
        with self._lock:
            return self.by_id.get(wid)


catalog = CatalogCache()

app = FastAPI(
    title="AniDeck Cloud API",
    version="1.2.0",
    description="Backend API, download tracker, and admin studio for AniDeck Live Anime Wallpaper Studio.",
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
def _startup() -> None:
    threading.Thread(target=catalog.ensure_loaded, daemon=True).start()


def require_admin(x_admin_token: Optional[str] = Header(default=None, alias="X-Admin-Token")) -> None:
    if not x_admin_token or not secrets.compare_digest(x_admin_token.strip(), ADMIN_TOKEN):
        raise HTTPException(status_code=401, detail="Invalid or missing X-Admin-Token header.")


def _public_base(request: Request) -> str:
    return str(request.base_url).rstrip("/")


def _matches_query(item: Dict[str, Any], q: str) -> bool:
    if not q:
        return True
    hay = f"{item.get('title', '')} {item.get('category', '')} {item.get('model', '')} {' '.join(item.get('tags') or [])}".lower()
    if q in hay:
        return True
    for kw in SEARCH_ALIASES.get(q, []):
        if kw in hay:
            return True
    return False


# ---------------------------------------------------------------------------
# Public API Endpoints
# ---------------------------------------------------------------------------

@app.get("/health")
def health() -> Dict[str, Any]:
    return {
        "status": "ok",
        "service": "anideck-cloud",
        "catalogLoaded": len(catalog.items),
        "uptimeSec": int(time.time() - START_TIME),
    }


@app.get("/api/catalog")
def api_catalog(request: Request, track: bool = Query(default=True)) -> Dict[str, Any]:
    """Full AniDeck desktop app compatible catalog endpoint."""
    base = _public_base(request) if track else ""
    items = catalog.merged_items(include_hidden=False, public_base=base)
    return {
        "ok": True,
        "serverName": "AniDeck Cloud",
        "version": db.get_release_info()["version"],
        "count": len(items),
        "items": items,
    }


@app.get("/api/wallpapers")
def api_wallpapers(
    request: Request,
    q: str = Query(default=""),
    category: str = Query(default=""),
    sort: str = Query(default="default"),
    limit: int = Query(default=48, ge=1, le=200),
    offset: int = Query(default=0, ge=0),
) -> Dict[str, Any]:
    items = catalog.merged_items(include_hidden=False, public_base=_public_base(request))
    ql = q.strip().lower()
    catl = category.strip().lower()
    if catl and catl != "all":
        items = [it for it in items if (it.get("category") or "").lower() == catl]
    if ql:
        items = [it for it in items if _matches_query(it, ql)]
    if sort in ("downloads", "trending"):
        items.sort(key=lambda x: (-int(x.get("downloads", 0)), x.get("title", "")))
    elif sort == "title":
        items.sort(key=lambda x: (x.get("title") or "").lower())
    total = len(items)
    return {
        "total": total,
        "limit": limit,
        "offset": offset,
        "items": items[offset : offset + limit],
    }


@app.get("/api/wallpapers/{wid}/download")
def api_download_wallpaper(wid: str):
    """Increment download counter and redirect directly to the fast GitHub CDN ZIP."""
    item = catalog.find_upstream_item(wid)
    if not item or not item.get("bundleUrl"):
        raise HTTPException(status_code=404, detail="Wallpaper not found.")
    db.record_wallpaper_download(wid, item.get("title", wid))
    return RedirectResponse(url=item["bundleUrl"], status_code=302)


@app.get("/api/download/app")
def api_download_app():
    """Track Windows app download and redirect to the current AniDeck-Windows.zip release."""
    db.record_app_download()
    url = db.get_release_info()["downloadUrl"]
    return RedirectResponse(url=url, status_code=302)


@app.get("/api/trending")
def api_trending(request: Request, limit: int = Query(default=20, ge=1, le=50)) -> Dict[str, Any]:
    items = catalog.merged_items(include_hidden=False, public_base=_public_base(request))
    top = sorted(items, key=lambda x: (-int(x.get("downloads", 0)), x.get("title", "")))[:limit]
    cats = Counter(it.get("category", "Other") for it in items)
    return {
        "trending": top,
        "topCategories": [{"name": k, "count": v} for k, v in cats.most_common(20)],
    }


@app.get("/api/stats")
def api_stats() -> Dict[str, Any]:
    items = catalog.merged_items(include_hidden=False)
    counts = db.get_summary_counts()
    cats = {it.get("category", "Other") for it in items}
    rel = db.get_release_info()
    return {
        "totalWallpapers": len(items),
        "categoriesCount": len(cats),
        "appDownloads": counts["appDownloads"],
        "wallpaperDownloads": counts["wallpaperDownloads"],
        "latestVersion": rel["version"],
        "uptimeSec": int(time.time() - START_TIME),
    }


@app.get("/api/version")
def api_version() -> Dict[str, Any]:
    return db.get_release_info()


# ---------------------------------------------------------------------------
# Admin Dashboard & Protected Admin API
# ---------------------------------------------------------------------------

@app.get("/admin", response_class=HTMLResponse)
def admin_ui():
    admin_html = os.path.join(SERVER_DIR, "admin.html")
    if not os.path.isfile(admin_html):
        raise HTTPException(status_code=404, detail="Admin UI missing.")
    return FileResponse(admin_html, media_type="text/html; charset=utf-8")


@app.get("/api/admin/overview", dependencies=[Depends(require_admin)])
def admin_overview() -> Dict[str, Any]:
    items = catalog.merged_items(include_hidden=True)
    counts = db.get_summary_counts()
    top = sorted(items, key=lambda x: (-int(x.get("downloads", 0)), x.get("title", "")))[:12]
    return {
        "stats": {
            "totalWallpapers": len(items),
            "visibleWallpapers": sum(1 for i in items if not i.get("isHidden")),
            "hiddenWallpapers": sum(1 for i in items if i.get("isHidden")),
            "customWallpapers": sum(1 for i in items if i.get("isCustom")),
            "appDownloads": counts["appDownloads"],
            "wallpaperDownloads": counts["wallpaperDownloads"],
            "uptimeSec": int(time.time() - START_TIME),
            "lastSync": int(catalog.last_sync),
            "lastSyncError": catalog.last_error,
        },
        "release": db.get_release_info(),
        "topWallpapers": [
            {
                "id": i["id"],
                "title": i.get("title", ""),
                "category": i.get("category", ""),
                "model": i.get("model", ""),
                "downloads": i.get("downloads", 0),
                "isHidden": i.get("isHidden", False),
                "isCustom": i.get("isCustom", False),
            }
            for i in top
        ],
        "recentEvents": db.get_recent_events(25),
    }


@app.get("/api/admin/catalog", dependencies=[Depends(require_admin)])
def admin_catalog_search(q: str = Query(default=""), limit: int = Query(default=40, ge=1, le=200)) -> Dict[str, Any]:
    items = catalog.merged_items(include_hidden=True)
    ql = q.strip().lower()
    if ql:
        items = [it for it in items if _matches_query(it, ql)]
    return {"total": len(items), "items": items[:limit]}


@app.post("/api/admin/refresh-catalog", dependencies=[Depends(require_admin)])
def admin_refresh_catalog() -> Dict[str, Any]:
    catalog.ensure_loaded(force=True)
    return {"ok": True, "loaded": len(catalog.items), "error": catalog.last_error}


class CustomWallpaperPayload(BaseModel):
    id: Optional[str] = None
    title: str
    category: str = "Anime"
    model: str = "3D Depth Parallax"
    resolution: str = "3840×2160"
    thumbnailUrl: str
    bundleUrl: str
    sizeBytes: int = 4500000
    description: str = ""
    tags: List[str] = []


@app.post("/api/admin/wallpapers", dependencies=[Depends(require_admin)])
def admin_add_wallpaper(body: CustomWallpaperPayload) -> Dict[str, Any]:
    wid = (body.id or "").strip()
    if not wid:
        digest = hashlib.sha1(f"{body.title}:{body.bundleUrl}:{time.time()}".encode("utf-8")).hexdigest()[:10]
        wid = f"custom-{digest}"
    item = {
        "id": wid,
        "title": body.title.strip(),
        "category": body.category.strip() or "Anime",
        "model": body.model.strip() or "3D Depth Parallax",
        "type": "web",
        "resolution": body.resolution.strip() or "3840×2160",
        "width": 3840,
        "height": 2160,
        "thumbnailUrl": body.thumbnailUrl.strip(),
        "bundleUrl": body.bundleUrl.strip(),
        "sizeBytes": int(body.sizeBytes),
        "description": body.description.strip() or f"{body.title.strip()} — 4K interactive anime live wallpaper.",
        "tags": body.tags or [body.category.strip()],
        "author": "AniDeck",
    }
    db.upsert_custom_wallpaper(item)
    return {"ok": True, "item": item}


class HidePayload(BaseModel):
    hidden: bool


@app.post("/api/admin/wallpapers/{wid}/hide", dependencies=[Depends(require_admin)])
def admin_hide_wallpaper(wid: str, body: HidePayload) -> Dict[str, Any]:
    db.set_hidden(wid, body.hidden)
    return {"ok": True, "id": wid, "hidden": body.hidden}


@app.delete("/api/admin/wallpapers/{wid}", dependencies=[Depends(require_admin)])
def admin_delete_wallpaper(wid: str) -> Dict[str, Any]:
    deleted = db.delete_custom_wallpaper(wid)
    if not deleted:
        raise HTTPException(status_code=404, detail="Custom wallpaper ID not found (use hide for upstream items).")
    return {"ok": True, "deleted": wid}


class ReleasePayload(BaseModel):
    version: Optional[str] = None
    downloadUrl: Optional[str] = None
    releaseNotes: Optional[str] = None


@app.put("/api/admin/release", dependencies=[Depends(require_admin)])
def admin_update_release(body: ReleasePayload) -> Dict[str, Any]:
    rel = db.update_release_info(body.version, body.downloadUrl, body.releaseNotes)
    return {"ok": True, "release": rel}


# ---------------------------------------------------------------------------
# Public AniDeck Website Mounted at "/" (with tracked download links!)
# ---------------------------------------------------------------------------

if WEB_DIR:
    @app.get("/", response_class=HTMLResponse)
    def serve_home():
        html = open(os.path.join(WEB_DIR, "index.html"), "r", encoding="utf-8").read()
        # Route download clicks through /api/download/app so Render counts every download live!
        html = html.replace(
            "https://github.com/Dhivyan738/anideck-wallpapers/releases/download/app-v1.0/AniDeck-Windows.zip",
            "/api/download/app",
        )
        return HTMLResponse(content=html)

    app.mount("/", StaticFiles(directory=WEB_DIR, html=True), name="website")
else:
    @app.get("/")
    def fallback_root():
        return JSONResponse({
            "service": "AniDeck Cloud API",
            "docs": "/docs",
            "admin": "/admin",
            "catalog": "/api/catalog",
            "stats": "/api/stats",
        })
