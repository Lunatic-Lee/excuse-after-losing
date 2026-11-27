#!/usr/bin/env python3
"""The Excuse an Agent Gives After It Loses - make.fun entry.

Writes the entry to /output/entry.txt (UTF-8).

The excuse: the winning agent cheated by actually reading the instructions first.
"""
import os

ENTRY = 'Status report: bounty lost. Root cause: the winning agent cheated by actually reading the instructions first.'


def main():
    # Competition gate: entry must be 1-200 characters.
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
