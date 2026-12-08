"""Vercel entry point. The Flask application is defined in gpt6.py."""
from gpt6 import app

__all__ = ["app"]

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, debug=True)
