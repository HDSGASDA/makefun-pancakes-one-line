import os

LINE = "Mix 1 cup flour, 2 tsp baking powder, 1 cup buttermilk (1:1) and 1 egg, separated, rest 10 min, fold in the stiffly beaten white, ladle 1/4 cup onto a 325°F pan, flip when bubbles pop and stay open."

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
