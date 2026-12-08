# GPT-6 Pro · Vercel + GitHub deployment

This package contains the original Flask chat backend and its browser UI, prepared for Vercel's Python Functions runtime.

## Files

- `app.py` — Vercel Flask entry point
- `gpt6.py` — backend and API routes
- `index.html` — chat UI
- `requirements.txt` — Python dependencies
- `vercel.json` — Vercel function configuration (300-second maximum)
- `.python-version` — Python 3.12
- `.env.example` — environment-variable template

## Deploy with GitHub (no command line required)

1. Download and extract this ZIP.
2. Create a new **public or private** repository on GitHub. Private is recommended.
3. Upload **all files and folders inside this project** to the repository root. Do not upload the ZIP as a single file.
4. Open [Vercel](https://vercel.com/), sign in, choose **Add New → Project**, and import that GitHub repository.
5. Leave the Framework Preset / Build Command / Output Directory on automatic defaults. Vercel detects the Flask app. Do not set a custom output directory.
6. Before deploying, open **Environment Variables** and add:

   | Name | Required | Value |
   |---|---:|---|
   | `APP_PASSWORD` | Yes | A strong password that the browser will ask for when opening the site |
   | `SESSION_SECRET` | Yes | A long random secret used to sign chat-session tokens |
   | `DEVICE_ID` | Recommended | A stable 20-digit number for this deployment |
   | `CHATGPT_TOKEN` | Optional | Only if your own setup requires a bearer token |

7. Click **Deploy**. After deployment, open the URL. Your browser will show a username/password prompt. The username can be anything; enter the `APP_PASSWORD` as the password.
8. When you change environment variables, redeploy the project for the changes to take effect.

## Generate secure values

Run this locally in Python to print values (do not paste them into GitHub):

```bash
python -c "import secrets; print('APP_PASSWORD=' + secrets.token_urlsafe(24)); print('SESSION_SECRET=' + secrets.token_urlsafe(48)); print('DEVICE_ID=' + str(secrets.randbelow(9 * 10**19) + 10**19))"
```

Copy each generated value into the matching Vercel environment variable. Use the same `SESSION_SECRET` and `DEVICE_ID` across Production and Preview environments if you need sessions to continue between them. Never share `APP_PASSWORD`, `SESSION_SECRET`, or `CHATGPT_TOKEN` publicly.

## Test endpoints

- `/` — chat interface
- `/info` — build stamp and endpoint list
- `/chat` — GET or POST chat endpoint
- `/reset` — reset endpoint (stateless; removing a chat from the UI clears its local entry)

## Important deployment notes

- Vercel runs this Flask app as a serverless function. SQLite persistence has been removed. Conversation and parent-message identifiers are carried in an HMAC-signed token saved by the browser, so requests can reach different function instances without depending on a local database.
- The chat list and displayed message history remain in the browser's `localStorage`. Clearing browser storage removes that local history.
- The password gate uses HTTP Basic Authentication. It protects the site and API routes; the browser displays its standard sign-in prompt.
- Do not remove the password protection on a public deployment. Otherwise other people can use your hosted backend and consume your upstream account/session.
- The backend calls the Android ChatGPT app's internal `/backend-api/...` endpoints, not a documented public API. Vercel can host this code, but the upstream service may change its protocol, reject requests, require account authentication, or stop working without notice. This package does not guarantee that the upstream endpoint will remain compatible.
- Vercel Hobby functions have a maximum duration of 300 seconds with Fluid compute according to Vercel's current limits. The project configures the function to 300 seconds; actual availability is still subject to your Vercel plan and account settings.
- The app does not store or expose your bearer token in the browser. If you use `CHATGPT_TOKEN`, add it only in Vercel Environment Variables, never to source code or GitHub.

## Run locally (optional)

```bash
python -m venv .venv
# Windows:
.venv\\Scripts\\activate
# macOS/Linux:
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Open `http://127.0.0.1:8000`. For a local session, the backend uses a development-only signing secret if `SESSION_SECRET` is not set. Set your own `.env` values for a closer production test; the `.env` file is ignored by Git.
