#!/usr/bin/env python3
"""Write the entry word to /output/entry.txt."""
import os

WORD = "Groupchat"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
