#!/usr/bin/env python3
"""Print one home recipe line: a dish and its single trick."""

import os

MAX_CHARS = 200

LINE = (
    "★ Mom's chicken soup: simmer the bones an hour, stir back "
    "a spoon of skimmed fat, finish with lemon — tastes like "
    "Sunday, argues like family."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
