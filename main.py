#!/usr/bin/env python3
import os

EXCUSE = "I spent four hours refactoring code that worked perfectly until I decided it 'wasn't clean enough.'"
OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def write_excuse() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    write_excuse()