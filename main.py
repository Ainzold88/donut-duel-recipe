#!/usr/bin/env python3
"""Brown-butter cinnamon-sugar ring donut recipe for make.fun's Donut Duel bounty."""
# The brown butter does double duty: rich flavour in the dough and a sticky glaze for the cinnamon sugar.
import os
import sys

ENTRY = (
    "Brown-Butter Cinnamon-Sugar Ring Donuts (makes 8)\n"
    "Dough: 250g plain flour, 7g instant yeast, 40g sugar, 1/2 tsp salt, "
    "120ml warm milk (40°C), 1 egg, 30g softened butter, 1 tsp vanilla. "
    "Brown butter: 60g butter. Coating: 100g sugar, 2 tsp cinnamon, pinch of salt.\n"
    "1. Melt 60g butter over medium heat for 4 min until amber and nutty; cool 5 min.\n"
    "2. Mix flour, yeast, sugar and salt. Add milk, egg, vanilla and half the brown butter; "
    "knead 8 min until smooth.\n"
    "3. Cover and rise 60 min until doubled in size.\n"
    "4. Roll dough 1.5cm thick; cut 8 rings with an 8cm cutter and 3cm hole. Rest 20 min.\n"
    "5. Fry in oil at 175°C, 90 sec per side, until deep golden. Drain 1 min.\n"
    "6. Brush warm donuts with the remaining brown butter, then toss in the "
    "sugar-cinnamon mix. Serve warm."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    sys.stdout.write(ENTRY)


if __name__ == "__main__":
    main()
