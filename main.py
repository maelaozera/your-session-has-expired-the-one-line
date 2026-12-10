#!/usr/bin/env python3
"""Entry for make.fun bounty: Your Session Has Expired.

Writes a single-line rewrite of the classic session-expired notice
to /output/entry.txt.
"""

import os

ENTRY = (
    "Your session has expired. Your unsaved work left a note on the fridge: "
    "it's not you, it's the login screen, and it's keeping the dog."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
