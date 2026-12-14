#!/usr/bin/env python3
"""What Your Phone Battery Really Thinks of You — one deadpan line.

The battery is the only witness to the whole week, so the line lets one
specific, recognisable detail carry the verdict instead of stacking
complaints. Nineteen words, well inside the 25-word brief and the
200-character gate.
"""
import os

ENTRY = (
    "3% left. Six hours of true-crime podcasts, not one call to your "
    "sister. Mystery solved: the culprit was you."
)


def main() -> None:
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
