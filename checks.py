"""Consistency checks that need no random-number generator.

Reads the transcription of Source Data.xlsx (PMC11329676-hnscc-source-data.csv) and blocks.csv.
  1. The p-values printed in the Source Data, recomputed from the published cells.
  2. How the reproduced cells are written (15 significant digits or Excel's 11-character General).
  3. The ranges of the blocks: round bounds, values inside them, ranges shared between panels.
  4. Group sizes against the figure captions.
  5. Stream layout: draws used and draws not found, per seed.
  6. Numeric cells of the workbook that are not reproduced.
"""
import csv
import itertools
import re
from collections import Counter, defaultdict

import numpy as np
from scipy import stats

cells = {}
for r in csv.DictReader(open("PMC11329676-hnscc-source-data.csv", encoding="utf-8")):
    cells[(r["sheet"], r["cell"])] = r
blocks = list(csv.DictReader(open("blocks.csv", encoding="utf-8")))


def num(sheet, ref):
    r = cells.get((sheet, ref))
    if r is None:
        return None
    if r["kind"] == "number":
        return float(r["value"])
    m = re.fullmatch(r"\s*p\s*=\s*([0-9.eE-]+)\s*", r["value"])          # e.g. "p = 0.03620261"
    return float(m.group(1)) if m else None


def column(sheet, col, r0):
    out, r = [], r0
    while (sheet, f"{col}{r}") in cells and cells[(sheet, f"{col}{r}")]["kind"] == "number":
        out.append(float(cells[(sheet, f"{col}{r}")]["value"]))
        r += 1
    return np.array(out)


def g7(x):
    return float(f"{x:.7g}")


def sig_digits(text):
    return len(text.lower().split("e")[0].replace("-", "").replace(".", "").lstrip("0"))


def cells_of(rng):
    col, r0, r1 = re.match(r"([A-Z]+)(\d+):[A-Z]+(\d+)$", rng).groups()
    return col, int(r0), int(r1)


reproduced = set()
for b in blocks:
    col, r0, r1 = cells_of(b["cells"])
    reproduced |= {(b["sheet"], f"{col}{r}") for r in range(r0, r1 + 1)}

