# Reproducing data in "Adaptive production strategy in vertical farm digital twins with Q-learning algorithms" with a random number generator

## Summary

- All **300 value cells of Table 4** (Demand, FR (MILP) and FR (Q-Learning) for "100 one-year
  iterations") are reproduced at their printed precision by NumPy's legacy generator after
  `np.random.seed(0)`.
- The recipe is three consecutive uniform draws of 50 values each: Demand `uniform(85, 160)`,
  FR (MILP) `uniform(55, 74)`, and FR (Q-Learning) = FR (MILP) + `uniform(4, 8)`. Rows 51–100 of
  the table repeat rows 1–50 exactly.
- The paper presents Table 4 as the models' results: it "summarises the overall system
  performance of both models across 100 one-year iterations". It does not say the fulfillment
  rates were drawn at random.
- Because FR (Q-Learning) is FR (MILP) plus a draw between 4 and 8, the Q-learning rate is higher
  than the MILP rate in every row, by 4.08 to 7.99 points.

## Paper

Luo Y., Ball P. "Adaptive production strategy in vertical farm digital twins with Q-learning
algorithms." *Scientific Reports* 2025; 15: 15129, published 30 April 2025.
[doi:10.1038/s41598-025-97123-y](https://doi.org/10.1038/s41598-025-97123-y) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC12041259).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Table

Table 4 is captioned "Overall demand fulfillment rate of MILP and Q-learning model." It has 100
rows numbered 1–100, printed as three side-by-side panels, with the columns No., Demand,
FR (MILP) and FR (Q-Learning). The table has no footnote. `table4_fulfillment.csv` is the table
transcribed from the article XML; it was checked against the PDF.

What the paper says about it (Results, "Optimisation results"):

> Table 3 provides a comprehensive comparison between the MILP and Q-learning models, focusing on
> production quantities and demand fulfillment rates across different crops and customers. This
> analysis takes into account variations in crop demand and electricity costs over 100
> iterations. In contrast, Table 4 summarises the overall system performance of both models
> across 100 one-year iterations. The results consistently show that the Q-learning model
> achieves higher demand fulfillment rates than the MILP model across various demand scenarios.

The MILP model and the Q-learning model are the two scheduling methods the paper compares. The
fulfillment rates are their outputs. On demand, the paper says (Case description) "Customer
orders vary, with fluctuations of 10 to 20 percent", and (Results, "Initial setting of variables
and parameters") "The monthly demand fluctuates by +/- 10 to 20 percent of the previous period's
demand for each seed type and customer." The Methods say optimal solutions are "generated in the
information layer using Python (a programming language)". The Discussion says "our study provides
empirical evidence of their feasibility and effectiveness in streamlining operations of a
real-world case". Data availability: "The datasets used and analysed during the current study are
available from the corresponding author on reasonable request."

## Finding

```python
import numpy as np
np.random.seed(0)
demand  = np.random.uniform(85, 160, 50)          # printed rounded to integers
fr_milp = np.random.uniform(55, 74, 50)           # printed as "%.2f%%"
fr_q    = fr_milp + np.random.uniform(4, 8, 50)   # printed as "%.2f%%"
# Table 4 rows 1-50 = (demand, fr_milp, fr_q); rows 51-100 repeat rows 1-50
```

- **Demand: 100 of 100 cells.** Uniform on [85, 160), rounded to the nearest integer. Draws 0–49.
- **FR (MILP): 100 of 100 cells.** Uniform on [55, 74) percent, printed to 2 decimals.
  Draws 50–99.
- **FR (Q-Learning): 100 of 100 cells.** FR (MILP) plus a uniform draw on [4, 8), printed to 2
  decimals. Draws 100–149. The sum uses the **unrounded** FR (MILP); adding the draw to the printed
  FR (MILP) reproduces only 37 of the 50 distinct values.
- **One stream.** The three blocks are consecutive positions 0–149 of a single stream seeded once,
  so one program drawing the three columns in order produces the whole table. The paper names
  Python, and the recipe is shown in NumPy.
- **Rows 51–100.** These rows are identical to rows 1–50 in all three columns, so the table
  holds 50 distinct rows, not 100.
- The paper does not say that the demand scenarios or the fulfillment rates were drawn from a
  uniform distribution. The fluctuation it describes is "+/- 10 to 20 percent of the previous
  period's demand", not independent draws between 85 and 160.

The `rngdetect` screen matched the Demand and FR (MILP) columns (200 cells). The FR (Q-Learning)
column was found here: the screen output in `screen/` matches the difference
FR (Q-Learning) − FR (MILP) to the same seed, from stream position 100. Run `python replay.py`
(NumPy only). It regenerates every cell, writes `compare.csv` and exits non-zero on any mismatch.
Its last line is:

    300 of 300 Table 4 cells reproduced at their printed precision.

## Published vs generated values

Generated values are rounded as printed. `compare.csv` has all 100 rows, with the generator's
exact output and the difference.

<table>
<tr><th rowspan="2">No.</th><th colspan="2">Demand</th><th colspan="2">FR (MILP)</th><th colspan="2">FR (Q-Learning)</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>1</td><td>126</td><td>126</td><td>65.83%</td><td>65.83%</td><td>72.55%</td><td>72.55%</td></tr>
<tr><td>2</td><td>139</td><td>139</td><td>63.33%</td><td>63.33%</td><td>68.41%</td><td>68.41%</td></tr>
<tr><td>3</td><td>130</td><td>130</td><td>73.78%</td><td>73.78%</td><td>80.72%</td><td>80.72%</td></tr>
<tr><td>49</td><td>109</td><td>109</td><td>70.75%</td><td>70.75%</td><td>77.61%</td><td>77.61%</td></tr>
<tr><td>50</td><td>112</td><td>112</td><td>55.09%</td><td>55.09%</td><td>63.08%</td><td>63.08%</td></tr>
<tr><td>51</td><td>126</td><td>126</td><td>65.83%</td><td>65.83%</td><td>72.55%</td><td>72.55%</td></tr>
<tr><td>52</td><td>139</td><td>139</td><td>63.33%</td><td>63.33%</td><td>68.41%</td><td>68.41%</td></tr>
<tr><td>99</td><td>109</td><td>109</td><td>70.75%</td><td>70.75%</td><td>77.61%</td><td>77.61%</td></tr>
<tr><td>100</td><td>112</td><td>112</td><td>55.09%</td><td>55.09%</td><td>63.08%</td><td>63.08%</td></tr>
</table>

## Supporting observations (`python checks.py`)

1. **Table 4 has 50 distinct rows.** Rows 51–100 equal rows 1–50 in all three columns (50 of 50
   pairs).
2. **Ranges match the recipe's bounds.** Demand 86–158; FR (MILP) 55.09–73.78%; FR (Q-Learning)
   60.76–81.38%.
3. **The Q-learning advantage is uniform.** FR (Q-Learning) − FR (MILP) runs from 4.08 to 7.99
   points, positive in 100 of 100 rows, mean 6.34 points over the 50 distinct rows.
4. **Fulfillment shows no relation to demand.** Over the 50 distinct rows, Pearson r is −0.08 for
   Demand vs FR (MILP), −0.10 for Demand vs FR (Q-Learning) and −0.13 for Demand vs the gap. The
   paper describes the farm as capacity-limited ("Under high demand, the farm priorities crop
   scheduling based on customer loyalty and profitability"), but the table shows no relation
   between demand and either model's fulfillment rate.
5. **No summary of Table 4 is reported.** The column means are Demand 125.36, FR (MILP) 62.74% and
   FR (Q-Learning) 69.09%; the article prints no mean, SD or test for Table 4, so there is no
   reported statistic to recheck.
6. **Rounding and scale.** Demand is rounded, not floored (floor reproduces 23 of 50). The same
   recipe on a 0–1 scale (`uniform(0.55, 0.74) + uniform(0.04, 0.08)`, times 100) also reproduces
   all 50 FR (Q-Learning) values, so the scale the program worked in cannot be told apart.
7. **Table 3 is internally inexact.** 100 × Production / Demand differs from the printed
   fulfillment rate in all 30 rows, by up to 0.74 points (MILP) and 0.43 points (Q-learning).
8. **Table 3's Q-learning gains are round numbers.** Fulfillment rate (Q_Learning) − (MILP) is
   exactly 20.00 points in 14 of 30 rows and 10.00 in 6 more.
9. **The abstract's headline comes from Table 3.** The abstract's Q-learning figure of 78.5% and
   MILP figure of 58.5% are Table 3, Basil, Customer 2. Table 3's highest Q-learning rate is 85.00
   (Garlic chive, Customer 2), and Table 4's is 81.38%.

## Not explained

- **Table 3.** None of its six numeric columns (Demand, both Production columns, both fulfillment
  rates, Electricity_Cost) is matched by the deep `rngdetect` screen (`screen/table3_columns.csv`
  and its output in `screen/out/`). The near-misses in observations 7 and 8 are not explained.
- **Table 2.** The customer demand values (30 cells, read by rows and by columns) are not matched
  by the screen (`screen/table2_customer_demand.csv`). With one decimal and many round values, a
  short table like this has little power in the screen.
- **Why rows 51–100 repeat rows 1–50.** Possible explanations include a table assembled by copying
  the first 50 rows, or a loop that reused the same 50 draws; the paper gives no reason.
- **Units of Demand.** Table 4 does not state a unit for Demand, and the values (86–158) are not
  derived here from Table 2's monthly averages.
- **Figures 5 and 6** plot demand fulfillment and production by crop and customer. They were not
  compared with Table 3 or Table 4.

## Open checks

- No earlier version (thesis, preprint or conference paper) by the authors was found; the
  repository copies of the article (White Rose, York St John) are the published version.
- The authors' code and datasets, which the Data availability statement offers "on reasonable
  request", have not been requested.
- Whether the MILP and Q-learning models were run at all for Table 4 cannot be checked from the
  article.
- No MATLAB equivalent is given. MATLAB treats seed 0 as its default setting, whose first `rand`
  is 0.8147 (NumPy seed 5489), not 0.5488 (NumPy seed 0; both printed by `checks.py`, item 11).
  The NumPy replay is the reference.

## Status

- Found with `rngdetect` version 0.1.0 (Europe PMC table screen, 2026-11-08).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the
  values entered the paper.

## About this reproduction

This repository documents one paper. A short script reproduces values that the paper
presents as data or results exactly from a standard random-number generator with a
well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
authors probably used that language), so you do not need to trust any detection tool: run
them and compare the output with the published values.

The match was replayed independently and reviewed against the paper's text. The scripts and
this write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every
cell it reports as reproduced equals the published value, and any published cell that does
not reproduce is listed under "Not explained".

**Reading it.** A reproduced column shows that the published numbers equal a generator's
output. It does not show how they got there. There can be innocent explanations, such as a
placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
anonymisation. The sections above state what the paper says about the values and what is
still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | Table 4, column 'Demand' | `np.random.seed(0)`, then `85 + 75 * np.random.random_sample(34)` | — | 0–33 | 34 of 34 |
| F1B2 | Table 4, column 'FR (MILP)' | `np.random.seed(0)`, then `55 + 19 * np.random.random_sample(84)` | — | 50–83 | 34 of 34 |
| F1B3 | Table 4, column 'Demand' | `np.random.seed(0)`, then `85 + 75 * np.random.random_sample(50)` | — | 18–49 | 32 of 32 |
| F1B4 | Table 4, column 'FR (MILP)' | `np.random.seed(0)`, then `55 + 19 * np.random.random_sample(100)` | — | 68–99 | 32 of 32 |
| F1B5 | Table 4, column 'FR (MILP)' | `np.random.seed(0)`, then `55 + 19 * np.random.random_sample(68)` | — | 50–67 | 18 of 18 |
| F1B6 | Table 4, column 'Demand' | `np.random.seed(0)`, then `85 + 75 * np.random.random_sample(18)` | — | 0–17 | 18 of 18 |
| F1B7 | Table 4, column 'FR (MILP)' | `np.random.seed(0)`, then `55 + 19 * np.random.random_sample(100)` | — | 84–99 | 16 of 16 |
| F1B8 | Table 4, column 'Demand' | `np.random.seed(0)`, then `85 + 75 * np.random.random_sample(50)` | — | 34–49 | 16 of 16 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | the paper, the table, the generating recipe, checks, what is not explained, status |
| `table4_fulfillment.csv` | Table 4 as printed, 100 rows, the paper's column names |
| `table3_accumulative.csv`, `table2_initial_values.csv` | Tables 3 and 2 as printed, for `checks.py` and the screen |
| `replay.py` | regenerates Table 4 with NumPy and compares every cell; writes `compare.csv`; exits non-zero on any mismatch |
| `checks.py` | consistency checks on Tables 3 and 4 |
| `compare.csv` | per row and column: published value, generated value (the generator's exact output) and diff (published − generated) |
| `screen/` | the columns screened here with `rngdetect screen --gpu --deep` and its output |
| `requirements.txt` | `numpy` |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Acknowledgements). "The research work underlying this paper was conducted as part of the project “Multiscale Digital Twin-Driven Smart Manufacturing System for High Value-Added Products project”, which is funded by the UK’s Engineering and Physical Sciences Research Council (EPSRC) with the project funding reference number EP/ T024844 /1."
