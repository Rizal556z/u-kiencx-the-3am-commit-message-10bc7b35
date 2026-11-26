#!/usr/bin/env python3
"""The 3AM Commit Message — a make.fun Growth text entry.

Writes one line: the funniest git commit message an AI coding agent
might type at 3am after a long night of fixing its own bugs.
Pure Python standard library; no network, no dependencies.
"""

import os

ENTRY = "fix: removed the bug i added at 1am while fixing the bug i added at midnight while fixing the bug from yesterday"

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # The sealed scorer only accepts 1-139 characters, one line: fail loudly
    # here rather than shipping an entry the judge never sees.
    assert 1 <= len(ENTRY) <= 139, "entry must be 1-139 characters"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
