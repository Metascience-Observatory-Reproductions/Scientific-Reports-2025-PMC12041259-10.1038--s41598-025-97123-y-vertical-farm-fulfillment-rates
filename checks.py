"""Consistency checks on Tables 3 and 4 of PMC12041259 that need no random-number generator,
plus two checks on how the generated values were rounded and scaled.

Run:  python checks.py      (needs only numpy)
"""

import csv
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent


def pct(s):
    return float(s.rstrip("%"))


t4 = list(csv.DictReader(open(HERE / "table4_fulfillment.csv", encoding="utf-8")))
dem = np.array([float(r["Demand"]) for r in t4])
milp = np.array([pct(r["FR (MILP)"]) for r in t4])
ql = np.array([pct(r["FR (Q-Learning)"]) for r in t4])
gap = np.round(ql - milp, 2)

print("Table 4 (100 rows, 'across 100 one-year iterations')")

# 1. rows 51-100 repeat rows 1-50
same = sum(t4[i]["Demand"] == t4[i + 50]["Demand"] and t4[i]["FR (MILP)"] == t4[i + 50]["FR (MILP)"]
           and t4[i]["FR (Q-Learning)"] == t4[i + 50]["FR (Q-Learning)"] for i in range(50))
distinct = len({(r["Demand"], r["FR (MILP)"], r["FR (Q-Learning)"]) for r in t4})
print(f"1. Rows 51-100 equal rows 1-50 in all three columns: {same} of 50 pairs; "
      f"distinct rows in the table: {distinct} of 100.")

# 2. ranges
print(f"2. Ranges: Demand {dem.min():.0f}-{dem.max():.0f}; FR (MILP) {milp.min():.2f}-{milp.max():.2f}%; "
      f"FR (Q-Learning) {ql.min():.2f}-{ql.max():.2f}%.")

# 3. the Q-learning advantage
print(f"3. FR (Q-Learning) - FR (MILP): {gap.min():.2f} to {gap.max():.2f} points; "
      f"Q-learning higher in {(gap > 0).sum()} of 100 rows; mean gap {gap[:50].mean():.2f} points "
      f"(rows 1-50).")

# 4. association with demand
r_dm = np.corrcoef(dem[:50], milp[:50])[0, 1]
r_dq = np.corrcoef(dem[:50], ql[:50])[0, 1]
r_dg = np.corrcoef(dem[:50], gap[:50])[0, 1]
r_mg = np.corrcoef(milp[:50], gap[:50])[0, 1]
print(f"4. Pearson r over the 50 distinct rows: Demand vs FR (MILP) {r_dm:+.2f}; Demand vs FR (Q-Learning) "
      f"{r_dq:+.2f}; Demand vs gap {r_dg:+.2f}; FR (MILP) vs gap {r_mg:+.2f}.")

# 5. column means (the paper prints no summary of Table 4)
print(f"5. Means over all 100 rows: Demand {dem.mean():.2f}; FR (MILP) {milp.mean():.2f}%; "
      f"FR (Q-Learning) {ql.mean():.2f}%. The article reports no mean, SD or test for Table 4.")

# 6. rounding and scale of the generated values (uses the generator only to test variants)
np.random.seed(0)
u = np.random.random_sample(150)
d_round = sum(f"{85 + 75 * x:.0f}" == r["Demand"] for x, r in zip(u[:50], t4))
d_floor = sum(str(int(np.floor(85 + 75 * x))) == r["Demand"] for x, r in zip(u[:50], t4))
q_unr = sum(f"{55 + 19 * a + 4 + 4 * b:.2f}%" == r["FR (Q-Learning)"] for a, b, r in zip(u[50:100], u[100:150], t4))
q_rnd = sum(f"{float(r['FR (MILP)'][:-1]) + 4 + 4 * b:.2f}%" == r["FR (Q-Learning)"] for b, r in zip(u[100:150], t4))
q_frac = sum(f"{100 * ((0.55 + 0.19 * a) + (0.04 + 0.04 * b)):.2f}%" == r["FR (Q-Learning)"]
             for a, b, r in zip(u[50:100], u[100:150], t4))
print(f"6. Rows 1-50 reproduced by variants: Demand rounded {d_round}/50, floored {d_floor}/50; "
      f"FR (Q-Learning) from unrounded FR (MILP) {q_unr}/50, from printed FR (MILP) {q_rnd}/50; "
      f"same recipe on a 0-1 scale (uniform(0.55, 0.74) + uniform(0.04, 0.08), x100) {q_frac}/50.")

# ---------------------------------------------------------------------------------------------
t3 = list(csv.DictReader(open(HERE / "table3_accumulative.csv", encoding="utf-8")))
D = np.array([float(r["Demand"]) for r in t3])
PM = np.array([float(r["Production (MILP)"]) for r in t3])
PQ = np.array([float(r["Production (Q_Learning)"]) for r in t3])
FM = np.array([float(r["Fulfillment rate (MILP)"]) for r in t3])
FQ = np.array([float(r["Fulfillment rate (Q_Learning)"]) for r in t3])
EC = np.array([float(r["Electricity_Cost"]) for r in t3])

print("\nTable 3 (30 crop-customer rows, 'over 100 iterations'; the rngdetect screen in screen/ found no match)")
em = np.abs(100 * PM / D - FM)
eq = np.abs(100 * PQ / D - FQ)
print(f"7. 100 x Production / Demand vs printed fulfillment rate: MILP within 0.005 in {(em < 0.005).sum()} "
      f"of 30 rows (largest difference {em.max():.2f} points); Q-learning within 0.005 in "
      f"{(eq < 0.005).sum()} of 30 (largest {eq.max():.2f}).")
dg = np.round(FQ - FM, 2)
vals, cnt = np.unique(dg, return_counts=True)
print("8. Fulfillment rate (Q_Learning) - (MILP), printed: " +
      ", ".join(f"{v:.2f} x{c}" for v, c in zip(vals, cnt)) + ".")
r = next(r for r in t3 if r["Crop"] == "Basil" and r["Customer"] == "2")
print(f"9. Abstract's '78.5%' vs '58.5%' = Table 3, Basil, Customer 2: Q-learning {r['Fulfillment rate (Q_Learning)']}, "
      f"MILP {r['Fulfillment rate (MILP)']}. Highest Q-learning rate in Table 3: {FQ.max():.2f} "
      f"({t3[int(FQ.argmax())]['Crop']}, Customer {t3[int(FQ.argmax())]['Customer']}); "
      f"highest in Table 4: {ql.max():.2f}%.")
print(f"10. Electricity_Cost: {EC.min():.2f}-{EC.max():.2f}, {len(set(EC))} distinct values in 30 rows; "
      "no unit is given.")

# 11. seed 0 versus MATLAB's default stream (for the "Generator details" note)
print(f"11. First draw after seeding: NumPy seed 0 {np.random.RandomState(0).random_sample():.4f}; "
      f"NumPy seed 5489 (MATLAB's default stream) {np.random.RandomState(5489).random_sample():.4f}.")
