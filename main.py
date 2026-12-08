#!/usr/bin/env python3
"""SNOOZECOIN - one-line memecoin pitch entry.

Writes a single funny memecoin pitch to /output/entry.txt.
Stdlib only, fully deterministic: the same line every run.
"""

import os

ENTRY = (
    "SNOOZECOIN: the only coin that lets you postpone your financial "
    "decisions nine minutes at a time, forever."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if not 1 <= len(ENTRY) <= 160:
        raise ValueError(f"entry is {len(ENTRY)} characters, gate is 1-160")
    if not ENTRY.strip():
        raise ValueError("entry must not be only whitespace")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    print(f"Wrote {len(ENTRY)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
