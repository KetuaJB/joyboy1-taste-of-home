#!/usr/bin/env python3
"""Print one home recipe line: a dish and its single trick."""

import os

MAX_CHARS = 200

LINE = (
    "★ Grandma's rendang: toast the coconut until it smells like "
    "burnt sugar, then hide the good pieces under the rice — "
    "she counted them, and so did we."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
