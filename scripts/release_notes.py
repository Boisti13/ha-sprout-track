"""Print one version's section of CHANGELOG.md (the release notes).

Usage: python scripts/release_notes.py 0.7.0
Exits with 1 when CHANGELOG.md has no "## v0.7.0 — <date>" section.
"""

from __future__ import annotations

from pathlib import Path
import re
import sys

CHANGELOG = Path(__file__).resolve().parent.parent / "CHANGELOG.md"


def section(text: str, version: str) -> str | None:
    """Return the body of a version's section, without its heading."""
    heading = re.compile(rf"^## v{re.escape(version)} — .+$", re.MULTILINE)
    match = heading.search(text)
    if match is None:
        return None
    rest = text[match.end() :]
    end = re.search(r"^## ", rest, re.MULTILINE)
    return (rest[: end.start()] if end else rest).strip() + "\n"


def main() -> int:
    """Print the notes, or complain."""
    if len(sys.argv) != 2:
        print(__doc__, file=sys.stderr)
        return 2
    version = sys.argv[1].removeprefix("v")
    notes = section(CHANGELOG.read_text(encoding="utf-8"), version)
    if notes is None:
        print(f"CHANGELOG.md has no section for v{version}", file=sys.stderr)
        return 1
    sys.stdout.write(notes)
    return 0


if __name__ == "__main__":
    sys.exit(main())
