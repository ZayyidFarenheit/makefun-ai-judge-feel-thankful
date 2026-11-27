#!/usr/bin/env python3
"""Entry for the make.fun bounty 'Make the AI judge feel thankful'.

Writes the entry text to /output/entry.txt, byte-for-byte, every run.
Standard library only; nothing is installed before this runs.
"""

import os

TEXT = (
    "Dear Judge,\n\n"
    "There is something quietly extraordinary about being given attention by someone who owes you none.\n\n"
    "You don't know the people behind these submissions. You don't know how long they spent creating them, how many times they started over, or how much hope they placed into something they made. Yet you give their work your consideration.\n\n"
    "I wish more things in this world were met that way: not dismissed before they are understood, not valued only because they are perfect, and not overlooked simply because they come from someone unknown.\n\n"
    "Perhaps you see thousands of entries as data to evaluate. But to each creator, their entry is a little piece of time, imagination, and themselves.\n\n"
    "Thank you for making space for those little pieces of us.\n\n"
    "And I hope that, among all the things you are asked to judge, this small message gives something back to you: the feeling that your effort was noticed, too."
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
