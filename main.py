#!/usr/bin/env python3
"""One-sentence excuse from the keys that locked themselves inside.

The joke is built against the obvious crowd lines (hide-and-seek,
tired of jangling, thought you had a spare): instead of a generic
apology, the keys confess they stayed on purpose, because watching
their owner pat every pocket twice is a show worth an encore.
Concrete details (latch, hallway hook, pocket pat) carry the
specificity, and the last word carries the punchline.
"""

import os

# The keys speak in first person, slightly guilty and entirely
# self-serving: they heard the door lock, they could see the
# pocket-patting ritual through it, and they chose the encore.
EXCUSE = (
    "We heard the latch click, watched you pat every pocket "
    "twice from the hallway hook, and stayed for the encore."
)


def check_gate(text: str) -> None:
    """Fail loudly rather than ship a line the sealed gate rejects.

    The gate wants UTF-8 text of 1 to 200 characters, and the brief
    wants exactly one sentence, so a second full stop anywhere in
    the line is treated as a bug, not a stylistic choice.
    """
    if not 1 <= len(text) <= 200:
        raise ValueError(f"excuse is {len(text)} chars, gate allows 1-200")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("excuse must be exactly one sentence")


def main() -> None:
    check_gate(EXCUSE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
