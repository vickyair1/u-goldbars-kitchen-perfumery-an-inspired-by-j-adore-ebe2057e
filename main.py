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


MAX_CHARS = 900
EXPECTED_NOTES = (
    "musk", "vanilla", "cedar", "blackberry",
    "jasmine", "rose", "tuberose", "freesia",
    "lily-of-the-valley", "orchid", "plum", "violet",
    "pear", "bergamot", "mandarin", "melon", "peach", "magnolia",
)


def validate_recipe(text=RECIPE):
    """Gate check: length cap and every named note present."""
    assert text.strip(), "recipe must not be empty"
    assert len(text) <= MAX_CHARS, f"recipe {len(text)} chars exceeds {MAX_CHARS}"
    lowered = text.lower()
    missing = [note for note in EXPECTED_NOTES if note not in lowered]
    assert not missing, f"recipe missing notes: {', '.join(missing)}"
    return text


DEFAULT_OUTPUT = "/output/entry.txt"


def deliver(path):
    text = validate_recipe()
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    with open(path, "w", encoding="utf-8") as out:
        written = out.write(text + "\n")
    assert written == len(text) + 1, "short write delivering recipe"


def run():
    deliver(sys.argv[1] if len(sys.argv) > 1 else DEFAULT_OUTPUT)
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
