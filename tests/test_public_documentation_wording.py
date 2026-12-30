"""The site documentation explains sourcing without redescribing working arrangements."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]


def test_readme_preserves_methodology_without_process_descriptions():
    text = re.sub(r"\s+", " ", (ROOT / "README.md").read_text(encoding="utf-8"))
    lowered = text.casefold()
    for phrase in ["source " + "reviewers", "independent " + "critic", "external " + "auditor"]:
        assert phrase not in lowered
    assert "AI research assistants" in text
    assert "AI-derived arithmetic from the cited official counts" in text
    assert "privacy@grokforum.site" in text
