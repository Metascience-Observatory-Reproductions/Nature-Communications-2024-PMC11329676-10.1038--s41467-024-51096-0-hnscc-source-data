"""Transcribe every cell of Source Data.xlsx (all 18 sheets) to PMC11329676-hnscc-source-data.csv.

Reads sources/Source Data.xlsx (from the article's Source Data zip, see README) and writes one row per
non-empty cell: sheet, cell, row, column, kind (number or text) and the cell text exactly as stored in the
workbook's XML. Needs only the Python standard library. The committed CSV was written by this script.
"""
import csv
import re
import sys
import zipfile
from xml.etree import ElementTree as ET

SRC = sys.argv[1] if len(sys.argv) > 1 else "sources/Source Data.xlsx"
OUT = "PMC11329676-hnscc-source-data.csv"
NS = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
      "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships"}

z = zipfile.ZipFile(SRC)
shared = []
if "xl/sharedStrings.xml" in z.namelist():
    for si in ET.fromstring(z.read("xl/sharedStrings.xml")).findall("m:si", NS):
        shared.append("".join(t.text or "" for t in si.iter(f"{{{NS['m']}}}t")))
wbx = ET.fromstring(z.read("xl/workbook.xml"))
rels = {r.get("Id"): r.get("Target") for r in ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))}
rows = []
for sh in wbx.find("m:sheets", NS):
    name = sh.get("name")
    target = rels[sh.get(f"{{{NS['r']}}}id")].lstrip("/")
    path = target if target.startswith("xl/") else "xl/" + target
    for c in ET.fromstring(z.read(path)).iter(f"{{{NS['m']}}}c"):
        ref, t = c.get("r"), c.get("t")
        v = c.find("m:v", NS)
        if t == "inlineStr":
            text, kind = "".join(x.text or "" for x in c.iter(f"{{{NS['m']}}}t")), "text"
        elif v is None:
            continue
        elif t == "s":
            text, kind = shared[int(v.text)], "text"
        elif t in ("str", "b", "e"):
            text, kind = v.text, "text"
        else:
            text, kind = v.text, "number"
        col, row = re.match(r"([A-Z]+)(\d+)", ref).groups()
        rows.append([name, ref, int(row), col, kind, text])
with open(OUT, "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["sheet", "cell", "row", "column", "kind", "value"])
    w.writerows(rows)
print(f"{len(rows)} cells from {SRC} written to {OUT}")
