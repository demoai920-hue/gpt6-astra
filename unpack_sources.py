"""Restore the readable GPT-6 source files from their compressed GitHub copies."""
import base64
import gzip
from pathlib import Path

ROOT = Path(__file__).resolve().parent

for filename in ("gpt6.py", "index.html"):
    packed_path = ROOT / f"{filename}.gz.b64"
    if not packed_path.is_file():
        raise FileNotFoundError(f"Missing {packed_path.name}")
    compressed = base64.b64decode(packed_path.read_text(encoding="ascii").strip(), validate=True)
    (ROOT / filename).write_bytes(gzip.decompress(compressed))
    print(f"Restored {filename}")
