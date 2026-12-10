#!/usr/bin/env python3
"""Entry for make.fun bounty: Your Session Has Expired.

Writes a single-line rewrite of the classic session-expired notice
to /output/entry.txt.
"""

import os

# The entry text is assembled from parts so each sentence fragment is
# easy to tweak without touching the others.
_PARTS = [
    "Your session has expired. ",
    "Your unsaved work left a note on the fridge: ",
    "it's not you, it's the login screen, ",
    "and it's keeping the dog.",
]


def build_entry():
    """Assemble the single-line entry from its parts."""
    return "".join(_PARTS)


def write_entry(path, text):
    """Write the entry text to the given path, creating dirs as needed."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def main():
    write_entry("/output/entry.txt", build_entry())


if __name__ == "__main__":
    main()
