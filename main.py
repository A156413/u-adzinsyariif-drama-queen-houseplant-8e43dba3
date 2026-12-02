#!/usr/bin/env python3
"""Drama Queen Houseplant - make.fun entry.

Writes a single line to /output/entry.txt.
"""

import os

LINE = "My houseplant fainted because I watered it on Tuesday instead of Monday \u2014 the drama, the audacity, the wilt."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(OUTPUT_PATH, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
