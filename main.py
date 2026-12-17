#!/usr/bin/env python3
"""Write a short vanilla-coffee room scent recipe to entry.txt."""

import os
from pathlib import Path

RECIPE = """Vanilla-Coffee Room Scent
A quiet cafe at dusk: warm vanilla in toasted coffee, a whisper of
cinnamon and orange. Cozy, sweet, never cloying.

You need: 1 tsp vanilla extract, 2 tbsp ground coffee, 1/2 tsp cinnamon,
1 strip orange peel, 1 cup (240 ml) water, small saucepan.

1. Add water, coffee, cinnamon and peel to the pan; stir.
2. Simmer on lowest heat 10 minutes, lid ajar; do not boil.
3. Off the heat, stir in vanilla; rest 5 minutes.
4. Place the warm pan, or a heatproof bowl of it, in the room. Top up
   with hot water as it cools, up to 2 hours; reheat once next day.
5. Compost or discard the grounds.

Safety: never leave it simmering unattended; keep from children, pets
and fabrics; ventilate if too strong.
"""


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
