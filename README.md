<div align="center">
  <img src="docs/icon.png" width="110" alt="AniDeck Logo" />
  <h1>AniDeck <code>v1.1</code></h1>
  <p><strong>Standalone Windows Live Anime Wallpaper Studio — 1,100 Interactive 4K Wallpapers</strong></p>
  <p>
    <a href="https://github.com/Dhivyan738/anideck-wallpapers/releases/download/app-v1.0/AniDeck-Windows.zip"><strong>⬇ Download AniDeck v1.1 for Windows (.zip · 0.89 MB)</strong></a>
    &nbsp;•&nbsp;
    <a href="https://dhivyan738.github.io/anideck-wallpapers/"><strong>🌐 Official Download Page</strong></a>
    &nbsp;•&nbsp;
    <a href="https://github.com/Dhivyan738/anideck-wallpapers/releases/tag/app-v1.0"><strong>📦 Release Notes</strong></a>
  </p>
</div>

---

## 🔗 Official Links
| Resource | Link |
| :--- | :--- |
| **Windows App (`.zip` · `0.89 MB`)** | [AniDeck-Windows.zip](https://github.com/Dhivyan738/anideck-wallpapers/releases/download/app-v1.0/AniDeck-Windows.zip) |
| **Official Download Website** | [dhivyan738.github.io/anideck-wallpapers](https://dhivyan738.github.io/anideck-wallpapers/) |
| **Release Notes (`v1.1`)** | [GitHub Release `app-v1.0`](https://github.com/Dhivyan738/anideck-wallpapers/releases/tag/app-v1.0) |
| **Live Cloud Catalog (`1,100` wallpapers)** | [catalog.json](https://github.com/Dhivyan738/anideck-wallpapers/releases/download/catalog/catalog.json) |

---

## ✨ Features
- **1,100 Interactive 4K (`3840×2160`) Anime Wallpapers** — grouped cleanly into **912 unique artworks** with verified titles/categories, **0 stale tags**, `3840×2160` corner resolution badges, **per-wallpaper control hints** on every card/modal/preview, and an instant **FX Model Picker** (`3D Depth Parallax`, `Split Mode`, `Zone Shift`, `Katana Slash`, `Star Eclipse`, `Iris Lens`, and more).
- **Smart Short-Name & Acronym Search** — search `jjk`, `aot`, `snk`, `op`, `ds`, `kny`, `sl`, `sjw`, `mha`, `deku`, `hxh`, `eva`, `btr`, `ghibli`, `5cm`, `asv`, `ylia`, and more; automatically clears when switching between **Discover** and **My Library**.
- **Built-in Live Desktop Engine** — embeds Microsoft Edge WebView2 safely behind Windows desktop icons on Windows 10 & Windows 11 (including 24H2/26H2+). **No Lively Wallpaper or extra software required!**
- **Full Desktop Interactivity & Library Context Menu** — clicks, drags, scroll wheel, double-clicks, and hover parallax work right on your desktop at 100%–200% DPI scaling without blocking desktop icons or the taskbar; right-click any wallpaper in **My Library** for instant **Apply Live** (with per-display picker), **Stop**, **Preview & Customize**, **Set Cover as Static**, **Favorite**, **Open Folder**, **Export ZIP**, or **Remove**.
- **Lively-Style Performance & Efficiency Controls** — **`20 FPS Ultra`**, **`30 FPS Eco`** *(default)*, and **`60 / Native`** caps; **Pause / Keep running** controls for *Fullscreen*, *Focused apps* (incl. File Explorer), *Battery Power*, *Battery Saver*, and *Remote Desktop*; *Pause/Restart on Lock Screen*; *Display pause rule* (`Per screen` / `All screens`); and *Pause algorithm* (`Grid` / `Foreground only` / `All windows`).
- **Low-CPU, Low-GPU & Laptop-Friendly** — `<head>`-injected master FPS & pause gate (runs before wallpaper scripts), `1× devicePixelRatio` cap in Eco modes, artwork-only color filter (no full-screen root canvas shader pass), true CSS animation freeze on pause, zero-cost mouse hook bypass when paused, skipped silent `.wav` decoding while muted, `96 MB` V8 heap cap, `32 MB` disk cache, and automatic UI unload when closed to tray.
- **Vibrant Color Boost** — tuned **Saturation (`122%`), Contrast (`108%`), and Brightness (`103%`)** applied to static artwork layers with **Natural (Fastest)**, **Vibrant**, and **Cinema Pop** presets plus live sliders in Settings.
- **Crystal Transparent Glass UI & 4 Background Themes** — crystal-clear liquid-glass sidebar/topbar/dock (`blur(5px) saturate(1.22)`), smooth append-only scrolling, instant local asset reload (`no-store`), and 4 themes (*Anime Night*, *Dynamic Sync*, *Sakura & Stars*, and *Pure Obsidian*).
- **Tiny Download (`0.89 MB`)** — wallpapers stream and download **on demand** (up to 4 concurrent with safe atomic staging & retry) so the app stays featherweight.

## 🆕 What's New in v1.1
- **Control hints on all 1,100 wallpapers** — every Discover card, My Library card, FX Model Picker row, and Live Preview bar now displays that wallpaper's exact interactive controls (with automatic listener detection for custom local HTML wallpapers).
- **Crystal transparent glass UI & artwork upgrades** — clearer transparent glass sidebar/topbar/dock, clean `Search` bar, instant local asset reload (`no-store` so swapped `bg-1.webp`/`bg-2.webp` images refresh immediately), fixed `86 Eighty-Six` (`Infinity M092`) dual-scene reveal, and upgraded 11 wallpapers (`15` bundles) with crisp 4K artwork.
- **Ultra-efficient live engine** — `<head>`-injected `rAF`/pause gate, `1× DPR` in `20`/`30 FPS` Eco modes, **`20 FPS Ultra`** mode for older laptops, artwork-only color boost filter, true CSS animation freeze on pause, zero-cost mouse hook bypass when paused, skipped muted `.wav` preloading, `96 MB` V8 heap cap, and `32 MB` disk / `8 MB` media cache.
- **Performance & Efficiency panel** — added Pause/Play controls for *Fullscreen*, *Focused apps*, *Battery Power*, *Battery Saver*, and *Remote Desktop*; *Restart after lock*; *Display pause rule* (`Per screen` / `All screens`); and *Pause algorithm* (`Grid` / `Foreground only` / `All windows`).
- **Focus mode accuracy fixes** — detects **File Explorer** (`CabinetWClass` / `ExploreWClass`), keeps frozen wallpaper visible behind focused apps (no black desktop), restores visible frame cleanly when leaving covered-screen suspend, and uses `DWMWA_EXTENDED_FRAME_BOUNDS` to eliminate 7px multi-monitor shadow spillover.
- **Smart short-name search & 229 cleaned catalog tags** — search acronyms & nicknames cleanly across all 1,100 wallpapers with zero cross-category tag drift, plus automatic search clear when switching tabs.
- **My Library right-click menu & smooth scrolling** — added frosted-glass context menu (`Apply Live`, per-display pills, `Stop`, `Preview`, `Static`, `Favorite`, `Open Folder`, `Export ZIP`, `Remove`), append-only infinite scrolling, debounced active-view search, and hover-freeze during scrolling.
- **Reliable multi-downloads** — fixed concurrent download button resets, closed-modal hijacks, same-ID deletion races, and non-atomic `library.json` writes (now uses per-ID locks, max 4 parallel streaming downloads with retry, and atomic staging).
- **Start with Windows & Tab-Switch persistence** — clean `AniDeck` startup entry in both Settings and System Tray; prevents transient `Alt-Tab`/`Win+Tab` shifts from reverting the desktop wallpaper; friendly extract-first popup guard.
- **Catalog audit (all artworks checked 1-by-1)** — fixed 65+ mislabelled/low-quality artworks and embedded real `3840×2160` resolution badges on every card.

## 🚀 Quick Install (Windows 10 / 11)
1. Download **[AniDeck-Windows.zip](https://github.com/Dhivyan738/anideck-wallpapers/releases/download/app-v1.0/AniDeck-Windows.zip)** (`0.89 MB`).
2. **Extract the entire `AniDeck` folder first** (Right-click → *Extract All…* → *Extract*). Do **not** double-click `AniDeck.exe` from inside the ZIP window.
3. Open the extracted `AniDeck` folder and double-click **`AniDeck.exe`** *(automatically adds shortcuts to Start Menu and Desktop)*.
   > **First launch tip:** Because AniDeck is a new independent free app without a paid code-signing certificate yet, Windows SmartScreen may show *"Windows protected your PC"* — click **More info → Run anyway**.
4. Browse **Discover**, click **Download → Preview → Set as Live Wallpaper**!

> **Updating from an older version?** Extract the fresh `AniDeck-Windows.zip` over your folder for the `v1.1` app fixes, and click **Refresh** in **Discover** to pull the latest audited catalog.

## Requirements
- Windows 10 or Windows 11 (64-bit)
- Microsoft Edge WebView2 Runtime (built into Windows 11 and most updated Windows 10 PCs)