# ------------------------------------------------------------------------------------------------
print("1. Printed p-values recomputed from the published cells")
print("   Each panel's p-values sit beside it in pair order (group 1 vs 2, 1 vs 3, ...). Tested: R's default")
print("   t.test (Welch) and Student's t-test, on the cells as published and rounded to 2 or 1 decimals, and")
print("   Tukey's HSD. A recipe 'matches' when it gives every printed p-value of the panel to 7 significant digits.")
# (panel, sheet, group columns, first data row, p-value cells in pair order, generated?)
PANELS = [
    ("Fig. 2F CD8+", "Fig2", "GH", 14, ["J13"]),
    ("Fig. 2G Ki67+", "Fig2", "GH", 25, ["J24"]),
    ("Fig. 2G Cas3+ in tumors", "Fig2", "LM", 25, ["O24"]),
    ("Fig. 2I Cas3+ in stromal", "Fig2", "GH", 36, ["J34"]),
    ("Fig. 2K lesion area", "Fig2", "GHIJ", 47, [f"L{r}" for r in range(46, 52)]),
    ("Fig. 3F Ki67+", "Fig3", "BCDE", 60, [f"G{r}" for r in range(59, 65)]),
    ("Fig. 3G Cas3+ in tumors", "Fig3", "BCDE", 71, [f"G{r}" for r in range(70, 76)]),
    ("Fig. 3H Cas3+ in stromal", "Fig3", "BCDE", 82, [f"G{r}" for r in range(81, 87)]),
    ("Fig. 3I CD8+", "Fig3", "BCDE", 93, [f"G{r}" for r in range(92, 98)]),
    ("Fig. 3I CD8+GZMB+", "Fig3", "IJKL", 93, [f"N{r}" for r in range(92, 98)]),
    ("Fig. 6E Ki67+", "Fig6", "BCDEF", 25, [f"H{r}" for r in range(24, 34)]),
    ("Fig. 6G Cas3+ in tumors", "Fig6", "BCDEF", 38, [f"H{r}" for r in range(36, 46)]),
    ("Fig. 6I CD8+", "Fig6", "BCDEF", 49, [f"H{r}" for r in range(47, 57)]),
    ("Fig. 6J CD8+GZMB+", "Fig6", "BCDEF", 60, [f"H{r}" for r in range(58, 68)]),
    ("Fig. 7H CD8+", "Fig7", "BC", 3, ["E2"]),
    ("Fig. 7H CD8+GZMB+", "Fig7", "FG", 3, ["I2"]),
    ("Fig. 7I CD8+", "Fig7", "JK", 3, ["M2"]),
    ("Fig. 7I CD8+PDCD1+", "Fig7", "NO", 3, ["Q2"]),
    ("Fig. 9C lesion area", "Fig9", "BCD", 3, ["F1", "F2", "F3"]),
    ("Fig. 9D ITGB6+", "Fig9", "BCD", 14, ["F13", "F14", "F15"]),
    ("Fig. 9E PF4+", "Fig9", "BCD", 25, ["F24", "F25", "F26"]),
    ("Supp. Fig. 1A lesion area", "Figs1", "BCD", 3, ["F1", "F2", "F3"]),
    ("Supp. Fig. 1D CD276+ D41", "Figs1", "LMN", 17, ["P15", "P16", "P17"]),
    ("Supp. Fig. 1E KI67+ D13", "Figs1", "BCD", 30, ["F28", "F29", "F30"]),
    ("Supp. Fig. 1E KI67+ D27", "Figs1", "GHI", 30, ["K28", "K29", "K30"]),
    ("Supp. Fig. 1E KI67+ D41", "Figs1", "LMN", 30, ["P28", "P29", "P30"]),
    ("Supp. Fig. 1F CAS3+ D13", "Figs1", "BCD", 44, ["F43", "F44", "F45"]),
    ("Supp. Fig. 1F CAS3+ D27", "Figs1", "GHI", 44, ["K43", "K44", "K45"]),
    ("Supp. Fig. 1F CAS3+ D41", "Figs1", "LMN", 44, ["P43", "P44", "P45"]),
    ("Supp. Fig. 5B ITGB6+", "Figs5", "BCDE", 3, [f"G{r}" for r in range(1, 7)]),
    ("Supp. Fig. 5I lesion area", "Figs5", "BC", 14, ["E12"]),
    ("Supp. Fig. 6F CX3CL1+", "Figs6", "BC", 3, ["E1"]),
    ("Supp. Fig. 8J lesion area", "Figs8", "BCDE", 20, [f"G{r}" for r in range(19, 25)]),
    ("Supp. Fig. 8L KI67+", "Figs8", "BCDE", 31, [f"G{r}" for r in range(30, 36)]),
    ("Supp. Fig. 8N CAS3+", "Figs8", "BCDE", 42, [f"G{r}" for r in range(41, 47)]),
]
# panels whose cells are not reproduced, for comparison
OTHER = [
    ("Fig. 2D ITGB6+", "Fig2", "GHI", 3, ["K1", "K2", "K3"]),
    ("Fig. 3D lesion area", "Fig3", "BCDE", 38, [f"G{r}" for r in range(37, 43)]),
    ("Fig. 6B lesion area", "Fig6", "BCDEF", 3, [f"H{r}" for r in range(2, 12)]),
    ("Fig. 6G Cas3+ in stromal", "Fig6", "JKLMN", 38, [f"P{r}" for r in range(36, 46)]),
    ("Supp. Fig. 1D CD276+ D13", "Figs1", "BCD", 17, ["F15", "F16", "F17"]),
    ("Supp. Fig. 1D CD276+ D27", "Figs1", "GHI", 17, ["K15", "K16", "K17"]),
]


def recipes(X):
    pairs = list(itertools.combinations(range(len(X)), 2))
    out = {}
    for d in (None, 2, 1):
        r = (lambda x: x) if d is None else (lambda x, d=d: np.round(x, d))
        tag = "as published" if d is None else f"rounded to {d} dp"
        out[f"Welch, {tag}"] = [stats.ttest_ind(r(X[i]), r(X[j]), equal_var=False).pvalue for i, j in pairs]
        out[f"Student, {tag}"] = [stats.ttest_ind(r(X[i]), r(X[j])).pvalue for i, j in pairs]
    if len(X) > 2:
        T = stats.tukey_hsd(*X).pvalue
        out["Tukey HSD, as published"] = [T[i, j] for i, j in pairs]
    return out


