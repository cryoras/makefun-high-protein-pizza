"""Write the deterministic high-protein pizza pitch using only Python's stdlib."""

import os
from pathlib import Path


ENTRY = "1 kg pizza before baking, around 160g protein: mix 250g self-raising flour with 200g thick Greek yogurt. Press thin on a lined 30x40cm tray; prebake 8 min at 230C. Add 100g garlic tomato sauce, 250g cooked chicken breast and 200g mozzarella; bake 10-12 min until the crust crunches and cheese blisters. Tangy dough, juicy chicken, garlicky sauce: a kilo worth baking."


def main() -> None:
    if not 1 <= len(ENTRY) <= 600:
        raise ValueError("Entry must contain 1-600 characters")
    if not ENTRY.strip() or "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("Entry must be one nonblank line without line endings")
    output = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
