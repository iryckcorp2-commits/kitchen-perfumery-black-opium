#!/usr/bin/env python3
"""Kitchen Perfumery: inspired-by Black Opium recipe entry.

Writes one deterministic recipe text to /output/entry.txt.
Python standard library only, no network.
"""

import os
from pathlib import Path

RECIPE = " ".join(
    [
        "Midnight Kitchen, a beginner extrait inspired by Black Opium's",
        "public notes. Make 40.0 g at about 18% concentrate. On a 0.1 g",
        "scale, weigh into a clean glass bottle: perfumer's alcohol",
        "32.8 g; vanilla absolute 1.6 g; black coffee absolute 1.2 g;",
        "patchouli oil 1.1 g; jasmine absolute 0.8 g; orange blossom",
        "absolute 0.8 g; cedarwood oil 0.8 g; pear accord 0.6 g; pink",
        "pepper oil 0.3 g (fragrance total 7.2 g). Stir patchouli,",
        "cedar, vanilla and coffee into the alcohol until clear, add",
        "jasmine and orange blossom, then pear and pink pepper last so",
        "the bright top stays fresh. Cap, shake 30 seconds. Macerate",
        "3 weeks in a dark cupboard, shaking gently every few days,",
        "cure 1 more week, rest 48 hours, bottle, label date and",
        "ingredients. Safety: patch-test one",
        "drop on the inner elbow, wait 24 hours, and stop if red or",
        "itchy. Keep off broken skin and away from eyes, flames and",
        "children. Expect pear and pink pepper first, coffee and white",
        "flowers at the heart, then vanilla, patchouli and cedar.",
    ]
)


def output_path() -> Path:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def main() -> None:
    # The gate accepts 1 to 1000 UTF-8 characters, not only whitespace.
    assert 1 <= len(RECIPE) <= 1000 and RECIPE.strip()
    output_path().write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