def run_panels(panels, label):
    tally = Counter()
    for name, sheet, cols, r0, pcells in panels:
        X = [column(sheet, c, r0) for c in cols]
        pub = [num(sheet, p) for p in pcells]
        hits = [k for k, v in recipes(X).items() if all(g7(a) == b for a, b in zip(v, pub))]
        n_rep = sum((sheet, f"{c}{r0 + i}") in reproduced for c, x in zip(cols, X) for i in range(len(x)))
        n_all = sum(len(x) for x in X)
        tally[hits[0] if hits else "none"] += 1
        print(f"   {name:28s} n={'/'.join(str(len(x)) for x in X):11s} cells reproduced {n_rep:3d}/{n_all:3d}; "
              f"{len(pub):2d} p-values; match: {'; '.join(hits) if hits else 'none of the recipes'}")
        if not hits:
            w = recipes([np.round(x, 2) for x in X])["Welch, as published"]
            print(f"      printed {', '.join(f'{p:.7g}' for p in pub)}; Welch on 2-dp values {', '.join(f'{p:.7g}' for p in w)}")
    print(f"   {label}: " + "; ".join(f"{k}: {v} panels" for k, v in tally.most_common()))


run_panels(PANELS, "Panels with reproduced cells")
print("   For comparison, panels whose cells are not reproduced:")
run_panels(OTHER, "Panels without reproduced cells")
print("   The captions name two-tailed unpaired Student's t-tests (two groups) or one-way ANOVA with Tukey's test.")

# ------------------------------------------------------------------------------------------------
print("\n2. How the reproduced cells are written")
style = {}
for b in blocks:
    col, r0, r1 = cells_of(b["cells"])
    texts = [cells[(b["sheet"], f"{col}{r}")]["value"] for r in range(r0, r1 + 1)]
    style[b["block"]] = "15 significant digits" if max(map(sig_digits, texts)) > 10 else "Excel General, 11 characters"
for k, v in Counter(style.values()).items():
    n = sum(int(b["n"]) for b in blocks if style[b["block"]] == k)
    print(f"   {k}: {v} blocks, {n} cells")
by_sheet = defaultdict(Counter)
for b in blocks:
    by_sheet[b["sheet"]][style[b["block"]]] += 1
print("   by sheet: " + "; ".join(f"{s}: " + ", ".join(f"{n} {k.split(',')[0]}" for k, n in c.items())
                                  for s, c in by_sheet.items()))

# ------------------------------------------------------------------------------------------------
print("\n3. Ranges")
dec = Counter(max(len(x.split(".")[1]) if "." in x else 0 for x in (b["min"], b["max"])) for b in blocks)
print("   decimals in the bounds (min, max) of the 113 blocks: " + ", ".join(f"{k}: {v} blocks" for k, v in sorted(dec.items())))
inside = 0
for b in blocks:
    col, r0, r1 = cells_of(b["cells"])
    v = [float(cells[(b["sheet"], f"{col}{r}")]["value"]) for r in range(r0, r1 + 1)]
    inside += all(float(b["min"]) <= x <= float(b["max"]) for x in v)
print(f"   blocks whose cells all lie within [min, max]: {inside} of {len(blocks)}")
shared = defaultdict(list)
for b in blocks:
    shared[(b["seed"], b["min"], b["max"])].append(f"{b['panel']} {b['measure']} {b['group']}")
print("   ranges used by more than one block (same seed):")
for (seed, lo, hi), where in shared.items():
    if len(where) > 1:
        print(f"     set.seed({seed}) runif(n, {lo}, {hi}): " + " | ".join(where))

# ------------------------------------------------------------------------------------------------
print("\n4. Group sizes")
for sheet, cols, r0, caption in [
    ("Fig7", "BCFGJKNO", 3, 'Fig. 7 caption: "n = 40 in PF4_low and n = 41 in PF4_high"'),
    ("Figs1", "BCD", 3, 'Supp. Fig. 1 caption: "IgG=8, Resistant=11, Sensitive=7"'),
    ("Figs1", "LMN", 30, 'Supp. Fig. 1 caption: "Day 41 IgG=8, Resistant=11, Sensitive=7, Day 13 and 27 n=6"'),
    ("Figs1", "BCD", 30, 'Supp. Fig. 1 caption (Day 13): "n=6"'),
]:
    sizes = ", ".join(f"{cells[(sheet, f'{c}{r0 - 1}')]['value']} {len(column(sheet, c, r0))}" for c in cols)
    print(f"   {sheet} {cols} from row {r0}: {sizes}.  {caption}")
