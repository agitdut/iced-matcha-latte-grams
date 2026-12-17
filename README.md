# Perfect Iced Matcha Latte in Grams

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3](https://img.shields.io/badge/python-3-blue.svg)](https://www.python.org/)
[![Make Fun](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0)

A tiny deterministic Python program that writes one short iced matcha latte
recipe — every ingredient weighed in grams — to `/output/entry.txt`.

## Recipe at a glance

- 4 g ceremonial matcha, sifted
- 50 g water at 75°C
- 10 g honey or simple syrup
- 160 g cold whole or oat milk
- 90 g ice

Whisk the matcha with the warm water until smooth and frothy, sweeten, then
layer it slowly over cold milk and ice.

## Run

```bash
python3 main.py
cat /output/entry.txt
```

Standard library only; two runs produce byte-identical output.
