"""Thread-safe SQLite persistence for AniDeck Cloud Server.

Tracks:
- App download counts
- Per-wallpaper download counts & recent download events
- Admin-added custom wallpapers & hidden wallpaper IDs
- Live app release metadata (latest version, download URL, notes)
"""
from __future__ import annotations

import json
import os
import sqlite3
import threading
import time
from typing import Any, Dict, List, Optional

DEFAULT_APP_URL = "https://github.com/Dhivyan738/anideck-wallpapers/releases/download/app-v1.0/AniDeck-Windows.zip"
DEFAULT_RELEASE_NOTES = (
    "AniDeck v1.2 — 1,216 interactive 4K anime wallpapers, 10 liquid-glass themes, "
    "desktop icon click protection, zero-flicker auto-pause, and -92% CPU optimization."
)


class AniDeckDB:
    def __init__(self, db_path: str):
        os.makedirs(os.path.dirname(os.path.abspath(db_path)), exist_ok=True)
        self.db_path = db_path
        self._lock = threading.RLock()
        self._init_schema()

    def _connect(self) -> sqlite3.Connection:
        conn = sqlite3.connect(self.db_path, timeout=15, check_same_thread=False)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA journal_mode=WAL;")
        conn.execute("PRAGMA synchronous=NORMAL;")
        return conn

    def _init_schema(self) -> None:
        with self._lock, self._connect() as conn:
            conn.executescript(
                """
                CREATE TABLE IF NOT EXISTS kv_meta (
                    key TEXT PRIMARY KEY,
                    value TEXT NOT NULL
                );
                CREATE TABLE IF NOT EXISTS wallpaper_stats (
                    wallpaper_id TEXT PRIMARY KEY,
                    downloads INTEGER NOT NULL DEFAULT 0,
                    last_downloaded_at INTEGER NOT NULL DEFAULT 0
                );
                CREATE TABLE IF NOT EXISTS download_events (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    kind TEXT NOT NULL,
                    target_id TEXT NOT NULL,
                    title TEXT NOT NULL,
                    created_at INTEGER NOT NULL
                );
                CREATE TABLE IF NOT EXISTS custom_wallpapers (
                    id TEXT PRIMARY KEY,
                    payload_json TEXT NOT NULL,
                    created_at INTEGER NOT NULL
                );
                CREATE TABLE IF NOT EXISTS hidden_wallpapers (
                    id TEXT PRIMARY KEY,
                    hidden_at INTEGER NOT NULL
                );
                """
            )
            defaults = {
                "app_downloads": "0",
                "latest_version": "1.2",
                "min_version": "1.0",
                "app_download_url": DEFAULT_APP_URL,
                "release_notes": DEFAULT_RELEASE_NOTES,
            }
            for k, v in defaults.items():
                conn.execute("INSERT OR IGNORE INTO kv_meta (key, value) VALUES (?, ?)", (k, v))

    # --- KV Helpers ---
    def get_meta(self, key: str, default: str = "") -> str:
        with self._lock, self._connect() as conn:
            row = conn.execute("SELECT value FROM kv_meta WHERE key = ?", (key,)).fetchone()
            return row["value"] if row else default

    def set_meta(self, key: str, value: str) -> None:
        with self._lock, self._connect() as conn:
            conn.execute(
                "INSERT INTO kv_meta (key, value) VALUES (?, ?) "
                "ON CONFLICT(key) DO UPDATE SET value = excluded.value",
                (key, value),
            )

    def get_release_info(self) -> Dict[str, Any]:
        return {
            "version": self.get_meta("latest_version", "1.2"),
            "minVersion": self.get_meta("min_version", "1.0"),
            "downloadUrl": self.get_meta("app_download_url", DEFAULT_APP_URL),
            "releaseNotes": self.get_meta("release_notes", DEFAULT_RELEASE_NOTES),
        }

    def update_release_info(
        self,
        version: Optional[str] = None,
        download_url: Optional[str] = None,
        release_notes: Optional[str] = None,
    ) -> Dict[str, Any]:
        if version:
            self.set_meta("latest_version", version.strip())
        if download_url:
            self.set_meta("app_download_url", download_url.strip())
        if release_notes is not None:
            self.set_meta("release_notes", release_notes.strip())
        return self.get_release_info()

    # --- Download Tracking ---
    def record_app_download(self) -> int:
        now = int(time.time())
        with self._lock, self._connect() as conn:
            row = conn.execute("SELECT value FROM kv_meta WHERE key = 'app_downloads'").fetchone()
            cur = int(row["value"]) if row else 0
            nxt = cur + 1
            conn.execute(
                "INSERT INTO kv_meta (key, value) VALUES ('app_downloads', ?) "
                "ON CONFLICT(key) DO UPDATE SET value = excluded.value",
                (str(nxt),),
            )
            conn.execute(
                "INSERT INTO download_events (kind, target_id, title, created_at) VALUES ('app', 'anideck-windows', 'AniDeck Windows ZIP', ?)",
                (now,),
            )
            conn.execute("DELETE FROM download_events WHERE id NOT IN (SELECT id FROM download_events ORDER BY id DESC LIMIT 200)")
            return nxt

    def record_wallpaper_download(self, wid: str, title: str) -> int:
        now = int(time.time())
        with self._lock, self._connect() as conn:
            conn.execute(
                "INSERT INTO wallpaper_stats (wallpaper_id, downloads, last_downloaded_at) VALUES (?, 1, ?) "
                "ON CONFLICT(wallpaper_id) DO UPDATE SET downloads = downloads + 1, last_downloaded_at = excluded.last_downloaded_at",
                (wid, now),
            )
            conn.execute(
                "INSERT INTO download_events (kind, target_id, title, created_at) VALUES ('wallpaper', ?, ?, ?)",
                (wid, title or wid, now),
            )
            conn.execute("DELETE FROM download_events WHERE id NOT IN (SELECT id FROM download_events ORDER BY id DESC LIMIT 200)")
            row = conn.execute("SELECT downloads FROM wallpaper_stats WHERE wallpaper_id = ?", (wid,)).fetchone()
            return int(row["downloads"]) if row else 1

    def get_all_download_counts(self) -> Dict[str, int]:
        with self._lock, self._connect() as conn:
            rows = conn.execute("SELECT wallpaper_id, downloads FROM wallpaper_stats").fetchall()
            return {r["wallpaper_id"]: int(r["downloads"]) for r in rows}

    def get_summary_counts(self) -> Dict[str, int]:
        with self._lock, self._connect() as conn:
            app_row = conn.execute("SELECT value FROM kv_meta WHERE key = 'app_downloads'").fetchone()
            wp_row = conn.execute("SELECT COALESCE(SUM(downloads), 0) AS total FROM wallpaper_stats").fetchone()
            return {
                "appDownloads": int(app_row["value"]) if app_row else 0,
                "wallpaperDownloads": int(wp_row["total"]) if wp_row else 0,
            }

    def get_recent_events(self, limit: int = 25) -> List[Dict[str, Any]]:
        with self._lock, self._connect() as conn:
            rows = conn.execute(
                "SELECT id, kind, target_id, title, created_at FROM download_events ORDER BY id DESC LIMIT ?",
                (limit,),
            ).fetchall()
            return [dict(r) for r in rows]

    # --- Custom & Hidden Wallpapers ---
    def list_custom_wallpapers(self) -> List[Dict[str, Any]]:
        with self._lock, self._connect() as conn:
            rows = conn.execute("SELECT payload_json FROM custom_wallpapers ORDER BY created_at DESC").fetchall()
            out = []
            for r in rows:
                try:
                    out.append(json.loads(r["payload_json"]))
                except Exception:
                    pass
            return out

    def upsert_custom_wallpaper(self, item: Dict[str, Any]) -> Dict[str, Any]:
        wid = str(item["id"]).strip()
        now = int(time.time())
        with self._lock, self._connect() as conn:
            conn.execute(
                "INSERT INTO custom_wallpapers (id, payload_json, created_at) VALUES (?, ?, ?) "
                "ON CONFLICT(id) DO UPDATE SET payload_json = excluded.payload_json",
                (wid, json.dumps(item, ensure_ascii=False), now),
            )
        return item

    def delete_custom_wallpaper(self, wid: str) -> bool:
        with self._lock, self._connect() as conn:
            cur = conn.execute("DELETE FROM custom_wallpapers WHERE id = ?", (wid,))
            return cur.rowcount > 0

    def get_hidden_ids(self) -> set:
        with self._lock, self._connect() as conn:
            rows = conn.execute("SELECT id FROM hidden_wallpapers").fetchall()
            return {r["id"] for r in rows}

    def set_hidden(self, wid: str, hidden: bool) -> bool:
        with self._lock, self._connect() as conn:
            if hidden:
                conn.execute(
                    "INSERT OR REPLACE INTO hidden_wallpapers (id, hidden_at) VALUES (?, ?)",
                    (wid, int(time.time())),
                )
            else:
                conn.execute("DELETE FROM hidden_wallpapers WHERE id = ?", (wid,))
        return hidden
