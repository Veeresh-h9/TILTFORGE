# TILTFORGE — 100 Trials v1.1

Full-stack edition of the original 100-level rolling-block puzzle, preserving the previous art, controls, level files, music, and offline functionality.

## Local play with frontend and backend

Install Node.js 22.16.0 or later. From this folder:

```sh
cd backend
npm install
npm test
cd ..
SERVE_FRONTEND=1 node backend/server.cjs
```

On Windows Command Prompt: `set SERVE_FRONTEND=1` then `node backend\server.cjs`. Open `http://localhost:8080`. The Windows and Mac/Linux launchers also start the local combined server. The `frontend/index.html` file can be opened for offline-only play. The cloud-backup indicator is displayed on the main menu.

## Deploy

1. Create a new private GitHub repository named `tiltforge` and push the extracted **contents of this folder**, not the enclosing ZIP. The original project is not in GitHub yet. Keep `backend/data` and `.env` out of Git.
2. Render: import `render.yaml` as a Blueprint or create a free Node Web Service from the repository. For a manually configured service set build command `cd backend && npm install`, start command `cd backend && npm start` and environment `NODE_VERSION=22.16.0`. Use the Singapore region for Indian players. If setting root directory to `backend`, omit `cd backend &&`. Verify the actual public `https://...onrender.com/api/health` response.
3. For durable server-side backup, attach a persistent disk (paid Render service required) and set `SAVE_DB_PATH` to a location on that disk, or set `DATABASE_URL` to a durable PostgreSQL database. The default SQLite data on a free Render web service may be erased on restart/redeploy. Local browser progress remains independent. No paid resource is automatically provisioned.
4. Copy `frontend/vercel.example.json` to `frontend/vercel.json`; replace `https://REPLACE_WITH_RENDER_HOST` with the actual Render HTTPS URL (no trailing slash). Commit and push. In Vercel, import the same GitHub repository, use root directory `frontend`, framework Other, no build or install command, and output directory `.`. Deploy production. The rewrite sends `/api/*` to Render so no cross-origin browser configuration is necessary.
5. Verify `/api/health` via the Vercel domain, play Level 1, check that level 2 unlocks, and confirm the main-menu backup indicator. Verify phone and controller on real hardware.

## API

- GET `/api/health`: readiness and storage engine.
- GET `/api/levels`: list of 100 level IDs, names and difficulty tiers.
- GET `/api/progress`: device-scoped save; returns revision and progress.
- PUT `/api/progress`: validated save with optimistic revision check. Requests require a random 256-bit device bearer token generated in the browser; backend stores its hash. Level sequence is validated, not an authoritative anti-cheat solution proof. No public leaderboard or account system is included.

## Storage limitations

Browser local storage is the primary save mechanism. Server backup is optional, device-scoped, and does not implement account sign-in or automatic cross-device restore. Clearing local storage removes the local token. If the network is unavailable the game remains playable; backups are retried on the next save or network reconnection. Concurrent stale writes are rejected rather than replacing another save. Do not use free ephemeral SQLite as permanent cloud storage.

## Tests

`node tests/validate.cjs` checks all 100 levels against the original solver. `cd backend && npm test` tests API auth, isolation, validation and conflict handling. Production deployment, real gamepad hardware, physical mobile and cloud database integration are not yet verified.

Original UI screenshots and design documentation are in `screenshots/` and `docs/`.
