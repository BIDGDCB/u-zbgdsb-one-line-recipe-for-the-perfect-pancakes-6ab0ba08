import os
from pathlib import Path

ENTRY = 'Whisk 2c flour, 2 tsp baking powder, ½ tsp soda, salt into 1¾c buttermilk, 2 eggs, 3 tbsp butter; rest 10 min, ladle ⅓c onto 375°F griddle, flip when bubbles stay open; trick: leave lumps.'
LIMIT = 200
assert 1 <= len(ENTRY) <= LIMIT, len(ENTRY)
assert "\n" not in ENTRY

def main():
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
