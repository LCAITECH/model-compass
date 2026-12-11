"""Static file URLs that change whenever the file does.

The CDN in front of the public site rewrites Cache-Control, so browsers keep
CSS/JS for hours whatever the app asks for. A content hash in the URL makes a
changed file a new URL, which no cache can answer with the old copy.
"""

from functools import cache
from hashlib import sha256
from pathlib import Path

STATIC_DIR = Path(__file__).resolve().parent / "static"


@cache
def static_url(name: str) -> str:
    digest = sha256((STATIC_DIR / name).read_bytes()).hexdigest()[:10]
    return f"/static/{name}?v={digest}"
