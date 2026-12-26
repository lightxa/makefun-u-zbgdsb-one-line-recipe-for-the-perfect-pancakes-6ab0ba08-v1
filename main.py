"""One line recipe for the perfect pancakes.

Recipe logic:
The 5:6 flour to buttermilk ratio (250g flour to 300ml buttermilk) gives a
batter that is thick enough to hold its shape yet pourable, so the pancakes
rise tall instead of spreading thin. Baking powder provides reliable lift,
while baking soda reacts against the buttermilk acidity for extra rise and
browning, so both leaveners earn their place. A 10 minute rest lets the
flour hydrate and the leaveners start working, which softens the crumb.
Whipped whites are folded in last so their air is not knocked out by mixing
or resting, keeping the pancakes light. Medium-low heat cooks the centre
through before the outside burns. The bubble cue, waiting until bubbles pop
on the surface, signals the structure has set enough to flip once without
tearing or deflating.
"""

import os

ENTRY = "Stir 250g flour, 300ml buttermilk (5:6), 2 yolks, 2tbsp sugar, 1/2tsp salt, 2tsp baking powder, 1/2tsp baking soda; rest 10 min, fold whipped whites last, cook medium-low till bubbles pop, flip once."


def self_check(entry):
    """Guard the entry format and the cues the recipe depends on."""
    assert "\n" not in entry, "entry must be a single line"
    assert len(entry) <= 200, "entry must be at most 200 characters"
    for cue in ("(5:6)", "rest 10 min", "medium-low", "bubbles pop"):
        assert cue in entry, f"entry is missing cue: {cue}"


def main():
    self_check(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
