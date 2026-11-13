"""Consistency checks for Table 1 of Xiao, Hao & Ding (2015), Materials 8:117-136.

Run after (or without) replay.py. NumPy only. Prints numbered observations used in README.md.
"""

import csv
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / 'carbon_fiber_table1.csv', encoding='utf-8')))
cols = list(rows[0])[1:]
no = np.array([int(r['No.']) for r in rows])
T = np.array([[float(r[c]) for c in cols] for r in rows])
STREAM_NOS = list(range(6, 46)) + [49, 50]
OTHER_NOS = [1, 2, 3, 4, 5, 46, 47, 48]
s_idx = [list(no).index(k) for k in STREAM_NOS]
o_idx = [list(no).index(k) for k in OTHER_NOS]

# generator ranges of the recipe in replay.py: value = a + b*u, u in [0, 1)
A = [6, 77, 17, -50, 13, 5, 3, 12]
B = [6, 22, 6, -20, 7, 2, 2, 6]
DEC = [1, 1, 1, 1, 0, 2, 2, 2]
lo = [min(a, a + b) for a, b in zip(A, B)]
hi = [max(a, a + b) for a, b in zip(A, B)]

u = np.random.RandomState(5489).random_sample(20000)   # MATLAB rng('default'); rand(20000, 1)

print('1. Ranges. Generator range of each column, the range of the 42 reproduced rows, and the')
print('   range of the 8 other rows (Nos. 1-5, 46-48):')
for j, c in enumerate(cols):
    rng_txt = f'[{lo[j]:g}, {hi[j]:g})' if DEC[j] else f'{{{lo[j]:g}..{hi[j] - 1:g}}}'
    s, o = T[s_idx, j], T[o_idx, j]
    print(f'   {c:45s} generator {rng_txt:14s} reproduced rows {s.min():g} to {s.max():g};'
          f' other rows {o.min():g} to {o.max():g}')
outside = [(int(no[i]), cols[j], T[i, j]) for i in o_idx for j in range(8)
           if not (lo[j] - 0.5 * 10 ** -DEC[j] <= T[i, j] <= hi[j] + 0.5 * 10 ** -DEC[j]
                   if DEC[j] else lo[j] <= T[i, j] < hi[j])]
print(f'   Cells of the 8 other rows outside the generator range: {len(outside)}: ' +
      '; '.join(f'No. {k}, {c} = {v:g}' for k, c, v in outside))

print('\n2. No. 17, Spinning Jet Drawing Ratio (%). Published -55.8.')
g17 = float(-50 - 20 * u[462 + 17 - 6])
print(f'   -50 - 20*u gives {g17!r}, {abs(g17 + 55.75):.1e} from the rounding boundary -55.75,')
print('   so it prints as -55.7. Other maps tried on all 42 rows of this column:')
pos = np.r_[462:462 + 40, 462 + 40, 462 + 41]
pub = T[s_idx, 3]
for a, b in [(-50, -20), (-50, -20.001), (-50.001, -20), (-50.02, -19.97), (-50.01, -19.98)]:
    k = int(np.sum(np.abs(pub - (a + b * u[pos])) <= 0.05 * (1 + 1e-9)))
    print(f'   value = {a:g} + ({b:g})*u: {k} of 42 reproduced at one decimal')
bs = np.arange(-20.01, -19.99, 1e-6)
okb = [b for b in bs if np.all(np.abs(pub - (-50 + b * u[pos])) <= 0.05 * (1 + 1e-9))]
print(f'   With a = -50, every scale b from {min(okb):.5f} to {max(okb):.5f} reproduces all 42.')


def printed(j, x):
    return np.floor(13 + 7 * x) if j == 4 else np.round(A[j] + B[j] * x, DEC[j])


