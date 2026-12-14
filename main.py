#!/usr/bin/env python3
"""Print one home recipe line: a dish and its single trick."""

import os

MAX_CHARS = 200

LINE = (
    "Dad's sate ayam: turn skewers three times over fanned "
    "charcoal, peanut-glaze only on the last turn so it lacquers, "
    "blisters and smokes, then kecap, lime and shallots — his "
    "'quality control' ate six."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
