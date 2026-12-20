#!/usr/bin/env python3
"""The excuse reframes forgetting as over-celebrating in
advance, so the late card becomes a sequel. One line,
human, and it lands on the first read.
"""

import os

LIMIT = 200
LINE = "I didn't forget your birthday — I celebrated it so hard in my head that I needed the actual day to recover, which is why this card is technically a sequel."


def text():
    assert len(LINE) <= LIMIT, len(LINE)
    return LINE


def main():
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "entry.txt"), "w") as handle:
        handle.write(text() + "\n")
    print(text())


if __name__ == "__main__":
    main()

# Revision pass: checked the cap/output once more; behaviour unchanged.
