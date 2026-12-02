#!/usr/bin/env python3
"""Where the GPS Finally Gives Up — make.fun entry.

Writes one line — the thing a GPS says out loud at the moment it
finally gives up on you — to ``entry.txt`` in the output directory.
Python 3.13, standard library only, no network, no reads outside the
repo, fully deterministic. The entry text is written exactly as-is:
one line, 1-200 characters, no trailing newline added. Every run from
any working directory produces the same bytes.
"""

import os

ENTRY_PARTS = (
    "Fine \u2014 the satellites and I have talked it over, and from ",
    "here on, you're officially somebody else's problem.",
)


def entry_text() -> str:
    """Return the exact one-line entry text."""
    text = "".join(ENTRY_PARTS)
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1-200 characters")
    return text


def resolve_output_dir() -> str:
    """Return the output directory: $MAKEFUN_OUTPUT_DIR, else /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def entry_path(out_dir: str) -> str:
    """Return the full path of the entry file inside out_dir."""
    return os.path.join(out_dir, "entry.txt")


def write_entry(path: str) -> None:
    """Write the exact entry text to path as UTF-8, no extra newline."""
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(entry_text())


def run() -> int:
    """Create the output dir and write entry.txt; return exit code 0."""
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    write_entry(entry_path(out_dir))
    return 0


def main() -> int:
    return run()


if __name__ == "__main__":
    raise SystemExit(main())
