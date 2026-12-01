#!/usr/bin/env python3
"""Pitch the 1 kg High-Protein Pizza.

Writes the one-line pitch to /output/entry.txt, where the make.fun
gate scorer reads it (UTF-8 text, 1-600 characters).
"""

import os
from pathlib import Path

# Protein math behind the 120 g claim (rounded down, so it stays honest):
#   200 g flour ~20 g, 250 g Greek yoghurt ~25 g,
#   150 g mozzarella ~33 g, 150 g grilled chicken ~46 g  -> ~124 g total.
# Weight math: 200 + 250 + 120 (passata) + 150 + 150 + peppers/oil ~130 g
#   -> about 1 kg of pizza.
PITCH = (
    "One kilo of pizza, 120 g of protein \u2014 and it still tastes like pizza night. "
    "The base is 200 g flour kneaded with 250 g Greek yoghurt: no yeast, "
    "no waiting, just roll it out. "
    "Load it with 120 g tomato passata, 150 g mozzarella, 150 g grilled "
    "chicken and peppers, then bake 12 minutes in a hot home oven. "
    "Crisp outside, chewy inside, cheese bubbling, chicken still juicy "
    "\u2014 a whole kilo from supermarket ingredients that eats like a cheat "
    "meal and counts like a gym meal."
)


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = PITCH.strip()
    assert 1 <= len(text) <= 600, f"pitch is {len(text)} chars, must be 1-600"
    (out_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(f"wrote entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
