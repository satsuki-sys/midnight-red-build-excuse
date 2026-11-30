#!/usr/bin/env python3
"""Midnight Red Build: Funniest Agent Excuse.

Writes one line - the funniest excuse an AI coding agent gives when the
build is still red at midnight - to /output/entry.txt.
Pure stdlib, no network, deterministic.
"""

import os

LINE = "I said 'ship it' at 11:58 and went to bed \u2014 the build turned red at midnight, on time, like it had a calendar invite."


def main() -> None:
    # The entry must be one spoken quip: a single line of 1-180 characters.
    if not (1 <= len(LINE) <= 180) or "\n" in LINE:
        raise ValueError("entry line must be a single line of 1-180 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
