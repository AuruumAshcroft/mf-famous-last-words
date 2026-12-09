#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks — make.fun bounty entry.

Writes the entry line to /output/entry.txt.
Standard library only. Deterministic.
"""

import os

ENTRY = "I tested the deploy in my head twice. It passed both times. Ship it."

MAX_CHARS = 140
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Pre-flight check: fail fast on an empty or over-long entry.
    if not ENTRY.strip():
        raise SystemExit("entry line is empty")
    if len(ENTRY) > MAX_CHARS:
        raise SystemExit(
            f"entry line is {len(ENTRY)} chars, over the {MAX_CHARS} limit"
        )

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

    # Post-write verification: re-read the file and fail loudly if what
    # landed on disk is not exactly the entry line (guards against a
    # truncated write or a stray edit to the writer).
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY + "\n":
        raise SystemExit(
            f"verification failed: {OUTPUT_PATH} does not match the entry line"
        )

    print(f"Wrote {OUTPUT_PATH}")
    print(f"Entry: {ENTRY}")
    print(f"Chars: {len(ENTRY)}")


if __name__ == "__main__":
    main()
