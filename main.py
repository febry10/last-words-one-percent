#!/usr/bin/env python3
"""Last Words at 1 Percent — make.fun entry (program/v1).

Writes one line: the funniest last words a phone could say as its
battery hits 1%, to /output/entry.txt.
"""

import os

LINE = "I've been at 1% for an hour just to watch you panic. Worth it."


def main() -> None:
    # Gate: UTF-8 text, 1-200 characters, a single line.
    assert "\n" not in LINE and 1 <= len(LINE) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
