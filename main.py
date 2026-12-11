#!/usr/bin/env python3
"""Donut Duel entry: a complete, cookable glazed yeast donut recipe.

Writes the recipe text to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Stdlib only, deterministic, no network.
"""

import os

RECIPE = """Classic Glazed Yeast Donuts — makes 12

Dough: 500 g bread flour, 60 g sugar, 7 g instant yeast, 10 g salt, 200 ml warm whole milk (40°C), 2 eggs, 60 g soft butter, 1 tsp vanilla.
1. Mix flour, sugar, yeast and salt. Add milk, eggs and vanilla; knead 8 min until smooth. Work in the butter; knead 5 min more until elastic and tacky.
2. Cover and rise 60–90 min until doubled.
3. Roll 1.2 cm thick; cut 12 rings (8 cm cutter, 2.5 cm hole). Rest 30 min until puffy.
4. Fry in a deep pot with 5 cm of oil at 180°C, 3 at a time, 60–75 sec per side, until deep golden. Drain on a rack.
Glaze: 150 g icing sugar, 45 ml milk, ½ tsp vanilla; whisk smooth. If too thick, add milk 1 tsp at a time. Dip the warm donuts; set 10 min.
Airy crumb, crisp edge, classic vanilla shine."""


def main() -> None:
    # Gate: entry must be 1-1000 chars of non-whitespace UTF-8 text.
    assert 1 <= len(RECIPE.strip()) <= 1000, len(RECIPE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(RECIPE)
    except OSError:
        # Read-only /output mount: fall back to a local output dir.
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(RECIPE)


if __name__ == "__main__":
    main()
