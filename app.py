"""Public Vercel entry point for GPT-6 Astra.

Restore the packaged Flask backend and UI into /tmp, then disable the optional
HTTP Basic Auth before-request hook. Conversation continuity remains protected
by the signed session_id token; browser history is stored separately per visitor.
"""
from __future__ import annotations

import base64
import gzip
import logging
import sys
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent
RUNTIME_DIR = Path("/tmp/gpt6-astra-runtime")
RUNTIME_DIR.mkdir(parents=True, exist_ok=True)

for filename in ("gpt6.py", "index.html"):
    asset = PROJECT_DIR / f"{filename}.gz.b64"
    if not asset.is_file():
        raise RuntimeError(f"Missing deployment asset: {asset.name}")
    encoded = asset.read_text(encoding="ascii").strip()
    source_bytes = gzip.decompress(base64.b64decode(encoded, validate=True))
    (RUNTIME_DIR / filename).write_bytes(source_bytes)

runtime_path = str(RUNTIME_DIR)
if runtime_path not in sys.path:
    sys.path.insert(0, runtime_path)

from gpt6 import app  # noqa: E402

# This deployment is intentionally public. Remove only the Basic-Auth gate;
# leave other request hooks (session handling, CORS, etc.) untouched.
_removed_auth_hooks = []
for scope, hooks in list(app.before_request_funcs.items()):
    kept = []
    for hook in hooks:
        name = getattr(hook, "__name__", "").lower()
        module = getattr(hook, "__module__", "").lower()
        if any(marker in name for marker in ("auth", "basic", "password", "login")):
            _removed_auth_hooks.append(f"{module}.{name}")
        else:
            kept.append(hook)
    app.before_request_funcs[scope] = kept

if _removed_auth_hooks:
    logging.warning("Public deployment: disabled HTTP auth hooks: %s", _removed_auth_hooks)
else:
    logging.warning(
        "No clearly named HTTP auth hook was found. If the Basic Auth popup remains, "
        "the backend uses a route decorator and must be updated at source."
    )

__all__ = ["app"]

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, debug=False)
