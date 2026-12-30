"""The site documentation explains sourcing without redescribing working arrangements."""
import base64
import html
from pathlib import Path
import re
import subprocess
import unicodedata

import pytest

ROOT = Path(__file__).resolve().parents[1]

REMOVED = [
    base64.b64decode(value).decode()
    for value in [
        'd2F2ZSAyIHNoYXJlZCBncm91bmR3b3Jr',
        'c291cmNlIHJldmlld2Vycw==',
        'aW5kZXBlbmRlbnQgY3JpdGlj',
        'ZXh0ZXJuYWwgYXVkaXRvcg==',
        'YWR2aXNvcnkgYW5kIGRvZXNuJ3QgYmxvY2sgcHVibGlzaGluZw==',
        'bm90IG1lcmdlZCB3aXRob3V0IGluZGVwZW5kZW50IHByaXZhY3kgcmV2aWV3',
    ]
]


TAG = re.compile(r"<!--.*?-->|</?[A-Za-z][^>]*>|<![^>]*>", re.S)
INLINE_TAGS = {
    "a", "abbr", "b", "bdi", "bdo", "cite", "code", "data", "dfn", "em",
    "font", "i", "kbd", "mark", "q", "s", "samp", "small", "span", "strong",
    "sub", "sup", "time", "u", "var", "wbr",
}


def remove_invisible(text):
    return "".join(
        c for c in text
        if unicodedata.category(c) != "Cf" and c not in "\u034f\u180e"
    )


def normalize(text, tags="space"):
    text = remove_invisible(unicodedata.normalize("NFKC", text))
    while True:
        decoded = remove_invisible(html.unescape(unicodedata.normalize("NFKC", text)))
        if decoded == text:
            break
        text = decoded

    def replacement(match):
        tag = match.group(0)
        if tags == "remove":
            return ""
        if tags == "inline":
            name = re.match(r"</?([A-Za-z][\w:-]*)", tag)
            if name and (name.group(1).casefold() in INLINE_TAGS):
                return ""
            if tag.startswith("<!--"):
                return ""
        return " "

    text = TAG.sub(replacement, text)
    text = remove_invisible(text).replace("’", "'").casefold()
    return re.sub(r"[\s\-]+", " ", text).strip()


def removed_phrases(text):
    variants = [normalize(text, mode) for mode in ("space", "inline", "remove")]
    return [
        phrase for phrase in REMOVED
        if any(normalize(phrase) in variant for variant in variants)
    ]


def documentation_files():
    if (ROOT / ".git").exists():
        files = subprocess.check_output(
            ["git", "-C", str(ROOT), "ls-files", "-z"]
        ).decode("utf-8").split("\0")
    else:
        # Exported source trees have no Git metadata.
        files = [
            path.relative_to(ROOT).as_posix()
            for path in ROOT.rglob("*")
            if path.is_file()
        ]
    return sorted(
        name for name in files
        if Path(name).suffix.lower() in {".md", ".markdown"}
        and Path(name).parts[0] != "changes"
        and ".git" not in Path(name).parts
    )


def test_documentation_does_not_repeat_process_descriptions():
    files = documentation_files()
    assert "README.md" in files
    failures = {}
    for name in files:
        found = removed_phrases((ROOT / name).read_text(encoding="utf-8"))
        if found:
            failures[name] = len(found)
    assert not failures


def test_readme_preserves_methodology_without_process_descriptions():
    text = re.sub(r"\s+", " ", (ROOT / "README.md").read_text(encoding="utf-8"))
    assert "AI research assistants" in text
    assert "AI-derived arithmetic from the cited official counts" in text
    assert "privacy@grokforum.site" in text


@pytest.mark.parametrize("index", range(len(REMOVED)))
def test_documentation_detection_handles_split_inline_tags(index):
    phrase = REMOVED[index]
    split = phrase[:2] + "<span></span>" + phrase[2:]
    assert removed_phrases(split)
    encoded = "&#" + str(ord(phrase[0])) + ";" + phrase[1:2] + "\u200b" + phrase[2:]
    assert removed_phrases(encoded.upper().replace(" ", "\n  "))
    assert removed_phrases("<p>Before</p><p>" + phrase.replace(" ", "</p><p>") + "</p>")
    assert not removed_phrases(
        "AI research assistants draft the figures. Every figure links to its source. "
        "Content that names a private person is not published without an independent privacy check."
    )
