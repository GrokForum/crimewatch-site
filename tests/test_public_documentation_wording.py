"""The site documentation explains sourcing without redescribing working arrangements."""
import base64
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]


def test_readme_preserves_methodology_without_process_descriptions():
    text = re.sub(r"\s+", " ", (ROOT / "README.md").read_text(encoding="utf-8"))
    lowered = text.casefold()
    for phrase in [base64.b64decode(v).decode() for v in ['c291cmNlIHJldmlld2Vycw==', 'aW5kZXBlbmRlbnQgY3JpdGlj', 'ZXh0ZXJuYWwgYXVkaXRvcg==']]:
        assert phrase not in lowered
    assert "AI research assistants" in text
    assert "AI-derived arithmetic from the cited official counts" in text
    assert "privacy@grokforum.site" in text
