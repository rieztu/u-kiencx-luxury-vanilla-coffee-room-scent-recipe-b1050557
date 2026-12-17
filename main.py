#!/usr/bin/env python3
"""Write the entry for the Luxury Vanilla Coffee Room Scent Recipe bounty."""

import os
from pathlib import Path

ENTRY = """Velvet Espresso Simmer — a luxury vanilla-coffee room scent

You need: 750 ml water, 30 g whole coffee beans, 1 vanilla pod (about
3 g), 12 g dark brown sugar, 4 g cocoa powder, 1 cinnamon stick (about
5 g), 2 strips of orange peel (about 6 g, no white pith), and 0.5 g
fine salt. Everything comes from an ordinary kitchen cupboard.

1. Crack the beans once with the base of a mug — broken, not ground.
   Warm them in a dry small saucepan over low heat for 60 seconds,
   shaking twice, until they smell like the first breath over espresso.
2. Add the water, sugar, cocoa, cinnamon, orange peel, and salt.
   Split the vanilla pod lengthways, scrape the seeds into the pan,
   and drop the empty pod in too.
3. Heat to a bare simmer, about 85-90 C: lazy wisps of steam and a
   bubble now and then, never a rolling boil, which turns coffee
   bitter and cooks off the vanilla.
4. Simmer uncovered on the lowest heat for 25 minutes, topping up
   with 100 ml hot water if it drops by a third. Then switch off and
   let the pan sit, still steaming, for 10 more minutes.

The scent: deep roasted coffee softened by real vanilla, a whisper of
cocoa and warm cinnamon, and orange peel lifting the top like light
through a cafe window — rich, calm, and expensive-smelling, never
sweet enough to cloy. One pan perfumes a living room for an evening;
for a small bedroom, halve every quantity and use 400 ml water.

Room scent only: do not drink it or put it on skin, never leave a
simmering pan unattended, and keep it away from children and pets.
Cool, refrigerate, and re-simmer once within 2 days; then discard.
"""


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
