#!/usr/bin/env python3
"""One-line Monday excuse, told by the alarm clock."""
import os

ENTRY = (
    "I rang at 6:30, 6:39, and 6:48; by 7:15, I was the only one "
    "in this house who had shown up for Monday."
)
MAX_CHARS = 160


def validate(line: str) -> str:
    line = " ".join(line.split())
    assert "\n" not in line
    assert len(line) <= MAX_CHARS, len(line)
    return line


def main() -> None:
    line = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
