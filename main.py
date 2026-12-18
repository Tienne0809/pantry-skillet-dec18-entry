#!/usr/bin/env python3
"""Midnight pantry rescue: tomato-bean egg skillet, one pan, 10 minutes.

Built from tins and eggs: exact grams, timed steps, taste cues,
and swaps for whatever the cupboard actually holds at midnight.
"""

import os

CARD = """MIDNIGHT TOMATO-BEAN EGG SKILLET - 10 min, serves 1, one pan
Ingredients: 1 tbsp oil, 1 small onion, sliced (optional), 2 garlic cloves or 1/2 tsp garlic powder, 1/2 tsp smoked paprika, pinch chilli flakes, 200g tinned tomatoes, 120g tinned white beans, drained, 1/2 tsp sugar, 1/4 tsp salt, 2 eggs, pepper, toast or rice to serve.
1. Oil, small lidded pan, medium heat. Onion 3 min; garlic, paprika, chilli 30 sec, until it smells like dinner, not midnight.
2. Tomatoes, beans, sugar, salt; simmer 4 min, crushing a few beans so the sauce turns thick and glossy. Taste: rich, a little sweet, properly salted.
3. Two wells, crack in the eggs, lid on, low 3 min for set whites, runny yolks (5 for firm).
4. Pepper on top. Eat from the pan with toast for scooping, or over rice.
Swaps: tuna for beans (step 2); frozen peas/spinach last 2 min; no eggs = extra beans + lemon or vinegar."""


def main() -> None:
    assert 600 <= len(CARD) <= 950, len(CARD)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(CARD + "\n")
    except OSError:
        pass
    try:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(CARD + "\n")
    except OSError:
        pass
    print(CARD)


if __name__ == "__main__":
    main()
