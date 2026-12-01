#!/usr/bin/env python3
"""Write one upgraded instant-noodle recipe to /output/entry.txt.

The whole program is one fixed string written to one file, so repeated
runs agree byte for byte. The recipe is 748 characters, inside the
contest's 1-1000 gate. It upgrades one single pack of chicken ramen
with exact amounts for the broth boost, protein, vegetables, egg and
toppings, steps with times, two variations and three tips, and it ends
on the one rule every noodle cook learns the hard way.
"""

import os

# One upgraded recipe built on a single pack of instant noodles.
ENTRY = (
    "One pack chicken ramen, upgraded. Boil 400ml water, add the "
    "noodles and half the seasoning; simmer 2 minutes. Stir in 1 tsp "
    "miso, 1 crushed garlic clove, 1 tsp soy sauce, 1/2 tsp sesame "
    "oil and a good squeeze of lemon. Add 60g sliced mushrooms and 40g "
    "frozen peas; cook 1 minute. Crack in 1 egg, lid on, heat off, 2 "
    "minutes. Top with 30g shredded roast chicken, 2 sliced spring "
    "onions, 1 tsp chilli crisp and sesame seeds. The lemon cuts the "
    "richness, the miso deepens the broth, and the runny yolk turns "
    "it silky. Variations: swap the miso for 1 tbsp peanut butter; "
    "swap the chicken for 80g pan-fried tofu. Tips: use half the "
    "seasoning so the miso leads; keep the egg off the boil so the "
    "yolk stays runny; eat at once, the noodles wait for no one."
)

# Character gate published in the competition rules.
LOWEST, HIGHEST = 1, 1000


def main() -> None:
    size = len(ENTRY)
    if not LOWEST <= size <= HIGHEST:
        raise ValueError(f"entry is {size} characters, outside 1-1000")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    with open("/output/entry.txt", encoding="utf-8") as handle:
        if handle.read() != ENTRY:
            raise ValueError("round-trip check failed for entry.txt")


if __name__ == "__main__":
    main()
