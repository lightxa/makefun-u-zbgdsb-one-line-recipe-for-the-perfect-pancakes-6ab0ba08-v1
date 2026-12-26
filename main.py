"""One-line recipe for the perfect pancakes.

Recipe logic, packed into a single sentence of at most 200 characters:

* A thick 5:6 flour to buttermilk ratio (250g flour to 300ml buttermilk)
  keeps the batter viscous enough to rise tall instead of spreading thin.
* Baking powder plus baking soda work together: the soda reacts with the
  acidity of the buttermilk for immediate lift and browning, while the
  baking powder gives a second, heat triggered rise in the pan.
* A 10 minute rest lets the flour hydrate and the leaveners start working,
  so the crumb sets tender rather than tough.
* Whipped whites folded in last add mechanical lift without extra liquid,
  and folding gently keeps that air in the batter.
* Medium-low heat cooks the centre through before the outside scorches.
* The bubble cue, waiting until bubbles pop on the surface, signals the
  first side is set, and flipping only once preserves the rise.
"""

import os

ENTRY = (
    "Stir 250g flour, 300ml buttermilk (5:6), 2 yolks, 2tbsp sugar, "
    "1/2tsp salt, 2tsp baking powder, 1/2tsp baking soda; rest 10 min, "
    "fold whipped whites last, cook medium-low till bubbles pop, flip once."
)


def self_check():
    """Assert the entry stays one line within the character limit."""
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY.strip() == ENTRY, "entry must not have outer whitespace"
    assert len(ENTRY) <= 200, "entry must be at most 200 characters"
    assert ENTRY.endswith("."), "entry must be one complete sentence"


def main():
    self_check()
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
