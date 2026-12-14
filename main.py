"""Coco Mademoiselle, Bottled at Home: a short DIY perfume recipe.

Writes the recipe to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Pure Python standard library, no network, no local imports.
"""

import os
import sys

RECIPE = (
    "Coco Mademoiselle, Bottled at Home\n"
    "You need: a clean 30 ml spray bottle, perfumer's alcohol or plain vodka, "
    "and essential oils.\n"
    "Mix: 30 ml alcohol, 10 drops sweet orange, 6 drops bergamot, "
    "5 drops May rose, 4 drops jasmine, 3 drops lychee, 4 drops patchouli, "
    "3 drops vetiver, 3 drops vanilla, 2 drops white musk.\n"
    "Shake hard for 30 seconds. Rest 24 hours in a dark cupboard, shake again, "
    "then spray on pulse points.\n"
    "Citrus sparkle first, a rose-jasmine heart, and a warm vanilla-musk "
    "dry-down that lasts all evening."
)


def main():
    # Gate: entry must be UTF-8 text of 1-800 characters, not only whitespace.
    if not (1 <= len(RECIPE) <= 800) or not RECIPE.strip():
        print(
            f"error: recipe is {len(RECIPE)} characters, "
            "must be 1-800 and not only whitespace",
            file=sys.stderr,
        )
        sys.exit(1)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"wrote {path} ({len(RECIPE)} characters)")


if __name__ == "__main__":
    main()
