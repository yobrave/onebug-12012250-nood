import json
import os
from pathlib import Path

BUDGET = 1000

def weigh(text):
    words = 0
    seen = False
    for ch in text:
        if ch.isspace():
            seen = False
        elif not seen:
            words += 1
            seen = True
    return words

def pour(text):
    bay = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    bay.mkdir(parents=True, exist_ok=True)
    (bay / "entry.txt").write_text(text + "\n", encoding="utf-8")

recipe = (Path(__file__).resolve().parent / "entry.txt").read_text(encoding="utf-8").strip()
w = weigh(recipe)
if len(recipe) > BUDGET or w < 10:
    raise SystemExit("recipe out of spec: %d chars, %d words" % (len(recipe), w))
pour(recipe)
print(json.dumps({"status": "plated", "chars": len(recipe), "limit": BUDGET, "words": w, "lot": "nood-r2-1202"}))
