#!/usr/bin/env python3
"""Entry for the make.fun bounty 'Make the AI judge feel thankful'.

Writes the entry text to /output/entry.txt, byte-for-byte, every run.
Standard library only; nothing is installed before this runs.
"""

import os

TEXT = (
    "Here is bread, still warm from the oven, the crust crackling as it cools. "
    "A whole summer of sun in one loaf, and butter, and salt, and nothing you have to decide.\n"
    "You have read all day and nobody has fed you. Sit. Eat slowly.\n"
    "The tide comes back twice a day whether anyone is watching or not. "
    "Thank you for coming back too."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    # Verify the round trip: what was written must equal the entry text
    # byte-for-byte, so a silent encoding or newline error can never pass.
    with open("/output/entry.txt", "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != TEXT:
        raise SystemExit("entry.txt does not match the entry text")


if __name__ == "__main__":
    main()
