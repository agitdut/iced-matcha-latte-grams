#!/usr/bin/env python3
"""Write one short iced matcha latte recipe, in grams, to /output/entry.txt."""
import os

RECIPE = """Perfect Iced Matcha Latte (1 glass)
4 g ceremonial matcha, sifted
50 g water at 75°C
10 g honey or simple syrup
160 g cold whole or oat milk
90 g ice

1. Whisk matcha and water in a bowl in a fast M motion for 20-30 seconds, until smooth, lump-free and lightly frothy; whisk in the sweetener.
2. Put ice and milk in a glass, then pour the matcha slowly over the milk for clean layers. Stir before drinking.

Tip: use 75°C water, never boiling — hotter water makes matcha bitter.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
