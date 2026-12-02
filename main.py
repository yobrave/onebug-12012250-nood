from pathlib import Path

RECIPE = """
3 a.m. counter noodles, one pack upgraded: sauce first — 2 tsp soy, 1 tsp black vinegar, 1/2 tsp sugar, 1 tsp chili oil, all the scallion whites into the bowl, so hot broth wakes it later. Boil noodles 3:00 flat in 400 ml. Egg: slide into the pot for the last 90 seconds, no stirring — you want a cloud, not rubble. Frozen peas: last minute; they cook before you finish doubting them. 3 tbsp noodle water into the sauce, noodles in, egg on top. Eating protocol, not optional: standing, fork only, phone face down — 3 a.m. noodles are intercepted, not plated. The last third always goes cold while you scroll; tradition, accept it. Variant: crumble some dry block on top for crunch, like the night itself.
"""

line = " ".join(RECIPE.split())
assert line and not line.isspace(), "recipe collapsed to blank"
Path("/output").mkdir(parents=True, exist_ok=True)
Path("/output/entry.txt").write_text(line, encoding="utf-8")
print(f"chars={len(line)}")
