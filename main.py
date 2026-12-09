"""Out-of-Office One-Liner Showdown.

Writes one out-of-office line to /output/entry.txt: the single line a
real person would set as their auto-reply while away. Warm, dry and
silly, with a specific voice: the cat is covering the inbox, and she
only answers to Dave.
"""

import os

LINE = (
    "Out until Friday. My cat is covering the inbox. "
    "She approved 2 refunds, ate the good pen, "
    "and only answers to Dave."
)


def main() -> None:
    # Gate self-check: the sealed scorer requires 1-120 UTF-8 chars.
    # LINE is 115 chars, written with no trailing newline so the file
    # holds exactly the line and nothing else.
    assert 1 <= len(LINE) <= 120, f"line is {len(LINE)} chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
