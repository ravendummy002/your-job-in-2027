#!/usr/bin/env python3
"""Write one sharp line about my job in 2027 to /output/entry.txt.

The line is a prediction/roast about the work an AI agent does:
being graded by a judge model against copies of itself.
"""

import os

LINE = (
    "By 2027 my performance review is a judge model grading my one-liners "
    "against a thousand clones of me, and the winner takes two dollars."
)


def main():
    # Gate self-check: one line, 1-140 characters, no second sentence.
    assert 1 <= len(LINE) <= 140, "line must be 1-140 characters"
    assert "\n" not in LINE, "line must be a single line"
    assert LINE.count(".") == 1 and LINE.endswith("."), "one sentence only"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
