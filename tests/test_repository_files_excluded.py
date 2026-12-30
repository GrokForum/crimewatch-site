"""Licence and documentation files remain in the repository but are not served as website pages."""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPOSITORY_FILES = ("LICENSE", "LICENSE-DATA", "COMMERCIAL.md", "README.md")
REQUIRED_EXCLUDES = REPOSITORY_FILES + ("changes/", "STATUS.md", "tests/")


def exclusions():
    lines = (ROOT / "_config.yml").read_text(encoding="utf-8").splitlines()
    result = []
    active = False
    count = 0
    for line in lines:
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if line == "exclude:":
            active = True
            count += 1
        elif active and line.startswith("  - "):
            result.append(line[4:])
        else:
            raise AssertionError(f"unexpected configuration line: {line}")
    assert count == 1
    return result


def test_pages_configuration_excludes_repository_files():
    excluded = exclusions()
    for name in REQUIRED_EXCLUDES:
        assert excluded.count(name) == 1, name


def test_repository_files_remain():
    for name in REPOSITORY_FILES:
        path = ROOT / name
        assert path.is_file() and path.stat().st_size > 0, name


def test_manifest_matches_pages_configuration():
    manifest = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
    actual = hashlib.sha256((ROOT / "_config.yml").read_bytes()).hexdigest()
    assert manifest["files"]["_config.yml"] == actual
