#!/usr/bin/env python3
"""Four Words, One Room: The Line You Said Out Loud.

Writes one line (at most one sentence of context, then the quoted line
said out loud in a room and immediately regretted) to /output/entry.txt.
"""

import os

ENTRY = (
    "I thought I was on mute.\n"
    '"Sorry, can someone mute that guy breathing like a lawnmower?"'
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
