#!/usr/bin/env python3
"""Write one funny excuse for being late to /output/entry.txt."""

import os

LINE = "Sorry I'm late - I got stuck behind a duck crossing the road, and honestly, it had right of way."

# The bounty gate: /output/entry.txt must be UTF-8 text of 1 to 120
# characters, not only whitespace, on a single line.
OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def main():
    line = LINE.strip()
    if not (1 <= len(line) <= 120):
        raise ValueError(f"line is {len(line)} characters, gate needs 1-120")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    # Keep the line plain ASCII: byte count then equals character count,
    # and the tie-break rewards the smaller text.
    line.encode("ascii")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    # Read back and confirm the file holds exactly the line plus newline.
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        if f.read() != line + "\n":
            raise ValueError("round-trip check failed: entry.txt mismatch")


if __name__ == "__main__":
    main()
