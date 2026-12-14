#!/usr/bin/env python3
"""Write one original funny line about daily life with AI assistants."""

import os

LINE = (
    "Our assistant takes orders only from my toddler: lights purple, "
    "timer set to dinosaur o'clock, and apparently I'm the guest now."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
