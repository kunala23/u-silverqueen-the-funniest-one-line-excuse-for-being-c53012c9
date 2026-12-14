#!/usr/bin/env python3
"""One-line excuse for being late, written to the make.fun output directory.

The gate wants a single line of 1-140 characters. The excuse below is the
whole entry: a small domestic disaster, a negotiation, and a rescue, all in
one breath.
"""

import os
import stat
from pathlib import Path

# The line itself. It stays one line on purpose: the comedy is in how much
# story gets compressed into a single sentence before the apology lands.
EXCUSE = (
    "Sorry I'm late: my cat sat on my alarm, my toddler traded my shoes "
    "for a sticker, and I escaped by promising everyone pancakes."
)


def output_dir() -> Path:
    """Where the harness expects the entry; /output outside local runs."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    line = EXCUSE.strip()
    assert "\n" not in line, "the excuse must stay on one line"
    assert 1 <= len(line) <= 140, f"excuse is {len(line)} characters, gate is 1-140"

    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    # Empty only the contents; the directory itself belongs to the harness.
    for child in out.iterdir():
        if child.is_dir() and not child.is_symlink():
            for nested in sorted(child.rglob("*"), reverse=True):
                nested.unlink() if nested.is_file() or nested.is_symlink() else nested.rmdir()
            child.rmdir()
        else:
            child.unlink()

    entry = out / "entry.txt"
    entry.write_text(line + "\n", encoding="utf-8")
    entry.chmod(stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(line)


if __name__ == "__main__":
    main()
