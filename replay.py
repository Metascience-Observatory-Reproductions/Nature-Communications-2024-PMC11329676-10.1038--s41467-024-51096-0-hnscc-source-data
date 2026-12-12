"""Regenerate the Source Data cells that equal R runif() draws, and compare them with the workbook.

Each block in blocks.csv is `runif(n, min, max)` from R's default generator (Mersenne-Twister,
Inversion) after set.seed(seed): draws first_draw .. first_draw + n - 1 of that seed's stream
(0-based), mapped as min + (max - min) * u, exactly as R's runif() computes it. The published cells
are read from PMC11329676-hnscc-source-data.csv, a transcription of the article's Source Data file.

A cell counts as reproduced when the generated value, written the way the block's cells are written,
equals the published value. The workbook holds two kinds of block (trailing zeros dropped in both):
  - "15 digits": 15 significant digits (printf %.15g), e.g. 77.4360883855261;
  - "11 chars": Excel's General format in an 11-character cell, i.e. rounded to 10 - (integer digits)
    decimals, e.g. 23.57496422 (8 decimals) and 0.800547946 (9 decimals).

Plain NumPy (no rngdetect). Writes compare.csv; exits non-zero on any mismatch.
"""
import csv
import re
import sys

import numpy as np

DATA = "PMC11329676-hnscc-source-data.csv"
BLOCKS = "blocks.csv"



# ---------------------------------------------------------------- R's RNG, in NumPy -------
def r_set_seed(seed):
    """R's set.seed(seed) for the default Mersenne-Twister: scramble the seed, load the state."""
    s = seed & 0xFFFFFFFF
    for _ in range(50):
        s = (69069 * s + 1) & 0xFFFFFFFF
    words = []
    for _ in range(625):
        s = (69069 * s + 1) & 0xFFFFFFFF
        words.append(s)
    rs = np.random.RandomState()
    rs.set_state(("MT19937", np.array(words[1:], dtype=np.uint32), 624, 0, 0.0))
    return rs


def unif_rand(rs, n):
    """n uniforms as R's unif_rand(): one 32-bit Mersenne-Twister word times 2^-32, kept off 0 and 1."""
    u = rs.randint(0, 2**32, size=n, dtype=np.uint32).astype(np.float64) * 2.3283064365386963e-10
    i32 = 2.328306437080797e-10
    return np.where(u <= 0.0, 0.5 * i32, np.where(1.0 - u <= 0.0, 1.0 - 0.5 * i32, u))


def sig_digits(text):
    mant = text.lower().split("e")[0].replace("-", "").replace(".", "").lstrip("0")
    return len(mant)


def as_written(g, style):
    """The generated value as the workbook writes a cell of this block."""
    if style == "15 digits":
        return float(f"{g:.15g}")
    int_digits = len(str(int(abs(g))))
    return round(g, 10 - int_digits)


def cells_of(rng):
    col, r0, r1 = re.match(r"([A-Z]+)(\d+):[A-Z]+(\d+)$", rng).groups()
    return [f"{col}{r}" for r in range(int(r0), int(r1) + 1)]


# ---------------------------------------------------------------- compare ------------------
published = {(r["sheet"], r["cell"]): r["value"] for r in csv.DictReader(open(DATA, encoding="utf-8"))}
blocks = list(csv.DictReader(open(BLOCKS, encoding="utf-8")))
streams = {}
for seed in sorted({int(b["seed"]) for b in blocks}):
    need = max(int(b["first_draw"]) + int(b["n"]) for b in blocks if int(b["seed"]) == seed)
    streams[seed] = unif_rand(r_set_seed(seed), need)

out, n_ok, n_bad, per_seed = [], 0, 0, {}
for b in blocks:
    seed, first, mn, mx = int(b["seed"]), int(b["first_draw"]), float(b["min"]), float(b["max"])
    cells = cells_of(b["cells"])
    texts = [published[(b["sheet"], c)] for c in cells]
    style = "15 digits" if max(sig_digits(t) for t in texts) > 10 else "11 chars"
    for k, (cell, text) in enumerate(zip(cells, texts)):
        g = mn + (mx - mn) * streams[seed][first + k]          # runif(n, min, max)
        p = float(text)
        ok = as_written(g, style) == p
        d = p - g
        out.append({"block": b["block"], "seed": seed, "draw": first + k, "sheet": b["sheet"], "cell": cell,
                    "panel": b["panel"], "measure": b["measure"], "group": b["group"], "written_as": style,
                    "published": text, "generated": repr(float(g)), "diff": "0" if d == 0 else f"{d:.2e}"})
        if ok:
            n_ok += 1
            s = per_seed.setdefault(seed, [0, 0])
            s[0] += 1
        else:
            n_bad += 1
            print(f"MISMATCH {b['block']} {b['sheet']}!{cell}: published {text}, generated {g!r}")
    per_seed.setdefault(seed, [0, 0])[1] += 1

with open("compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(out[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(out)

for seed, (cells_ok, nb) in sorted(per_seed.items()):
    print(f"set.seed({seed}): {nb} blocks, {cells_ok} cells reproduced")
print(f"{n_ok} of {len(out)} Source Data cells reproduced by R runif() after set.seed(42) / set.seed(123)")
sys.exit(1 if n_bad or n_ok != len(out) else 0)
