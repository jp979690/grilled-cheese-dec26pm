#!/usr/bin/env python3
"""One-Line Recipe for the Perfect Grilled Cheese Sandwich

Sourdough, cheddar and mozzarella, low and slow under a lid, rested a minute.
"""
import os

TEXT = 'Butter both outer faces of thick sourdough, layer sharp cheddar with a little mozzarella, griddle low 3 minutes a side under a lid, then rest 1 minute so the pull sets instead of spilling.'
assert len(TEXT) + 1 <= 200


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as h:
        h.write(TEXT + "\n")


if __name__ == "__main__":
    main()

# Revision 2026-12-26 afternoon: re-ran locally, output verified.
