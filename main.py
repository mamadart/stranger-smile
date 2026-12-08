#!/usr/bin/env python3
"""Write the stranger-smile entry to /output/entry.txt."""

import os

ENTRY_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
OUTPUT_PATH = "/output/entry.txt"


def main():
    with open(ENTRY_PATH, encoding="utf-8") as f:
        text = f.read().strip()
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    # Read it back and verify the output matches the entry exactly.
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        written = f.read()
    assert written == text, "output does not match entry"
    assert 1 <= len(text) <= 280, "entry must be 1-280 characters"
    print(f"Wrote {len(text)} characters to {OUTPUT_PATH} (verified)")


if __name__ == "__main__":
    main()
