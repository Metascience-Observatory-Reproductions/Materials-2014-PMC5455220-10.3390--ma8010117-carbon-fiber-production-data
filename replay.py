"""Regenerate Table 1 of Xiao, Hao & Ding (2015), Materials 8:117-136, from MATLAB's default
random stream (Mersenne Twister, seed 5489), using NumPy only.

np.random.RandomState(5489).random_sample() returns the same doubles as MATLAB's rand after
rng('default') (or in a fresh MATLAB session). The recipe:

    rand(42, 8);          % draws 0-335: consumed, no published value reproduced from them
    U = rand(42, 8);      % draws 336-671, filled column by column
    column j of Table 1 = a_j + b_j * U(:, j), printed at the table's precision
    matrix rows 1-40 -> Table 1 Nos. 6-45; matrix rows 41-42 -> Nos. 49-50

Writes compare.csv (published, generated, diff = published - generated for every cell) and
exits non-zero unless every claimed cell equals the generated value at the printed precision.
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent

# column name in Table 1, a, b, decimals printed, rule (round or floor)
COLUMNS = [
    ('Viscosity Average Molecular Weight (10^4)', 6.0, 6.0, 1, 'round'),
    ('Conversion Ratio (%)', 77.0, 22.0, 1, 'round'),
    ('Solid Content (%)', 17.0, 6.0, 1, 'round'),
    ('Spinning Jet Drawing Ratio (%)', -50.0, -20.0, 1, 'round'),
    ('Coagulating Bath Temperature (°C)', 13.0, 7.0, 0, 'floor'),
    ('Total Drawing Ratio', 5.0, 2.0, 2, 'round'),
    ('Strength (CN/d)', 3.0, 2.0, 2, 'round'),
    ('Structure Parameter', 12.0, 6.0, 2, 'round'),
]
# Table 1 No. -> row of the 42-row matrix
MATRIX_ROW = {no: no - 5 for no in range(6, 46)}
MATRIX_ROW.update({49: 41, 50: 42})
# the one cell of the 42 matrix rows that the recipe does not reproduce (see README, "Not explained")
NOT_CLAIMED = {(17, 'Spinning Jet Drawing Ratio (%)')}

# ---- the generator ---------------------------------------------------------------------
rs = np.random.RandomState(5489)      # MATLAB: rng('default')
rs.random_sample(42 * 8)              # MATLAB: rand(42, 8)  (draws 0-335)
U = rs.random_sample(42 * 8).reshape(8, 42).T   # MATLAB: U = rand(42, 8), column-major

GEN = {name: a + b * U[:, j] for j, (name, a, b, dec, rule) in enumerate(COLUMNS)}


def reproduces(pub, gen, dec, rule):
    step = 10.0 ** -dec
    if rule == 'floor':                     # printed = floor(generated)
        return pub <= gen < pub + step
    return abs(pub - gen) <= step / 2 * (1 + 1e-9)   # printed = round(generated, dec)


rows = list(csv.DictReader(open(HERE / 'carbon_fiber_table1.csv', encoding='utf-8')))
out = []
ok = n = 0
per_col = {c[0]: [0, 0] for c in COLUMNS}
for r in rows:
    no = int(r['No.'])
    m = MATRIX_ROW.get(no)
    rec = {'No.': no, 'matrix_row': m if m else '',
           'first_column_draw': 336 + m - 1 if m else ''}
    for j, (name, a, b, dec, rule) in enumerate(COLUMNS):
        pub = float(r[name])
        if m is None:
            rec.update({f'{name}_published': r[name], f'{name}_generated': '', f'{name}_diff': ''})
            continue
        gen = float(GEN[name][m - 1])
        d = pub - gen
        rec.update({f'{name}_published': r[name], f'{name}_generated': repr(gen),
                    f'{name}_diff': '0' if d == 0 else f'{d:.2e}'})
        if (no, name) in NOT_CLAIMED:
            continue
        good = reproduces(pub, gen, dec, rule)
        per_col[name][0] += good
        per_col[name][1] += 1
        ok += good
        n += 1
        if not good:
            print(f'MISMATCH No. {no}, {name}: published {r[name]}, generated {gen!r}')
    out.append(rec)

with open(HERE / 'compare.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

for j, (name, a, b, dec, rule) in enumerate(COLUMNS):
    form = f'{a:g} + {b:g}*u' if b > 0 else f'{a:g} - {-b:g}*u'
    form = f'floor({form})' if rule == 'floor' else f'{form}, {dec} decimal(s)'
    k_ok, k_n = per_col[name]
    print(f'{name:45s} draws {336 + 42 * j}-{336 + 42 * j + 41}  {form:32s} {k_ok} of {k_n}')
print('Not claimed: No. 17, Spinning Jet Drawing Ratio (%): published -55.8, generated '
      f"{float(GEN['Spinning Jet Drawing Ratio (%)'][17 - 5 - 1])!r} (prints as -55.7).")
print('Not from this stream: Nos. 1-5 and 46-48 (64 cells).')
print(f'\n{ok} of {n} claimed Table 1 cells reproduced at the printed precision.')
sys.exit(0 if ok == n else 1)
