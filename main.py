#!/usr/bin/env python3
"""Golden Hour: a kitchen-table perfume inspired by J'adore's public notes."""

import os
import sys

RECIPE = """Golden Hour, inspired by J'adore (10 ml bottle)
Base: musk 6 drops, vanilla 5, cedar 4, blackberry 3.
Heart: jasmine 8 drops, rose 5, tuberose 4, freesia 4, lily-of-the-valley 3, orchid 3, plum 3, violet 2.
Top: pear 6 drops, bergamot 5, mandarin 4, melon 3, peach 3, magnolia 3.
Use fragrance oils or essential oils. Put the base drops in the bottle first and swirl, then add the heart drops and swirl again, then the top drops. Top up with 8 ml perfumer's alcohol (or vodka), cap, and shake gently for 30 seconds.
Rest it in a dark cupboard 14 days, shaking once a day; it smells softest after day 10. Patch-test one drop inside your elbow and wait 24 hours; skip it if skin itches or reddens."""


def deliver(path):
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    with open(path, "w", encoding="utf-8") as out:
        out.write(RECIPE + "\n")


def run():
    deliver(sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt")
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
