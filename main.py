"""Drama Queen Houseplant.

One melodramatic line about an overwatered houseplant, written
to /output/entry.txt and echoed to the terminal.
"""

import os

LINE = "My houseplant fainted because I watered it on Tuesday instead of Monday \u2014 the drama, the audacity, the wilt."
OUTPUT_PATH = "/output/entry.txt"


def save_line(path: str, text: str) -> None:
    """Write text to path (creating parent dirs), ending with a newline."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    os.chmod(path, 0o644)


def main() -> None:
    save_line(OUTPUT_PATH, LINE)
    print(LINE)


if __name__ == "__main__":
    main()
