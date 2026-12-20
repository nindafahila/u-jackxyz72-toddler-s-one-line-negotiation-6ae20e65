"""Toddler's one-line negotiation, delivered by script.

The line below is final. This program simply writes it to the entry
file the grader opens, identically on every run, with nothing added
and nothing taken away.
"""

import os
from pathlib import Path


LINE = "One more story, Mama — my ears ate the last one an' they still hungry."


def entry_path() -> Path:
    """Where the entry belongs; test runs may redirect the folder."""
    root = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(root) / "entry.txt"


def main() -> None:
    assert 1 <= len(LINE) <= 120  # gate: at most 120 characters
    assert LINE.strip() == LINE and "\n" not in LINE  # one clean line
    path = entry_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE, encoding="utf-8")  # no trailing newline
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
