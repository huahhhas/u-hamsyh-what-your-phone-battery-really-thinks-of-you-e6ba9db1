#!/usr/bin/env python3
"""What Your Phone Battery Really Thinks of You — one deadpan line."""
import os

ENTRY = (
    "3%: You carried a charger everywhere, ignored every low-battery "
    "warning, then, at 2 a.m., spent my last breath Googling 'why am I so tired?'"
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
