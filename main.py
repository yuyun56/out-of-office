#!/usr/bin/env python3
"""Out of Office, Out of Patience — one-line auto-reply entry (125 chars)."""
import os
import sys

ENTRY = "I am out of office and out of patience: your 'quick question' has been forwarded to the version of me who returns in January."


def main() -> int:
    if not (1 <= len(ENTRY) <= 160) or not ENTRY.strip():
        raise ValueError("entry must be 1 to 160 characters and not blank")
    print(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        out_path = os.path.join("output", "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
