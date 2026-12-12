"""Print the README's two tables (markdown) from compare.csv and blocks.csv.

  python tables.py values   # published vs generated: first and last cell of the first panel of each sheet
  python tables.py seeds    # blocks by seed
"""
import csv
import re
import sys
from collections import OrderedDict


def fig(panel):
    m = re.match(r"(?:Figure|Fig)(s?)(\d+)([A-Z]?)", panel)
    return ("Supp. Fig. " if m.group(1) else "Fig. ") + m.group(2) + m.group(3)


def written(g, style):
    if style == "15 digits":
        return f"{g:.15g}"
    return f"{round(g, 10 - len(str(int(abs(g))))):.10g}"


rows = list(csv.DictReader(open("compare.csv", encoding="utf-8")))
blocks = list(csv.DictReader(open("blocks.csv", encoding="utf-8")))

if sys.argv[1:] == ["values"]:
    panels = OrderedDict()
    for r in sorted(rows, key=lambda r: (r["sheet"], r["panel"], r["measure"], r["block"])):
        panels.setdefault((r["sheet"], r["panel"], r["measure"]), []).append(r)
    order = sorted(panels, key=lambda k: (k[0].startswith("Figs"), int(re.search(r"\d+", k[0]).group()), k[1], k[2]))
    print("| Panel (sheet) | First cell | Published | Generated | Last cell | Published | Generated |")
    print("|---|---|---|---|---|---|---|")
    seen = set()
    for k in order:
        if k[0] in seen:
            continue
        seen.add(k[0])
        rs = sorted(panels[k], key=lambda r: int(r["draw"]))
        a, z = rs[0], rs[-1]
        print(f"| {fig(k[1])} {k[2]} ({k[0]}) | {a['cell']} {a['group']} | {a['published']} | "
              f"{written(float(a['generated']), a['written_as'])} | {z['cell']} {z['group']} | {z['published']} | "
              f"{written(float(z['generated']), z['written_as'])} |")
elif sys.argv[1:] == ["seeds"]:
    print("| Seed | Generator | Blocks | Cells | Draws used (0-based) | Where |")
    print("|---|---|---|---|---|---|")
    tb = tc = 0
    for seed in sorted({b["seed"] for b in blocks}, key=int):
        bs = sorted((b for b in blocks if b["seed"] == seed), key=lambda b: int(b["first_draw"]))
        runs = []
        for b in bs:
            f, n = int(b["first_draw"]), int(b["n"])
            if runs and runs[-1][1] == f:
                runs[-1][1] = f + n
            else:
                runs.append([f, f + n])
        where = OrderedDict()
        for b in bs:
            where.setdefault(f"{fig(b['panel'])} {b['measure']}", None)
        cells = sum(int(b["n"]) for b in bs)
        tb += len(bs)
        tc += cells
        print(f"| {seed} | R `runif` (Mersenne-Twister) | {len(bs)} | {cells} | "
              f"{', '.join(f'{a}-{z - 1}' for a, z in runs)} | {'; '.join(where)} |")
    print(f"| **Total** | | **{tb}** | **{tc}** | | |")
else:
    sys.exit(__doc__)