for a, b, grp in (("B", "J", "Pf4_high"), ("C", "K", "Pf4_low")):
    x, y = column("Fig7", a, 3), column("Fig7", b, 3)
    print(f"   Fig7 'CD8+' {grp}: column {a} (Fig. 7H) vs column {b} (Fig. 7I), {len(x)} rows: "
          f"{int(np.sum(np.isclose(x, y, rtol=0, atol=1e-6)))} rows equal, Pearson r = {np.corrcoef(x, y)[0, 1]:.3f}, "
          f"means {x.mean():.2f} and {y.mean():.2f}")

# ------------------------------------------------------------------------------------------------
print("\n5. Stream layout")
for seed in sorted({b["seed"] for b in blocks}, key=int):
    bs = sorted((b for b in blocks if b["seed"] == seed), key=lambda b: int(b["first_draw"]))
    used = sum(int(b["n"]) for b in bs)
    last = int(bs[-1]["first_draw"]) + int(bs[-1]["n"])
    runs, pos, gaps = [], 0, []
    for b in bs:
        f, n = int(b["first_draw"]), int(b["n"])
        if f > pos:
            gaps.append(f - pos)
        if runs and runs[-1][1] == f:
            runs[-1][1] = f + n
        else:
            runs.append([f, f + n])
        pos = f + n
    print(f"   set.seed({seed}): {len(bs)} blocks, {used} cells from draws 0-{last - 1}; {len(runs)} runs of consecutive "
          f"draws; draws not found in the Source Data: {last - used} in {len(gaps)} gaps (sizes {', '.join(map(str, gaps))})")
    print("     runs (0-based, inclusive): " + ", ".join(f"{a}-{b - 1}" for a, b in runs))
    by_panel = defaultdict(list)
    for b in bs:
        by_panel[b["panel"] + " " + b["measure"]].append((int(b["first_draw"]), int(b["n"])))
    split = [p for p, fs in by_panel.items()
             if max(f + n for f, n in fs) - min(f for f, _ in fs) != sum(n for _, n in fs)]
    print(f"     {len(by_panel)} panels; panels whose group columns are not one run of consecutive draws: "
          f"{', '.join(sorted(split)) or 'none'}")

# ------------------------------------------------------------------------------------------------
print("\n6. Numeric cells not reproduced")
numeric = [(k, r) for k, r in cells.items() if r["kind"] == "number"]
print(f"   numeric cells in the workbook: {len(numeric)}; reproduced: {len(reproduced)}")
rest = Counter()
long_runs = defaultdict(list)
for (sheet, ref), r in numeric:
    if (sheet, ref) in reproduced:
        continue
    s = sig_digits(r["value"])
    v = float(r["value"])
    if v == int(v) and "e" not in r["value"].lower():
        rest["integers"] += 1
    elif abs(v) < 1 and ("e" in r["value"].lower() or s <= 7) and sheet != "Fig1":
        rest["values below 1 with at most 7 significant digits (mostly p-values)"] += 1
    elif s <= 6:
        rest["1-6 significant digits"] += 1
    else:
        rest["7 or more significant digits"] += 1
        col = re.match(r"[A-Z]+", ref).group(0)
        long_runs[(sheet, col)].append(int(r["row"]))
for k, v in rest.items():
    print(f"   {k}: {v}")
print("   columns holding not-reproduced cells with 7 or more significant digits (sheet!column: rows):")
for (sheet, col), rows in sorted(long_runs.items()):
    rows.sort()
    spans, a = [], rows[0]
    for x, y in zip(rows, rows[1:] + [None]):
        if y != x + 1:
            spans.append(f"{a}-{x}" if a != x else f"{a}")
            a = y
    print(f"     {sheet}!{col}: {', '.join(spans)}")

# ------------------------------------------------------------------------------------------------
print("\n7. Sheet Fig1 (Fig. 1C growth curves, not reproduced): cells sharing their decimal digits")
frac = defaultdict(list)
for (sheet, ref), r in numeric:
    if sheet == "Fig1" and ref.startswith("C") and "." in r["value"] and len(r["value"].split(".")[1]) >= 5:
        frac[r["value"].split(".")[1]].append((int(r["row"]), r["value"]))
groups = [sorted(v) for v in frac.values() if len(v) > 1]
print(f"   column C cells with 5 or more decimals whose decimal digits repeat in another cell: "
      f"{sum(len(g) for g in groups)} cells in {len(groups)} groups")
for g in sorted(groups)[:6]:
    print("     " + ", ".join(f"C{row} = {v}" for row, v in g))
