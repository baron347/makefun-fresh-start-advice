#!/usr/bin/env python3
"""One Line, Anyone: Advice for a Fresh Start.

Writes a single line of advice for someone starting over to
``<MAKEFUN_OUTPUT_DIR>/entry.txt``. Python 3.13, standard library only.
The output is exactly one sentence, no trailing newline, so the file
holds only the advice itself.
"""

import os
import sys

LINE = (
    "Keep one small promise to yourself today \u2014 "
    "a fresh start is built from kept promises, not grand plans."
)


def main() -> int:
    if not (1 <= len(LINE) <= 120):
        print(f"entry is {len(LINE)} characters, must be 1-120", file=sys.stderr)
        return 1
    if not LINE.strip():
        print("entry is blank", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"{LINE} ({len(LINE)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
