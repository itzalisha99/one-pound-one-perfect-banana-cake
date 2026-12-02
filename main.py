"""One Pound, One Perfect Banana Cake — make.fun entry.

Writes the complete classic banana-cake recipe (1 lb each of flour,
butter, sugar, eggs and very ripe bananas, amounts in pounds and
grams, mixing/baking steps with times and temperatures, two variation
ideas, three fail-proof tips) to /output/entry.txt. Deterministic:
same bytes on every run.
"""

import os

RECIPE = """ONE POUND, ONE PERFECT BANANA CAKE
Golden crumb, caramel edges, banana in every bite.

INGREDIENTS — 1 lb (454g) each: plain flour, soft butter, caster sugar, eggs (about 9, shelled), very ripe bananas (about 4, black-spotted). Plus 1 tsp baking powder, 1 tsp bicarb, pinch of salt, 1 tsp vanilla.

METHOD — Heat oven to 170C (325F, gas 3). Grease and line a 23cm tin. Mash bananas to a pulp. Cream butter and sugar 3 min until pale. Beat in eggs one at a time, then vanilla, bananas. Fold in flour, baking powder, soda and salt until just combined. Bake 55-65 min until deep gold, skewer clean. Cool 15 min in tin, then on a rack.

VARIATIONS — 1) Chocolate swirl: fold in 100g dark chips. 2) Brown-butter pecan: brown the butter, fold in 75g toasted pecans.

TIPS — 1) Bananas must be black-spotted — under-ripe fruit bakes dry and bland. 2) Stop at the last flour streak; over-mixing toughens the crumb. 3) Top browning early? Tent with foil; done when it springs back and pulls from the tin."""


def main() -> None:
    text = RECIPE.strip() + "\n"
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} chars, must be 1-1000"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
