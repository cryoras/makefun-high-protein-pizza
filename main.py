"""Write one line of 1-600 characters encoded as UTF-8, with no trailing newline.

The destination is /output/entry.txt, overridden by the OUTPUT_PATH environment
variable ($OUTPUT_PATH).
"""

import os
from pathlib import Path


ENTRY = "1 kg pizza before baking, around 160g protein: mix 250g self-raising flour with 200g thick Greek yogurt. Press thin on a lined 30x40cm tray; prebake 8 min at 230C. Add 100g garlic tomato sauce, 250g cooked chicken breast and 200g mozzarella; bake 10-12 min until the crust crunches and cheese blisters. Tangy dough, juicy chicken, garlicky sauce: a kilo worth baking."


def validate_entry(entry: str) -> None:
    """Raise ValueError unless the entry meets the length and line contract."""
    if not 1 <= len(entry) <= 600:
        raise ValueError("Entry must contain 1-600 characters")
    if not entry.strip() or "\n" in entry or "\r" in entry:
        raise ValueError("Entry must be one nonblank line without line endings")


def main() -> None:
    validate_entry(ENTRY)
    output = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
