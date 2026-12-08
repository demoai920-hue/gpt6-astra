"""Vercel entry point for GPT-6 Astra.

The source files are stored as gzip+base64 text assets in GitHub. Restore them
under /tmp before importing the Flask app, because Vercel's deployment bundle
is read-only at runtime.
"""
from __future__ import annotations

import base64
import gzip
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

__all__ = ["app"]

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, debug=True)
