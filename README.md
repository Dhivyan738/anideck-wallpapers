<div align="center">
  <img src="docs/icon.png" width="110" alt="AniDeck Logo" />
  <h1>AniDeck <code>v1.2</code></h1>
  <p><strong>Standalone Windows Live Anime Wallpaper Studio — 1,216 Interactive 4K Wallpapers</strong></p>
  <p>
    <a href="https://github.com/Dhivyan738/anideck-wallpapers/releases/download/app-v1.0/AniDeck-Windows.zip"><strong>⬇ Download AniDeck v1.2 for Windows (.zip · 2.35 MB)</strong></a>
    &nbsp;•&nbsp;
    <a href="https://anideck-8t3q.onrender.com/"><strong>🌐 Official Website</strong></a>
    &nbsp;•&nbsp;
    <a href="https://github.com/Dhivyan738/anideck-wallpapers/releases/tag/app-v1.0"><strong>📦 Release Notes</strong></a>
  </p>
</div>

---

## 🔗 Official Links
| Resource | Link |
| :--- | :--- |
| **Official Website (Live Trailer & Catalog)** | [anideck-8t3q.onrender.com](https://anideck-8t3q.onrender.com/) |
| **Windows App (`.zip` · `2.35 MB`)** | [AniDeck-Windows.zip](https://github.com/Dhivyan738/anideck-wallpapers/releases/download/app-v1.0/AniDeck-Windows.zip) |
| **Release Notes (`v1.2`)** | [GitHub Release `app-v1.0`](https://github.com/Dhivyan738/anideck-wallpapers/releases/tag/app-v1.0) |
| **Live Cloud API (`1,216` wallpapers)** | [anideck-8t3q.onrender.com/api/catalog](https://anideck-8t3q.onrender.com/api/catalog) |
| **Static Catalog JSON** | [catalog.json](https://github.com/Dhivyan738/anideck-wallpapers/releases/download/catalog/catalog.json) |

---

## ✨ Features
- **1,216 Interactive 4K (`3840×2160`) Anime Wallpapers** — grouped cleanly into **1,019 unique artworks** across dedicated anime categories (including **Wistoria: Wand and Sword**, **Tensura (Slime)**, **Shield Hero**, **Goblin Slayer**, **Sakamoto Days**, **Hell's Paradise**, **Wind Breaker**, **Mashle**, and all major classics), with **0 stale tags**, `3840×2160` corner resolution badges, **per-wallpaper control hints** on every card/modal/preview, and an instant **FX Model Picker** (`3D Depth Parallax`, `Glass Shatter`, `Katana Slash`, `Ember Burn`, `Vortex FX`, `Prism Split`, `Star Eclipse`, `Book FX`, and more).
- **10 Liquid-Glass App Themes & 2-Column Picker** — choose from *Anime Night*, *Cyberpunk Neon*, *Sakura Path*, *Starry Cosmos*, *Crimson Torii*, *Emerald Shrine*, *Golden Horizon*, *Dynamic Sync*, *Sakura & Stars*, and *Pure Obsidian*, each with harmonized UI accent palettes and lazy-loaded backdrop rendering (zero extra idle RAM).
- **Smart Desktop Icon Click Protection** — clicks, double-clicks, and scrolls directly on desktop app shortcuts, files, or folders (`SysListView32` via Windows Accessibility hit-testing) are ignored by the wallpaper so launching apps never triggers accidental wallpaper scene switches, while empty desktop clicks & hover parallax stay silky smooth.
- **Smart Short-Name & Acronym Search** — search `jjk`, `aot`, `snk`, `op`, `ds`, `kny`, `sl`, `sjw`, `mha`, `hxh`, `eva`, `btr`, `tensura`, `slime`, `jigokuraku`, `sakamoto`, `winbre`, `mashle`, `wistoria`, and more; automatically clears when switching between **Discover** and **My Library**.
- **Built-in Live Desktop Engine** — embeds Microsoft Edge WebView2 safely behind Windows desktop icons on Windows 10 & Windows 11 (including 24H2/26H2+). **No Lively Wallpaper or extra software required!**
- **Lively-Style Performance & Efficiency Controls** — **`20 FPS Ultra`**, **`30 FPS Eco`** *(default)*, and **`60 / Native`** caps; **Pause / Keep running** controls for *Fullscreen*, *Focused apps* (incl. File Explorer), *Battery Power*, *Battery Saver*, and *Remote Desktop*; *Pause/Restart on Lock Screen*; *Display pause rule* (`Per screen` / `All screens`); and *Pause algorithm* (`Grid` / `Foreground only` / `All windows`).
- **Low-CPU, Low-GPU & Laptop-Friendly** — `<head>`-injected master FPS & pause gate, `1× devicePixelRatio` cap in Eco modes, artwork-only color filter, true CSS animation freeze on pause, zero-cost mouse hook bypass when paused, skipped muted `.wav` decoding, `96 MB` V8 heap cap, `32 MB` disk cache, and automatic UI unload when closed to tray.
- **Vibrant Color Boost** — tuned **Saturation (`122%`), Contrast (`108%`), and Brightness (`103%`)** applied to artwork layers with **Natural (Fastest)**, **Vibrant**, and **Cinema Pop** presets plus live sliders in Settings.
- **Tiny Download (`2.35 MB`)** — wallpapers stream and download **on demand** (up to 4 concurrent with safe atomic staging & retry) so the app stays featherweight.

## 🆕 What's New in v1.2
- **116 Brand-New 4K Live Wallpapers (1,100 → 1,216)** — added **16** unique-model *Wistoria: Wand and Sword* wallpapers plus **100** new unique-model wallpapers across **7** popular anime (*That Time I Got Reincarnated as a Slime*, *The Rising of the Shield Hero*, *Goblin Slayer*, *Sakamoto Days*, *Hell's Paradise*, *Wind Breaker*, and *Mashle: Magic and Muscles*), plus **66+** mode-matched 4K artwork upgrades across existing catalog cards.
- **6 New Scenic Anime Themes & 2-Column Picker** — added *Cyberpunk Neon*, *Sakura Path*, *Starry Cosmos*, *Crimson Torii*, *Emerald Shrine*, and *Golden Horizon* (10 themes total) with harmonized liquid-glass accent palettes and a 2-column topbar dropdown + Settings gallery.
- **Zero-Flicker Always-Visible Desktop Engine** — keeps your live wallpaper visibly painted behind apps, translucent taskbars, and during minimize/close (never flashing back to the old Windows wallpaper on Windows 11 24H2/26H2+), while freezing `requestAnimationFrame`, CSS animations, and media in place at **~0.1% CPU** when a window covers ≥ 95% of the screen (`6×6` coverage grid) and resuming within `500 ms`.
- **Desktop Icon Click Protection** — uses Windows `oleacc.dll` (`AccessibleObjectFromPoint`) on the STA UI thread to ignore clicks, double-clicks, and scrolls on desktop app icons/folders while preserving full empty-desktop interaction and hover parallax.
- **Expanded Short-Name Search Aliases** — instant search support for `tensura`, `slime`, `jigokuraku`, `sakamoto`, `wb`, `winbre`, `mashle`, `wistoria`, `shield hero`, and `gs`.
- **Includes all `v1.1` engine & UI upgrades** — per-wallpaper control hints across all cards/modals/previews, `20 FPS Ultra` / `30 FPS Eco` master gate, Lively-style Performance & Efficiency panel, File Explorer focus detection, `My Library` right-click menu, reliable concurrent downloads, and `Start with Windows` in Settings & Tray.

## 🚀 Quick Install (Windows 10 / 11)
1. Download **[AniDeck-Windows.zip](https://github.com/Dhivyan738/anideck-wallpapers/releases/download/app-v1.0/AniDeck-Windows.zip)** (`2.35 MB`).
2. **Extract the entire `AniDeck` folder first** (Right-click → *Extract All…* → *Extract*). Do **not** double-click `AniDeck.exe` from inside the ZIP window.
3. Open the extracted `AniDeck` folder and double-click **`AniDeck.exe`** *(automatically adds shortcuts to Start Menu and Desktop)*.
   > **First launch tip:** Because AniDeck is a new independent free app without a paid code-signing certificate yet, Windows SmartScreen may show *"Windows protected your PC"* — click **More info → Run anyway**.
4. Browse **Discover**, click **Download → Preview → Set as Live Wallpaper**!

> **Updating from an older version?** Extract the fresh `AniDeck-Windows.zip` over your folder for the `v1.2` app updates (10 themes + desktop icon click protection), and click **Refresh** in **Discover** to load all **1,216** wallpapers.

## Requirements
- Windows 10 or Windows 11 (64-bit)
- Microsoft Edge WebView2 Runtime (built into Windows 11 and most updated Windows 10 PCs)
