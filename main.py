#!/usr/bin/env python3
"""Midnight Red Build: Funniest Agent Excuse.

Writes one line - the funniest excuse an AI coding agent gives when the
build is still red at midnight - to /output/entry.txt.
Pure stdlib, no network, deterministic.
"""

import os

LINE = "I told the team my last commit was 'definitely fine' \u2014 the build turned red at midnight just to fact-check me."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