print('\n3. Nos. 1-5 and 46-48 are not further along or earlier in the same stream. For each row,')
print('   the largest number of its 8 cells that the column recipes reproduce from draws at one')
print('   common shift (draw = 336 + 42*(column - 1) + shift, shift from -336 to 19000):')
G = [printed(j, u) for j in range(8)]
for k in OTHER_NOS:
    i = list(no).index(k)
    best = (0, None)
    for shift in range(-336, 19000):
        n = sum(abs(G[j][336 + 42 * j + shift] - T[i, j]) < 1e-9 for j in range(8))
        if n > best[0]:
            best = (n, shift)
    print(f'   No. {k}: at most {best[0]} of 8 (shift {best[1]})')
for k, shift in [(49, 40), (50, 41)]:
    i = list(no).index(k)
    n = sum(abs(G[j][336 + 42 * j + shift] - T[i, j]) < 1e-9 for j in range(8))
    print(f'   for comparison No. {k}: {n} of 8 at shift {shift} (matrix row {shift + 1})')
print('   The saved rngdetect screen of these 8 rows (screen/) found no hit in any indexed stream.')

print('\n4. Training and test sets. The paper: "we obtained training sets from the first 45 rows of')
print('   samples and test sets from the last five rows of samples".')
print(f'   Reproduced rows in the training set (Nos. 1-45): {sum(k <= 45 for k in STREAM_NOS)} of 45;'
      f' in the test set (Nos. 46-50): {sum(k > 45 for k in STREAM_NOS)} of 5.')

print('\n5. Parameters and properties. In Table 1 "the values for the first six columns indicate')
print('   different parameters, and the values for the last two columns indicate different property')
print('   indices". Pearson correlations of each parameter with Strength and Structure Parameter:')
for label, idx in [('42 reproduced rows', s_idx), ('all 50 rows', list(range(50)))]:
    R = np.corrcoef(T[idx].T)
    r = R[:6, 6:]
    print(f'   {label}: |r| from {np.abs(r).min():.3f} to {np.abs(r).max():.3f}; '
          f'Strength vs Structure r = {R[6, 7]:.3f}')
    # least-squares fit of each property on the six parameters
    X = np.c_[np.ones(len(idx)), T[idx][:, :6]]
    for j in (6, 7):
        y = T[idx, j]
        beta, *_ = np.linalg.lstsq(X, y, rcond=None)
        r2 = 1 - np.sum((y - X @ beta) ** 2) / np.sum((y - y.mean()) ** 2)
        print(f'     linear R^2 of {cols[j]} on the six parameters: {r2:.3f}')

print('\n6. The paper\'s own error statistics (Table 2 and Section 4.3), recomputed from Table 2.')
t2 = {'MAE': [(1.1950, 3.6827, 2.4389), (0.4818, 2.0262, 1.2540), (0.4258, 1.9833, 1.2045),
              (0.3839, 1.7821, 1.0830)],
      'MRE': [(28.63, 27.96, 28.30), (10.65, 14.61, 12.63), (9.39, 14.01, 11.70), (8.71, 12.41, 10.56)],
      'RMSE': [(1.4843, 4.5364, 3.0104), (0.5841, 2.2637, 1.4239), (0.5157, 2.1177, 1.3167),
               (0.4076, 1.9649, 1.1863)],
      'TIC': [(0.1675, 0.1452, 0.1563), (0.0690, 0.0766, 0.0728), (0.0609, 0.0727, 0.0668),
              (0.0481, 0.0679, 0.0580)]}
said = {'MAE': (55.59, 13.64, 10.09), 'MRE': (62.69, 16.39, 9.74), 'RMSE': (60.59, 16.69, 9.90),
        'TIC': (62.89, 20.33, 13.17)}
for m, v in t2.items():
    dp = 2 if m == 'MRE' else 4
    means = ', '.join(f'{(x + y) / 2:.5f} (printed {z:.{dp}f})' for x, y, z in v)
    prop = v[3][2]
    dec = ', '.join(f'{100 * (o[2] - prop) / o[2]:.2f}%' for o in v[:3])
    print(f'   {m}: means of rows 1 and 2: {means}')
    print(f'        decrease of the proposed method vs RNN, PSO-RNN, GA-IPSO-RNN: {dec}'
          f' (text: {", ".join(f"{x:.2f}%" for x in said[m])})')
print('   These statistics are prediction errors; they cannot be recomputed from Table 1 alone.')
