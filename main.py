"""Luxury Vanilla Coffee Room Scent Recipe.

A deterministic program that writes one short English recipe to
entry.txt. The balance is deliberate: cracked whole beans give a
deep coffee base without the bitterness of grounds, the vanilla
pod is split so its seeds perfume rather than sweeten, and small
amounts of orange peel, cardamom, cinnamon, cocoa nibs and dark
brown sugar add lift, warmth and a caramel edge without any one
note taking over. It is a room scent only: no skin application,
no drinking, and no flammable solvents.
"""

import os
from pathlib import Path

RECIPE = (
    "Velvet Vanilla-Coffee Room Scent\n"
    "You need: 750 ml water; 18 g whole medium-roast coffee beans, "
    "lightly cracked; 1 vanilla pod (3 g), split; 6 g dried orange "
    "peel; 4 green cardamom pods, crushed; 1 cinnamon stick (5 g); "
    "5 g cocoa nibs; 10 g dark brown sugar.\n"
    "Method: 1) Scrape out the vanilla seeds and set them aside; "
    "put the empty pod and everything else in a small pan. "
    "2) Hold at a bare simmer, 85-90 C, never boiling, lid ajar, "
    "for 25 minutes. 3) Stir in the seeds for the last 5 minutes, "
    "then set the pan on a trivet in the room. Top up with 150 ml "
    "hot water hourly; use up to 3 hours, then discard.\n"
    "Scent: vanilla silk over roasted coffee, lifted by orange "
    "and cardamom, ending in cocoa-caramel - a quiet hotel "
    "lounge after espresso. Room scent only: never drink it "
    "or put it on skin."
)


def main() -> None:
    # The gate wants UTF-8 text of 1 to 800 characters, not only
    # whitespace. Fail loudly here rather than ship an invalid text.
    assert 1 <= len(RECIPE) <= 800, len(RECIPE)
    assert RECIPE.strip() == RECIPE

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(RECIPE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
