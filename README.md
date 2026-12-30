<div align="center">
  <img src="docs/icon.png" width="110" alt="AniDeck Logo" />
  <h1>AniDeck <code>v1.1</code></h1>
  <p><strong>Standalone Windows Live Anime Wallpaper Studio — 1,100 Interactive 4K Wallpapers</strong></p>
  <p>
    <a href="https://github.com/Dhivyan738/anideck-wallpapers/releases/download/app-v1.0/AniDeck-Windows.zip"><strong>⬇ Download AniDeck v1.1 for Windows (.zip · 0.87 MB)</strong></a>
    &nbsp;•&nbsp;
    <a href="https://dhivyan738.github.io/anideck-wallpapers/"><strong>🌐 Official Download Page</strong></a>
  </p>
</div>

---

## ✨ Features
- **1,100 Interactive 4K (`3840×2160`) Anime Wallpapers** — grouped cleanly into **913 unique artworks** with verified titles/categories, `3840×2160` corner resolution badges, and an instant **FX Model Picker** (`3D Depth Parallax`, `Split Mode`, `Zone Shift`, `Katana Slash`, `Star Eclipse`, `Iris Lens`, and more).
- **Built-in Live Desktop Engine** — embeds Microsoft Edge WebView2 safely behind Windows desktop icons on Windows 10 & Windows 11 (including 24H2/26H2+). **No Lively Wallpaper or extra software required!**
- **Full Desktop Interactivity** — clicks, drags, scroll wheel, double-clicks, and hover parallax work right on your desktop at 100%–200% DPI scaling without blocking desktop icons or the taskbar.
- **Vibrant Color Boost & Live Controls** — tuned **Saturation (`122%`), Contrast (`108%`), and Brightness (`103%`)** enabled by default with **Natural (Fastest)**, **Vibrant**, and **Cinema Pop** presets plus live sliders in Settings.
- **Lightweight & Laptop-Friendly** — **`30 FPS Eco`** frame cap enabled by default (toggleable to `60 / Native`), shared Chromium process, **gallery UI unloads automatically when closed to tray** (`~436 MB` background WS / `~124 MB` dedicated RAM), 64 MB SSD thumbnail cache, lean GPU rendering (zero per-card blur overhead), stays playing on battery by default, and pauses automatically on fullscreen games/apps and screen lock.
- **Start with Windows & Tray Controls** — optional **Start with Windows** toggle in **both** Settings and the system tray right-click menu (cleanly listed as `AniDeck` in Task Manager → Startup apps), **muted by default** (`50%` when unmuted), and live tray status tooltip (`Live · Eco 30 FPS` / `Paused`).
- **4 Switchable App Background Themes** — *Anime Night* (torii gate & aurora), *Dynamic Sync*, *Sakura & Stars* (live canvas), and *Pure Obsidian*.
- **Tiny Download (`0.87 MB`)** — wallpapers stream and download **on demand** from the cloud catalog so the app stays featherweight.

## 🆕 What's New in v1.1
- **30 FPS Eco Mode** — cuts wallpaper CPU/GPU load roughly in half by default, with `60 / Native` toggle and `Natural (Fastest)` filter option.
- **Start with Windows** — added to both the system tray menu and Settings (registered cleanly as `AniDeck`, replaces legacy `WallDeck` entry).
- **Tab / Alt-Tab / Win+Tab persistence fix** — prevents transient shell Z-order shifts from hiding or reverting the live wallpaper to the previous desktop background.
- **Safe Windows 10 / 11 attachment** — keeps wallpaper hosts hidden until reparenting and Z-order behind desktop icons and the taskbar are verified (prevents full-screen overlays).
- **Laptop freeze & occlusion fixes** — stays active on battery by default, disables false Chromium occlusion behind icons, and ignores transparent/shell overlays during fullscreen detection.
- **Catalog audit (all 914 artworks checked 1-by-1)** — fixed 58+ mislabelled titles/categories (including `Solo Leveling — Igris`, `Jujutsu Kaisen — Yuji Itadori`, `One Piece — Gear 5 Luffy`, `Bleach — Ulquiorra`, `Naruto — Madara`, `Studio Ghibli — Calcifer`, and `A Silent Voice` thumbnail).
- **Real `3840×2160` resolution badges** on every Discover & Library thumbnail.
- **Extract-first startup check** — shows a friendly popup instead of a `.NET` error if `AniDeck.exe` is accidentally launched directly inside the ZIP window.

## 🚀 Quick Install (Windows 10 / 11)
1. Download **[AniDeck-Windows.zip](https://github.com/Dhivyan738/anideck-wallpapers/releases/download/app-v1.0/AniDeck-Windows.zip)** (`0.87 MB`).
2. **Extract the entire `AniDeck` folder first** (Right-click → *Extract All…* → *Extract*). Do **not** double-click `AniDeck.exe` from inside the ZIP window.
3. Open the extracted `AniDeck` folder and double-click **`AniDeck.exe`** *(automatically adds shortcuts to Start Menu and Desktop)*.
   > **First launch tip:** Because AniDeck is a new independent free app without a paid code-signing certificate yet, Windows SmartScreen may show *"Windows protected your PC"* — click **More info → Run anyway**.
4. Browse **Discover**, click **Download → Preview → Set as Live Wallpaper**!

> **Updating from an older version?** Extract the fresh `AniDeck-Windows.zip` over your folder for the `v1.1` app fixes, and click **Refresh** in **Discover** to pull the latest audited catalog.

## Requirements
- Windows 10 or Windows 11 (64-bit)
- Microsoft Edge WebView2 Runtime (built into Windows 11 and most updated Windows 10 PCs)
