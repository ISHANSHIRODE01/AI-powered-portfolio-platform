# Deploying the portfolio on Render Free

Create a Neon Free PostgreSQL database for the public demo. Create two Render Free web services from the same GitHub deployment branch.

| Setting | Backend service | Frontend service |
| --- | --- | --- |
| Root directory | backend | frontend |
| Runtime | Python | Node |
| Build command | pip install -r requirements.txt | npm ci && npm run build |
| Start command | python -m uvicorn main:app --host 0.0.0.0 --port $PORT | npm run start -- --hostname 0.0.0.0 --port $PORT |
| Healthcheck path | /health | / |

Generate a public HTTPS domain for each service. Set the variables before the first public deployment.

- Backend DATABASE_URL should contain the Neon PostgreSQL connection string with SSL enabled. Paste it into Render's environment settings.
- Backend JWT_SECRET should be generated separately from the local secret. Set GEMINI_API_KEY and GEMINI_MODEL=gemini-3.5-flash-lite. Add GITHUB_API_KEY if needed for GitHub API quota.
- Backend CORS_ORIGINS should contain the full frontend HTTPS origin without a trailing slash.
- Frontend NEXT_PUBLIC_API_URL should contain the full backend HTTPS origin without a trailing slash. Rebuild the frontend after changing it.
- Leave REDIS_URL empty for the initial single-instance demo. Chat history is held in memory.

The API enforces shared per-process request limits for demo creation and AI routes. Run one API process for the initial demo. These budgets reset after a restart and are shared by all visitors. Verify signup, demo login, the public profile, resume download, GitHub import and a live chat response after a cold start. Check memory use during the first chat, which loads the local embedding model.
