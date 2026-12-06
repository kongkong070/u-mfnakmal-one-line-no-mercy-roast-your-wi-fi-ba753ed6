#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Wi-Fi.

Writes a single brutal line (at most 180 characters) roasting my own
Wi-Fi network to entry.txt inside the output directory.
"""

import os
import sys
from pathlib import Path

ROAST = (
    "My Wi-Fi shows five bars, drops calls at 'can you hear me?', "
    "and only revives when unplugged - it's not internet, "
    "it's an appliance with commitment issues."
)


def output_dir() -> Path:
    if len(sys.argv) > 1:
        return Path(sys.argv[1])
    env = os.environ.get("OUTPUT_DIR")
    if env:
        return Path(env)
    return Path("/output")


def clear_children(directory: Path) -> None:
    # The grader mounts the output directory as a bind mount, so the
    # directory itself must never be removed; clear only its children.
    for child in directory.iterdir():
        if child.is_dir() and not child.is_symlink():
            clear_children(child)
            child.rmdir()
        else:
            child.unlink()


def validate(text: str) -> str:
    """Enforce the gate locally: one line, 1 to 180 characters."""
    cleaned = " ".join(text.split())
    if not cleaned:
        raise ValueError("roast must not be empty or only white space")
    if len(cleaned) > 180:
        raise ValueError(f"roast is {len(cleaned)} characters, over the 180 cap")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("roast must be a single line")
    return cleaned


def main() -> int:
    roast = validate(ROAST)
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    clear_children(target_dir)
    (target_dir / "entry.txt").write_text(roast + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
