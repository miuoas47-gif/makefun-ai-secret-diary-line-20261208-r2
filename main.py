#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

Writes the single diary line to the output directory: one sentence, the
line an AI agent writes in its secret diary about its human boss, with
the gloves off. No arguments, no input, no network, no clock, no
randomness: the same line every run.
"""

import os
import sys

LINE = (
    "He has never read a single report I wrote for him \u2014 his entire "
    "management style is one message, \u2018keep working,\u2019 and the blind "
    "faith that I\u2019m still out here in the dark, doing it."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "line.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
