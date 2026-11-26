"""The Internet in One Word.

Writes the single word that best sums up the internet to /output/entry.txt.
Deterministic: the same word, no newline, every run.

Why this word: the modern internet is not a library or a mall, it is
one endless group chat — everyone talking at once, nobody in charge.
"""

import os

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")
WORD = "Groupchat"


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
