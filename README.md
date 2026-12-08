# GPT-6 Astra · Vercel deployment

This repository contains the Flask backend and browser chat UI configured for Vercel's Python Functions runtime.

## Repository files

- `app.py` — Vercel entry point; restores the bundled source files before importing Flask
- `gpt6.py.gz.b64` — compressed backend source
- `index.html.gz.b64` — compressed browser interface
- `unpack_sources.py` — restores readable `gpt6.py` and `index.html` for local editing
- `requirements.txt` — Flask and requests dependencies
- `vercel.json` — function settings and source-asset inclusion
- `.python-version` — Python 3.12
- `.env.example` — environment-variable template

## Deploy on Vercel

1. Import this GitHub repository in [Vercel](https://vercel.com/new).
2. Keep the project root set to the repository root.
3. Leave build and output settings on automatic defaults.
4. Add these environment variables in **Project → Settings → Environment Variables**:

   | Name | Required | Value |
   |---|---:|---|
   | `APP_PASSWORD` | Yes | A strong password used to protect the site |
   | `SESSION_SECRET` | Yes | A long random secret used to sign chat-session tokens |
   | `DEVICE_ID` | Recommended | A stable 20-digit number for this deployment |
   | `CHATGPT_TOKEN` | Optional | Only if your setup requires a bearer token |

5. Deploy. Opening the website will show a browser username/password prompt. The username can be anything; use `APP_PASSWORD` as the password.
6. Redeploy after changing environment variables.

Generate secure values locally with:

```bash
python -c "import secrets; print('APP_PASSWORD=' + secrets.token_urlsafe(24)); print('SESSION_SECRET=' + secrets.token_urlsafe(48)); print('DEVICE_ID=' + str(secrets.randbelow(9 * 10**19) + 10**19))"
```

Do not put generated values in GitHub. Add them only to Vercel Environment Variables. Never publish `APP_PASSWORD`, `SESSION_SECRET`, or `CHATGPT_TOKEN`.

## Local development

Restore the readable source files, then install and run:

```bash
python unpack_sources.py
python -m venv .venv
# Windows:
.venv\\Scripts\\activate
# macOS/Linux:
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Open `http://127.0.0.1:8000`. A development-only session-signing secret is used locally when `SESSION_SECRET` is not set.

## Endpoints

- `/` — chat interface
- `/info` — build stamp and endpoint list
- `/chat` — GET or POST chat endpoint
- `/reset` — stateless reset endpoint

## Deployment notes

- Vercel instances are ephemeral, so conversation and parent-message identifiers are carried in an HMAC-signed token stored by the browser. The chat list and displayed message history remain in browser `localStorage`.
- The password gate uses HTTP Basic Authentication and protects both the UI and API routes. Do not remove it from a public deployment.
- The backend calls the Android ChatGPT app's internal `/backend-api/...` endpoints, not a documented public API. Hosting the code does not guarantee the upstream service will continue to accept these requests; its protocol or access requirements can change at any time.
- The function is configured for a maximum duration of 300 seconds. Actual limits depend on your Vercel plan and account settings.
- If you set `CHATGPT_TOKEN`, add it only in Vercel Environment Variables. It is never required in the source code.
