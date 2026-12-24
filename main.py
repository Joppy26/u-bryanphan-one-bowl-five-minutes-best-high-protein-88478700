"""Write the one-line high-protein snack bowl entry to entry.txt.

The entry is a no-cook tuna bowl: canned tuna and Greek yogurt give
roughly 38g of protein, while lemon, mustard, pickle, onion, hot sauce,
and crushed crackers layer acid, heat, and crunch over the creamy base.
Every ingredient is an everyday pantry or fridge staple, and assembly
takes well under five minutes with no cooking or waiting.
"""

import os
from pathlib import Path

ENTRY = (
    "Drain 1 can tuna, mix 1/3 cup Greek yogurt, lemon, 1 tsp mustard, "
    "diced pickle + onion, hot sauce, crackers on top: creamy, tangy, "
    "crunchy, fiery, ~38g protein, no cooking."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
