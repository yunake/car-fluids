#!/usr/bin/env python3
"""Build index.html from src/ (run from anywhere: python3 build.py).

src/page.html    page, styles and code; @@CATALOG@@ marks where the data goes
src/base.json    [docs, vinIndex, wmi, historic, [variants, fluidRows], docLinks, extraLabels]
src/specs.jsonl  one approval row per line:
  [make, model, from, to, variant, system, viscosity, standard, alternatives, oem_product,
   note, "url · section", tier("oem" = vehicle maker, "lube" = lubricant maker), capacity, interval]
"""
import json, pathlib
root = pathlib.Path(__file__).resolve().parent
base = json.loads((root / "src/base.json").read_text(encoding="utf-8"))
SYS = {"oil","mt","at","cvt","dct","transfer","axle","coolant","brake","clutch","steering","ac_refrigerant","ac_oil","ev_reducer","ev_coolant"}
sources, rows, seen = {}, [], set()
for n, line in enumerate((root / "src/specs.jsonl").read_text(encoding="utf-8").splitlines(), 1):
    r = json.loads(line)
    assert len(r) == 15 and r[5] in SYS and r[11].startswith("http") and r[2] <= r[3], (n, line[:200])
    if line in seen: continue
    seen.add(line)
    r[11] = sources.setdefault(r[11], len(sources))
    rows.append(r)
data = json.dumps(base + [rows, list(sources)], ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
page = (root / "src/page.html").read_text(encoding="utf-8")
assert page.count("@@CATALOG@@") == 1
(root / "index.html").write_text(page.replace("@@CATALOG@@", data), encoding="utf-8")
print(len(rows), "rows,", len(sources), "sources")
