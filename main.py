#!/usr/bin/env python3
"""Donut Duel entry: writes one donut recipe to /output/entry.txt."""

import os

RECIPE = """Brown-Butter Vanilla-Bean Glazed Donuts (12 rings)
Dough: 500g bread flour; 240ml milk; 60g sugar; 7g instant yeast; 8g salt; 2 eggs (100g); 60g soft butter; 1 tsp vanilla; 1.5L frying oil.
Glaze: 250g icing sugar; 60g butter; 45ml milk; seeds of 1 vanilla bean; pinch salt.
1. Warm milk to 38°C; whisk in yeast, 1 tbsp sugar; rest 5 min till foamy.
2. Mix flour, rest of sugar, salt, milk mix, eggs, vanilla; knead 3 min. Add butter gradually; knead 6–8 min till smooth, elastic.
3. Cover; rise 60–75 min till doubled.
4. Roll 1.2cm thick on floured board; cut 8cm rounds, 3cm holes. Proof covered on parchment 30–40 min till puffy (dent springs back slowly).
5. Heat oil to 175°C, hold 170–180°C. Fry 2–3 at once, 60–75 sec/side, till deep golden; drain on rack 2 min.
6. Brown glaze butter 3–4 min on medium heat till amber, nutty; cool 2 min. Whisk in remaining glaze ingredients till pourable.
7. Dip warm donuts top-down in glaze; let excess drip, rest 10 min to set. Eat same day.
"""


def main() -> None:
    text = RECIPE.strip() + "\n"
    target_dir = "/output"
    try:
        os.makedirs(target_dir, exist_ok=True)
        with open(os.path.join(target_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        # Local fallback when /output is not writable (e.g. dev machine).
        fallback = os.path.join(os.getcwd(), "output")
        os.makedirs(fallback, exist_ok=True)
        with open(os.path.join(fallback, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(text)


if __name__ == "__main__":
    main()
