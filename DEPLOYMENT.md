# Production deployment

GeoLedger is deployed as two HTTPS services: a Vercel static frontend rooted at
`frontend`, and a Python web service rooted at `backend`. The API is configured
at Vercel build time with `VITE_API_BASE_URL`; it is never a localhost URL in a
production build.

## 1. MongoDB Atlas

Create an Atlas project and database user with least-privilege access to the
`geoledger` database. Allow the backend host's outbound IP range (or use Atlas
Network Access according to your organisation's policy). Keep the SRV URI only
in the backend host's encrypted variables.

## 2. Deploy the Flask API on Render

1. In Render, select **New → Blueprint** and connect
   `shravyacs062/GeoLedger`.
2. Select `render.yaml`. It runs `gunicorn wsgi:application` from `backend`.
3. Copy every key in `backend/.env.production.example` into Render's secret
   environment-variable UI. Replace each placeholder; do not upload `.env`.
4. Set `FRONTEND_ORIGINS` and `FRONTEND_URL` after the Vercel URL exists.
5. For reliable production document retention, configure object storage before
   accepting real uploads. Render local disk is ephemeral; the current local
   upload implementation is suitable only for demos until an object-storage
   adapter is configured.

## 3. Deploy the frontend on Vercel

1. Import `shravyacs062/GeoLedger` into Vercel.
2. Set **Root Directory** to `frontend`; framework: Vite; build command:
   `npm run build`; output directory: `dist`.
3. Add the encrypted build variable `VITE_API_BASE_URL` with the HTTPS Render
   API URL, without a trailing slash.
4. Deploy. `frontend/vercel.json` provides the SPA fallback for deep links.
5. Update Render's `FRONTEND_ORIGINS` and `FRONTEND_URL` to the final Vercel
   HTTPS URL, then redeploy the API.

## 4. Blockchain and MetaMask

Do not expose a local Hardhat RPC publicly. Deploy `GeoLedger.sol` to an EVM
network suitable for the application, add an HTTPS RPC URL and the deployed
contract address to Render, and use only a dedicated low-balance registrar key.
Users must add the same network to MetaMask. Production startup intentionally
fails if blockchain credentials are incomplete.

## Updating via GitHub Desktop

Commit changes on `main` in GitHub Desktop and click **Push origin**. Vercel and
Render are configured for automatic deployment from `main`; review their
deployment logs after every push.
