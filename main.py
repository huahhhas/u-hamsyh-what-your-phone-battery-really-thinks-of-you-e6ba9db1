"""What Your Phone Battery Really Thinks of You Wins.

Writes one line (25 words or fewer) in the voice of a phone battery
down to its last 3% to /output/entry.txt.
"""

import os

ENTRY = (
    "3% left: you filmed a sunset for people who weren't there, "
    "ignored Mum twice, and called it being present. I die; your "
    "story lives."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 200 characters; task: 25 words or fewer.
    assert ENTRY.strip() and len(ENTRY) <= 200, len(ENTRY)
    assert len(ENTRY.split()) <= 25, len(ENTRY.split())
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
