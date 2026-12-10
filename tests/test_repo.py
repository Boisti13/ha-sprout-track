"""Checks on the repository itself: versions and release notes."""

from __future__ import annotations

import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def _release_notes():
    spec = importlib.util.spec_from_file_location(
        "release_notes", ROOT / "scripts" / "release_notes.py"
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_changelog_has_the_manifest_version() -> None:
    """The version in manifest.json has its CHANGELOG section (the release notes)."""
    manifest = json.loads((ROOT / "custom_components/sprout_track/manifest.json").read_text())
    notes = _release_notes().section((ROOT / "CHANGELOG.md").read_text(), manifest["version"])
    assert notes, f"CHANGELOG.md has no section for v{manifest['version']}"


def test_release_notes_stop_at_the_next_version() -> None:
    """A section ends where the next one starts."""
    text = (
        "# Changelog\n\n## v0.2.0 — 2026-01-02\n\n### Added\n\n- B\n\n"
        "## v0.1.0 — 2026-01-01\n\n- A\n"
    )
    section = _release_notes().section
    assert section(text, "0.2.0") == "### Added\n\n- B\n"
    assert section(text, "0.1.0") == "- A\n"
    assert section(text, "0.3.0") is None
