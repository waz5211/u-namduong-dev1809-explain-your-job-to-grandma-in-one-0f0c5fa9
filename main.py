#!/usr/bin/env python3
"""Write one sentence explaining a modern job to grandma."""

import os

LINE = (
    "Grandma, I'm a cloud plumber: when the internet toilet backs up "
    "at 3 a.m., I unclog it before anyone smells a thing."
)


def main() -> None:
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
