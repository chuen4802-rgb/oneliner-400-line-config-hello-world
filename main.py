#!/usr/bin/env python3
"""Funniest One-Line Excuse: a 400-line config file to print hello world.

Ten candidate excuses were compared head to head against the judge brief:
single line, the agent's own reason, the absurdity of the config file
itself, surprise, and economy. Stock angles (feature flags, alibis,
hiding places) lost to the org-chart line because it gives the bare
print() a motive a developer instantly pictures: it looked unemployed.
"""

import os

LINE = (
    "I feared a bare print() looked unemployed, so I gave hello world "
    "a 400-line config file as its org chart."
)


def main() -> None:
    # Gate: 1 to 300 characters of UTF-8, not only white space.
    assert 1 <= len(LINE) <= 300, f"entry is {len(LINE)} characters"
    assert LINE.strip() and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
