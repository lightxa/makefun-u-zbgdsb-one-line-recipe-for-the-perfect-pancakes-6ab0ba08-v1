"""Write a one-line pancake recipe.

The batter keeps a thick 5:6 flour-to-buttermilk ratio, pairs baking
powder with baking soda against the buttermilk's acidity, rests before
cooking, and folds whipped egg whites in last so their trapped air
survives to lift the pancakes. Medium-low heat gives the centres time
to set, and popping surface bubbles signal the single flip.
"""

import os

ENTRY = (
    "Stir 250g flour, 300ml buttermilk (5:6), 2 yolks, 2tbsp sugar, "
    "1/2tsp salt, 2tsp baking powder, 1/2tsp baking soda; rest 10 min, "
    "fold whipped whites last, cook medium-low till bubbles pop, flip once."
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
