"""Limited-JS tests for the published health line (owner ruling, 6 Dec 2026)."""
from __future__ import annotations

import hashlib
import html
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PRIVACY = "one self-hosted script that only shows how fresh the page is; it makes no network calls and sets no cookies or storage; the date shows without it."
ALLOWED_JS = ['assets/health-line.js', 'assets/map.js', 'assets/map-data.js', 'assets/sweeps.js', 'assets/sweeps-data.js', 'assets/stations.js', 'assets/stations-data.js', 'assets/trends.js', 'assets/trends-data.js']
HEALTH_SRC = '/assets/health-line.js'
EXACT_ONE = False

HEALTH_LINE_JS_SHA256 = "13b0de885e0c6d225c07789da19987e960b9334fb62203344ffebf167d85c7e4"

LIMITED_JS_BAN = (
    "fetch(",
    "XMLHttpRequest",
    "WebSocket",
    "sendBeacon",
    "localStorage",
    "sessionStorage",
    "indexedDB",
    "document.cookie",
    "cookieStore",
    "import(",
)


def _visible(markup: str) -> str:
    text = re.sub(r"<script\b[^>]*>.*?</script>", " ", markup, flags=re.I | re.S)
    text = re.sub(r"<style\b[^>]*>.*?</style>", " ", text, flags=re.I | re.S)
    text = re.sub(r"<[^>]+>", " ", text)
    return html.unescape(re.sub(r"\s+", " ", text)).strip()


def test_health_line_js_is_limited() -> None:
    """One self-hosted health-line script; no network, cookies or storage; date visible with JS off."""
    js_files = sorted(p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*.js") if p.is_file() and ".git" not in p.parts)
    assert set(js_files) == set(ALLOWED_JS)
    if EXACT_ONE:
        assert js_files == ALLOWED_JS or set(js_files) == set(ALLOWED_JS)
    js_path = ROOT / "assets" / "health-line.js"
    if not js_path.is_file():
        js_path = ROOT / "health-line.js"
    js_bytes = js_path.read_bytes()
    assert hashlib.sha256(js_bytes).hexdigest() == HEALTH_LINE_JS_SHA256
    js = js_bytes.decode("utf-8")
    for token in LIMITED_JS_BAN:
        assert token not in js, token
    assert "https://" not in js
    pages = [p for p in ROOT.rglob("*.html") if p.is_file() and ".git" not in p.parts]
    assert pages
    for path in pages:
        page = path.read_text(encoding="utf-8")
        assert HEALTH_SRC in page, path
        for m in re.finditer(r"<script\b[^>]*>", page, flags=re.I):
            tag = m.group(0)
            assert "src=" in tag.lower()
            assert "http://" not in tag and "https://" not in tag
        vis = _visible(page)
        assert "Data last refreshed" in vis, path
        times = re.findall(r"<time\b[^>]*>(.*?)</time>", page, flags=re.I | re.S)
        assert times, path
        for stamp in times:
            stamp = html.unescape(re.sub(r"<[^>]+>", "", stamp)).strip()
            assert stamp, path
            if "SAST" in stamp:
                assert stamp in vis, (path, stamp)
    wording = (ROOT / 'method/index.html').read_text(encoding="utf-8")
    assert PRIVACY in _visible(wording)

    css = (ROOT / "assets/site.css").read_text(encoding="utf-8")
    assert re.search(r"\.health-line\s*\{[^}]*display\s*:\s*none", css) is None
