#!/usr/bin/env python3
"""The Router's Alibi — a make.fun bounty entry.

Writes one comedic line to /output/entry.txt: the excuse a WiFi router
gives for dropping the connection at exactly the wrong moment.
Pure Python 3.13 stdlib, no network, fully deterministic.
"""

import os
import sys

LINE = (
    "Sorry for the outage — I listened in on your job interview, "
    "caught you lying about Excel, and dropped the call on principle."
)


def main() -> None:
    path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
