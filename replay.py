"""Regenerate Table 4 of PMC12041259 from np.random.seed(0).

Paper: Luo Y., Ball P. "Adaptive production strategy in vertical farm digital twins with
Q-learning algorithms", Scientific Reports 2025; 15: 15129.
https://doi.org/10.1038/s41598-025-97123-y

Table 4 ("Overall demand fulfillment rate of MILP and Q-learning model.") has 100 rows, No. 1-100,
with three value columns: Demand, FR (MILP) and FR (Q-Learning). `table4_fulfillment.csv` is the
table transcribed from the article XML (checked against the PDF). This script regenerates all
300 cells with one seeded NumPy stream:

    np.random.seed(0)
    demand  = np.random.uniform(85, 160, 50)          # draws   0-49, printed as integers
    fr_milp = np.random.uniform(55, 74, 50)           # draws  50-99, printed as "%.2f%%"
    fr_q    = fr_milp + np.random.uniform(4, 8, 50)   # draws 100-149, unrounded fr_milp
    rows 51-100 repeat rows 1-50

It writes compare.csv (published, generated = the exact generator output before rounding,
diff = published - generated) and exits non-zero if any cell is not reproduced at its printed
precision.

Run:  python replay.py      (needs only numpy)
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent

# --- the generating recipe ---------------------------------------------------------------
np.random.seed(0)
demand = np.random.uniform(85, 160, 50)              # stream positions 0-49
fr_milp = np.random.uniform(55, 74, 50)              # stream positions 50-99
fr_q = fr_milp + np.random.uniform(4, 8, 50)         # stream positions 100-149

GEN = {"Demand": (demand, 0, "{:.0f}"),
       "FR (MILP)": (fr_milp, 2, "{:.2f}%"),
       "FR (Q-Learning)": (fr_q, 2, "{:.2f}%")}
START = {"Demand": 0, "FR (MILP)": 50, "FR (Q-Learning)": 100}

# --- compare with the published table ------------------------------------------------------
rows = list(csv.DictReader(open(HERE / "table4_fulfillment.csv", encoding="utf-8")))
assert [int(r["No."]) for r in rows] == list(range(1, 101))

out, tally = [], {c: [0, 0] for c in GEN}
for r in rows:
    no = int(r["No."])
    i = (no - 1) % 50                       # rows 51-100 repeat rows 1-50
    rec = {"No.": no, "generated_row": i + 1}
    for col, (g, dec, fmt) in GEN.items():
        printed = r[col]
        gen_text = fmt.format(g[i])
        ok = printed == gen_text
        tally[col][0] += ok
        tally[col][1] += 1
        pub = float(printed.rstrip("%"))
        d = pub - float(g[i])
        rec[f"{col}_published"] = printed.rstrip("%")
        rec[f"{col}_generated"] = repr(float(g[i]))
        rec[f"{col}_diff"] = "0" if d == 0 else f"{d:.2e}"
        if not ok:
            print(f"  MISMATCH No. {no} {col}: published {printed}, generated {gen_text}")
    out.append(rec)

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

for col, (ok, n) in tally.items():
    s = START[col]
    print(f"{col}: {ok} of {n} cells reproduced (stream positions {s}-{s + 49}, each used for rows "
          f"1-50 and again for rows 51-100)")
ok = sum(v[0] for v in tally.values())
n = sum(v[1] for v in tally.values())
print(f"\n{ok} of {n} Table 4 cells reproduced at their printed precision.")
sys.exit(0 if ok == n else 1)
