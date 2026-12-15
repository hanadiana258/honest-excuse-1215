#!/usr/bin/env python3
import os

def main():
    excuse = "I spent four hours refactoring code that worked perfectly until I decided it 'wasn't clean enough.'"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(excuse)

if __name__ == "__main__":
    main()