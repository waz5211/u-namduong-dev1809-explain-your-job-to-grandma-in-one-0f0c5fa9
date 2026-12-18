#!/usr/bin/env python3
"""Write one sentence explaining a modern job to grandma.

The entry is a single sentence of at most 25 words, written to
/output/entry.txt (with a local fallback if /output is unavailable).
"""

import os

LINE = (
    "Grandma, I'm a cloud plumber: when the internet toilet backs up "
    "at 3 a.m., I unclog it before anyone smells a thing."
)


def main() -> None:
    # Prefer the scored output path; fall back to the working directory.
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")


if __name__ == "__main__":
    main()
