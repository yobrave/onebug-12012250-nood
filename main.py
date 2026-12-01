"""Noodle upgrade recipe stager: reads entry.txt, checks the gate, copies to output."""
import json
import os
from pathlib import Path

GATE = 1000


def source_bytes():
    return (Path(__file__).resolve().parent / "entry.txt").read_bytes()


def gate_check(text):
    problems = []
    if not text.strip():
        problems.append("blank")
    if len(text) > GATE:
        problems.append("too long: %d" % len(text))
    return problems


def deliver(text):
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_bytes(text.encode("utf-8"))
    return target


recipe = source_bytes().decode("utf-8").strip()
if "Steps:" not in recipe:
    issues = ["missing steps section"] + gate_check(recipe)
else:
    issues = gate_check(recipe)
if issues:
    raise SystemExit("gate failed: " + "; ".join(issues))
where = deliver(recipe)
print(json.dumps({"recipe_chars": len(recipe), "gate": GATE, "delivered_to": str(where),
                  "sections": recipe.count(":")}))
