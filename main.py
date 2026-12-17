#!/usr/bin/env python3
"""Write one iced matcha latte recipe (grams) to /output/entry.txt."""
import os
from pathlib import Path

RECIPE = (
    "Iced Matcha Latte (350g glass)\n"
    "Whisk 4g ceremonial matcha with 40g water at 75C until frothy, no lumps. "
    "Stir in 12g honey or sugar while warm. Fill the glass with 120g ice, "
    "pour in 180g cold milk, then slowly pour the matcha over the back of a spoon "
    "so it layers green on white. Stir before drinking.\n"
    "Tip: keep water at 75C, never boiling; hotter water makes matcha bitter, "
    "and 1:10 matcha-to-water gives a smooth shot that still tastes vivid over milk."
)


def main() -> None:
    assert 1 <= len(RECIPE) <= 500
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
