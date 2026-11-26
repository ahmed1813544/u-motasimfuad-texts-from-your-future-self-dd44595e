#!/usr/bin/env python3
"""Texts From Your Future Self -- entry program.

Writes one funny text message from the writer's future self to
/output/entry.txt (or to the path given as the first argument).
Standard library only; deterministic: the same message every run.
"""

import os
import sys

MESSAGE = (
    "It's you, ten years from now. You never became a morning person \u2014 "
    "you just moved somewhere noon counts as morning. Honestly? Genius move."
)


def main() -> int:
    out_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(MESSAGE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
