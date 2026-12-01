#!/usr/bin/env python3
"""Placard from 3026 -- make.fun program/v1 entry.

Writes one single-sentence museum wall card to /output/entry.txt.

Deterministic by construction: the text is a constant. No clock, no
randomness, no network, no environment reads and no filesystem reads
influence the output, so two runs are byte-identical.
"""

import os

PLACARD = (
    "This microwave oven, recovered from a 2026 kitchen, heated food by "
    "agitating the water inside it with invisible waves, and its owners, "
    "having waited two full minutes, routinely opened the door at one "
    "second remaining rather than endure its beep."
)


def main() -> None:
    for candidate in ("/output/entry.txt", "output/entry.txt"):
        try:
            parent = os.path.dirname(candidate)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(candidate, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(PLACARD + "\n")
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt")


if __name__ == "__main__":
    main()
