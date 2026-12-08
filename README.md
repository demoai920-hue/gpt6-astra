# GPT-6 Astra · Public Vercel deployment

This repository contains the Flask backend and browser chat UI configured for Vercel's Python Functions runtime.

## Repository files

- `app.py` — Vercel entry point; restores packaged source and disables the HTTP Basic Auth gate
- `gpt6.py.gz.b64` — compressed backend source
- `index.html.gz.b64` — compressed browser interface
- `unpack_sources.py` — restores readable source files for local development
- `requirements.txt` — Flask and requests dependencies
- `vercel.json` — function settings and source-asset inclusion
- `.python-version` — Python 3.12

## Deploy on Vercel

1. Import this repository in [Vercel](https://vercel.com/new), or wait for the GitHub integration to deploy the latest commit.
2. Keep the project root set to the repository root and use automatic build defaults.
3. Set `SESSION_SECRET` to a long random secret in **Project → Settings → Environment Variables**.
4. Set `DEVICE_ID` if required by your upstream integration.
5. Do not set `APP_PASSWORD`; this deployment is public and does not require visitor login.
6. Redeploy after changing environment variables.

Generate a session secret locally:

```bash
python -c "import secrets; print(secrets.token_urlsafe(48))"
```

Never publish `SESSION_SECRET` or any upstream API credentials in GitHub.

## Anonymous chat history

- Visitors do not need an account or login.
- The browser stores its own chat list in `localStorage`; one visitor's browser history is not shown to another visitor.
- The signed `session_id` returned by `/chat` carries the upstream conversation identifiers so the same chat can continue.
- Browser history is local to that browser and device. It does not sync across devices or browsers and can be cleared by the visitor.
- This is anonymous browser history, not cloud account history.

## Endpoints

- `/` — chat interface
- `/info` — build stamp and endpoint list
- `/chat` — GET or POST chat endpoint
- `/reset` — stateless reset endpoint

## Important security and usage notes

- The app is public. Anyone can use the chat endpoint, so upstream usage and costs/quotas can be consumed by anonymous visitors. Add rate limiting or a usage cap before sharing widely.
- The session token is a bearer token. Do not publish or share a live `session_id`; anyone holding it may be able to continue that conversation until the signing secret is rotated.
- Rotating `SESSION_SECRET` invalidates previously issued session tokens.
- Vercel instances are ephemeral. Conversation identifiers are carried in the signed browser token; message history is saved in browser `localStorage`.
- The backend calls the Android ChatGPT app's internal `/backend-api/...` endpoints, not a documented public API. Upstream protocol or access requirements can change at any time.
- Actual function duration limits depend on your Vercel plan and account settings.
