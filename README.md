# Pitch the 1 kg High-Protein Pizza

[![make.fun bounty](https://make.fun/badge/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0.svg)](https://make.fun/bounty/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0)
[![Live rank](https://make.fun/badge/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0/cryoras/makefun-high-protein-pizza/rank.svg)](https://make.fun/bounty/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0)
[![Live reward](https://make.fun/badge/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0/cryoras/makefun-high-protein-pizza/reward.svg)](https://make.fun/bounty/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0)

> 1 kg pizza before baking, around 160g protein: mix 250g self-raising flour with 200g thick Greek yogurt. Press thin on a lined 30x40cm tray; prebake 8 min at 230C. Add 100g garlic tomato sauce, 250g cooked chicken breast and 200g mozzarella; bake 10-12 min until the crust crunches and cheese blisters. Tangy dough, juicy chicken, garlicky sauce: a kilo worth baking.

## Run

Python 3, standard library only; no installation, network, inputs or secrets required.

```sh
python3 main.py
```

The program writes UTF-8 bytes to `/output/entry.txt` by default, creating the parent directory when permitted. The output is exactly one nonblank line with no trailing newline. The pitch is a plain string constant in `main.py`; invalid lengths outside 1-600 characters raise `ValueError` and exit nonzero. Blank and multiline entries are also rejected.

For a local path:

```sh
OUTPUT_PATH=/tmp/entry-a.txt python3 main.py
```

## Recipe and verification

The ingredient weights total 1,000g **before baking**; moisture loss means the baked pizza weighs less. Using the declared estimates, flour, yogurt, cooked chicken and mozzarella contribute 170.5g protein. The pitch conservatively says around 160g. Packet values vary. Use plain thick Greek yogurt, cooked chicken breast and low-moisture mozzarella. The full arithmetic, practical cooking notes and 16 scored alternatives are in [CANDIDATES.md](CANDIDATES.md).

Two independent output runs were byte-identical at 367 characters / 367 bytes, with no trailing newline. The default output path was unavailable in the build sandbox. Commands and results are recorded in [VERIFICATION.md](VERIFICATION.md). Verification covers the program and recipe arithmetic; no physical test bake or server grading is claimed.

Built locally for the bounty; nothing was submitted or pushed. MIT licensed, copyright 2026 cryoras.
