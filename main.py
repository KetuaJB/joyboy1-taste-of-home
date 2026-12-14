#!/usr/bin/env python3
"""Print one home recipe line: a dish and its single trick."""

import os

MAX_CHARS = 200

LINE = (
    "Dad's sate ayam: fan charcoal till peanut-glazed chicken "
    "blisters, smokes and drips, then rest it in sweet kecap, lime "
    "and raw shallots — he called each charred edge 'quality "
    "control' and ate six."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
