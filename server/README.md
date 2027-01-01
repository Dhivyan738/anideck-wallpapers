# AniDeck Cloud Server (FastAPI + Render Ready)

A lightweight, zero-credit-card backend server for **AniDeck v1.2** that provides:
- **Public AniDeck Website** at `/` (with tracked app downloads)
- **Live Catalog API** at `/api/catalog` & `/api/wallpapers` (synced with GitHub Releases `catalog.json`)
- **Tracked Download Redirects** at `/api/download/app` & `/api/wallpapers/{id}/download` (zero heavy bandwidth cost on Render!)
- **Trending & Stats API** at `/api/trending`, `/api/stats`, `/api/version`, `/health`
- **Liquid-Glass Admin Studio** at `/admin` (live download analytics, add/hide wallpapers, force-sync catalog, edit release notes)

## Run Locally
```powershell
cd D:\WallDeck
pip install -r server\requirements.txt
uvicorn server.main:app --host 127.0.0.1 --port 8000
```
- Website: http://127.0.0.1:8000/
- Admin Studio: http://127.0.0.1:8000/admin (local token: `anideck-local-admin`)
- Swagger API Docs: http://127.0.0.1:8000/docs

## Deploy Free to Render (2 Clicks, No Credit Card)
1. Sign in at https://dashboard.render.com with your GitHub account.
2. Click **New + → Blueprint** → select **`Dhivyan738/anideck-wallpapers`** → click **Apply**.
3. Render automatically reads `render.yaml`, builds the server, generates a secure `ANIDECK_ADMIN_TOKEN` (view it in Render → **Environment**), and puts your app live at `https://anideck.onrender.com`!
