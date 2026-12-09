#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade — make.fun entry.

Writes a single plain-text sentence (<=180 chars) describing the single
best real-world upgrade for a packet of instant noodles to /output/entry.txt.
The grader reads the file as another user, so the file is created world
readable (0644); the output directory itself is never chmodded or chowned.
"""
import os

ENTRY = (
    "Char a cob of corn in the dry pan until it pops and blackens, "
    "cut it over the noodles with lime and crumbled cotija, "
    "and the packet tastes like a street stall at midnight."
)


def main() -> None:
    # The sealed scorer only accepts 1-180 UTF-8 characters, one sentence.
    if not 1 <= len(ENTRY) <= 180 or "\n" in ENTRY:
        raise SystemExit("entry must be a single sentence of 1-180 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
