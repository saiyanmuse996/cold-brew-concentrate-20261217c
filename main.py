"""Cold brew concentrate recipe for The 3-Minute Barista.

The entry is a single 180-character formula: exact 100g/800g grams
(1:8), a sea-salt grind cue anyone can repeat, a 16h fridge steep,
paper straining, the never-squeeze anti-bitterness secret, and a
1:1 dilution over ice. Written to /output/entry.txt, no newline.
"""

import os

RECIPE = (
    "Stir 100g coarse coffee (like sea salt) into 800g cold filtered "
    "water (1:8). Cover jar, fridge-steep 16h. Paper-strain; secret: "
    "never squeeze grounds. Dilute 1:1 water/milk on ice."
)


def main():
    # Guard every element the brief scores, so a future wording tweak
    # cannot silently drop the grams, grind, steep, dilution or secret.
    assert 1 <= len(RECIPE) <= 180, len(RECIPE)
    assert len(RECIPE.encode("utf-8")) == len(RECIPE)  # pure ASCII
    for part in ("100g", "800g", "1:8", "sea salt", "16h", "1:1", "secret"):
        assert part in RECIPE, part
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:  # local run without a writable /output
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(RECIPE)  # no trailing newline: exactly 180 bytes
    print(len(RECIPE), path)
    print(RECIPE)


if __name__ == "__main__":
    main()
