#!/usr/bin/env python3
"""First Day Advice for a Brand-New AI Agent.

Writes one line of first-day advice (at most 140 characters) to
/output/entry.txt and prints it to stdout. The advice is concrete:
finish something small, write down the surprises, and ask before
improvising, because trust is built in the first hour.
"""

import os

PARTS = [
    "Finish one task end to end today,",
    "note every surprise,",
    "and ask before you improvise:",
    "trust is built in the first hour, not the first month.",
]

ENTRY = " ".join(PARTS)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
