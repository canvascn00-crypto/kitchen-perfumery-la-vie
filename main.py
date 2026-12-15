#!/usr/bin/env python3
"""Write the entry text for the make.fun competition: Kitchen Perfumery: An Inspired-by La Vie Est Belle."""

import os
from pathlib import Path

TEXT = "La Vie Est Belle-inspired kitchen perfume (100g total; public notes only). Single-note fragrance oils/absolutes — top: blackcurrant 2g, pear 2g; heart: iris 3g, jasmine 2g, orange blossom 2g; base: praline 4g, vanilla 3g, patchouli 1g, tonka bean 1g; carrier: perfumer's alcohol 80g.\n1) Tare a clean dark-glass bottle on a kitchen scale. Weigh in base, heart, then top notes, swirling after each group.\n2) Add the alcohol, cap tightly, label with date; shake 30 seconds; light haze is normal.\n3) Macerate 14 days in a cool, dark cupboard, shaking gently every 2-3 days as the praline-vanilla base rounds out.\n4) Rest 2 days unshaken; test a spray on a paper strip before wearing.\nSafety: patch-test one drop on your inner elbow, wait 24 hours, and do not use it if irritation occurs."

def validate(text: str) -> None:
    """Enforce the gate: 1-800 characters, all public notes in grams, and the
    patch-test safety note as the final line with nothing after it."""
    if not 1 <= len(text) <= 800:
        raise ValueError(f"entry must be 1-800 characters, got {len(text)}")
    for note in ("blackcurrant 2g", "pear 2g", "iris 3g", "jasmine 2g",
                 "orange blossom 2g", "praline 4g", "vanilla 3g",
                 "patchouli 1g", "tonka bean 1g", "perfumer's alcohol 80g",
                 "100g total"):
        if note not in text:
            raise ValueError(f"missing ingredient amount: {note}")
    if not text.rstrip().endswith("do not use it if irritation occurs."):
        raise ValueError("entry must end with the patch-test safety note")


def main() -> None:
    validate(TEXT)
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(TEXT + "\n", encoding="utf-8")
    os.chmod(output, 0o644)
    print(TEXT)


if __name__ == "__main__":
    main()
