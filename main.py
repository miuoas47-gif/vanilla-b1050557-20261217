#!/usr/bin/env python3
"""Write a luxury vanilla-coffee room scent recipe to entry.txt."""
import os
from pathlib import Path

RECIPE = """Luxury Vanilla Coffee Room Scent

Ingredients: 750 ml water, 2 tbsp whole coffee beans, 1 tbsp ground coffee, 1 vanilla pod, split (or 2 tsp vanilla extract), 1 cinnamon stick, 2 strips orange peel, 1 tsp brown sugar.

Method: Add everything to a small saucepan. Bring to a gentle boil, then reduce to the lowest simmer. Top up with hot water every 20-30 minutes; the scent lasts 2-3 hours. Cool, strain, and re-simmer once the next day to refresh it.

Scent: warm roasted coffee first, then creamy vanilla, soft spice, and a bright citrus lift - like a quiet cafe in winter.

Safety: simmer pot only; never leave unattended, keep away from children and pets; not for skin and do not drink.
"""


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
