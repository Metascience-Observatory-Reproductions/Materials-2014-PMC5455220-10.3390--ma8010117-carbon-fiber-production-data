# Reproducing data in "The Bi-Directional Prediction of Carbon Fiber Production Using a Combination of Improved Particle Swarm Optimization and Support Vector Machine" with a random number generator

**Summary**

- 42 of the 50 rows of Table 1, Nos. 6–45 and 49–50, equal MATLAB's default random stream
  (Mersenne Twister, seed 5489). That is 335 of their 336 cells, in all eight measured columns,
  at the printed precision.
- The recipe is one 42 × 8 matrix of uniform draws, `rand(42, 8)`, drawn straight after another
  `rand(42, 8)`. Each column is scaled to a round range, for example `77 + 22*rand` for the
  conversion ratio, and printed to the table's decimals.
- The paper calls Table 1 "Experimental data of carbon fiber in the productive process" and
  uses it to train and test its prediction model. It does not say that any values were
  simulated.
- The 8 other rows (Nos. 1–5 and 46–48) are not reproduced. No. 46 has two values outside the
  generator's ranges. One reproduced-row cell (No. 17, spinning jet drawing ratio) is printed
  one unit above the recipe's value.

## Paper

Chuncai Xiao, Kuangrong Hao, Yongsheng Ding. "The Bi-Directional Prediction of Carbon Fiber
Production Using a Combination of Improved Particle Swarm Optimization and Support Vector
Machine." *Materials* 2015, 8(1), 117–136 (published online 30 December 2014).
[doi:10.3390/ma8010117](https://doi.org/10.3390/ma8010117) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC5455220).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Table

Table 1, "Experimental data of carbon fiber in the productive process.", has 50 numbered rows
and eight columns: six production parameters and two fiber properties. Its footnote reads "Note: sample data sources
come from reference [9]." Reference 9 is Chen J.J., Ding Y.S., Hao K.R., "The bidirectional
optimization of carbon fiber production by neural network with a GA-IPSO hybrid algorithm",
*Math. Probl. Eng.* 2013, which shares two authors with this paper.

What the paper says about the values (Section 4.1, "The Preprocessing of Sample Data"):

- "In order to examine the performance of the new prediction model, we used the data organized
  from experiments in Table 1 [9]."
- "In Table 1, the values for the first six columns indicate different parameters, and the
  values for the last two columns indicate different property indices."
- "we obtained training sets from the first 45 rows of samples and test sets from the last five
  rows of samples."

The abstract says "The results from a set of the experimental data show that the proposed model
can outperform" the comparison methods. Section 4 is titled "Simulation and Discussion"; in
context "simulation" refers to running the prediction model, not to the Table 1 data. The
article has no data availability statement and no supplementary files. The Author Contributions read "Performed the experiments: Chuncai Xiao."

## Finding

These lines, run in a fresh MATLAB session, print Table 1's Nos. 6–45 and 49–50:

```matlab
rng('default')                 % MATLAB's startup state: Mersenne Twister, seed 5489
rand(42, 8);                   % 336 earlier draws (no published value comes from them)
U = rand(42, 8);
T = [6 + 6*U(:,1), ...         % Viscosity Average Molecular Weight (10^4), 1 decimal
     77 + 22*U(:,2), ...       % Conversion Ratio (%), 1 decimal
     17 + 6*U(:,3), ...        % Solid Content (%), 1 decimal
     -50 - 20*U(:,4), ...      % Spinning Jet Drawing Ratio (%), 1 decimal
     floor(13 + 7*U(:,5)), ... % Coagulating Bath Temperature (deg C), integer
     5 + 2*U(:,6), ...         % Total Drawing Ratio, 2 decimals
     3 + 2*U(:,7), ...         % Strength (CN/d), 2 decimals
     12 + 6*U(:,8)];           % Structure Parameter, 2 decimals
% rows 1-40 of T are Table 1 Nos. 6-45; rows 41-42 are Nos. 49-50
```

- **Ranges.** Every column is uniform on a round interval: 6–12, 77–99, 17–23, −50 to −70,
  the integers 13–19, 5–7, 3–5 and 12–18.
- **One matrix.** The eight columns are consecutive blocks of 42 draws (draws 336–671), as
  MATLAB fills a matrix column by column. The screen found seven columns separately; the
  integer temperature column was found here, at draws 504–545.
- **Row order.** Matrix rows 1–40 are Nos. 6–45 in order, and rows 41–42 are Nos. 49–50. The
  reproduced rows are 40 of the 45 training rows and 2 of the 5 test rows.
- **No derived columns.** Every column is a direct draw.
- The paper does not say that any values in Table 1 were simulated or generated.

`python replay.py` regenerates the matrix with NumPy, compares every cell and writes
`compare.csv`. It ends with:

```
335 of 335 claimed Table 1 cells reproduced at the printed precision.
```

`octave --no-gui --quiet replay.m` runs the same recipe and prints
`335 of 335 claimed Table 1 cells reproduced in MATLAB/Octave.` The one unclaimed cell
(No. 17, see *Not explained*) is printed by both scripts and kept in `compare.csv`.

## Published vs generated values

Selected rows of Table 1: the first and last rows of the block, the two test-set rows and
No. 17. "Generated" is the recipe's output rounded as printed (floored for the temperature).
`compare.csv` has every cell of all 50 rows, unrounded, with the differences.

<table>
  <thead>
    <tr>
      <th rowspan="2">No.</th>
      <th colspan="2">Viscosity Average Molecular Weight (10<sup>4</sup>)</th>
      <th colspan="2">Conversion Ratio (%)</th>
      <th colspan="2">Solid Content (%)</th>
      <th colspan="2">Spinning Jet Drawing Ratio (%)</th>
    </tr>
    <tr>
      <th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th>
    </tr>
  </thead>
  <tbody>
    <tr><td align="center">6</td><td align="right">8.2</td><td align="right">8.2</td><td align="right">85.5</td><td align="right">85.5</td><td align="right">21.7</td><td align="right">21.7</td><td align="right">−59.5</td><td align="right">−59.5</td></tr>
    <tr><td align="center">8</td><td align="right">8.9</td><td align="right">8.9</td><td align="right">82.5</td><td align="right">82.5</td><td align="right">17.5</td><td align="right">17.5</td><td align="right">−56.8</td><td align="right">−56.8</td></tr>
    <tr><td align="center">17</td><td align="right">11.7</td><td align="right">11.7</td><td align="right">79.4</td><td align="right">79.4</td><td align="right">22.7</td><td align="right">22.7</td><td align="right">−55.8</td><td align="right">−55.7</td></tr>
    <tr><td align="center">45</td><td align="right">6.7</td><td align="right">6.7</td><td align="right">84.2</td><td align="right">84.2</td><td align="right">17.2</td><td align="right">17.2</td><td align="right">−60.8</td><td align="right">−60.8</td></tr>
    <tr><td align="center">49</td><td align="right">9.5</td><td align="right">9.5</td><td align="right">79.3</td><td align="right">79.3</td><td align="right">18.1</td><td align="right">18.1</td><td align="right">−67.4</td><td align="right">−67.4</td></tr>
    <tr><td align="center">50</td><td align="right">7.4</td><td align="right">7.4</td><td align="right">90.4</td><td align="right">90.4</td><td align="right">21.3</td><td align="right">21.3</td><td align="right">−55.3</td><td align="right">−55.3</td></tr>
  </tbody>
</table>

<table>
  <thead>
    <tr>
      <th rowspan="2">No.</th>
      <th colspan="2">Coagulating Bath Temperature (°C)</th>
      <th colspan="2">Total Drawing Ratio</th>
      <th colspan="2">Strength (CN/d)</th>
      <th colspan="2">Structure Parameter</th>
    </tr>
    <tr>
      <th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th>
    </tr>
  </thead>
  <tbody>
    <tr><td align="center">6</td><td align="right">15</td><td align="right">15</td><td align="right">5.49</td><td align="right">5.49</td><td align="right">4.58</td><td align="right">4.58</td><td align="right">16.61</td><td align="right">16.61</td></tr>
    <tr><td align="center">8</td><td align="right">19</td><td align="right">19</td><td align="right">6.38</td><td align="right">6.38</td><td align="right">4.07</td><td align="right">4.07</td><td align="right">17.57</td><td align="right">17.57</td></tr>
    <tr><td align="center">17</td><td align="right">19</td><td align="right">19</td><td align="right">5.85</td><td align="right">5.85</td><td align="right">3.11</td><td align="right">3.11</td><td align="right">15.78</td><td align="right">15.78</td></tr>
    <tr><td align="center">45</td><td align="right">14</td><td align="right">14</td><td align="right">5.81</td><td align="right">5.81</td><td align="right">4.46</td><td align="right">4.46</td><td align="right">13.24</td><td align="right">13.24</td></tr>
    <tr><td align="center">49</td><td align="right">13</td><td align="right">13</td><td align="right">6.50</td><td align="right">6.50</td><td align="right">4.78</td><td align="right">4.78</td><td align="right">17.69</td><td align="right">17.69</td></tr>
    <tr><td align="center">50</td><td align="right">18</td><td align="right">18</td><td align="right">6.65</td><td align="right">6.65</td><td align="right">4.96</td><td align="right">4.96</td><td align="right">12.49</td><td align="right">12.49</td></tr>
  </tbody>
</table>

## Supporting observations (`python checks.py`)

1. **Ranges.** Of the 64 cells in the 8 other rows, 2 fall outside the recipe's ranges, both
   in No. 46: a spinning jet drawing ratio of −74.6 and a temperature of 12.
2. **No. 17's spinning jet drawing ratio.** `-50 - 20*u` gives −55.74996, 3.7e-05 from the
   rounding boundary, so it prints as −55.7; the table has −55.8. A scale a little different from
   20 (for example `-50 - 20.001*u`, or any scale from 20.00013 to 20.00165) reproduces all 42
   cells of the column.
3. **The 8 other rows are not elsewhere in the stream.** Shifting all eight column blocks
   together by any amount from −336 to 19,000 draws, the column recipes reproduce at most 4 of
   the 8 cells of any of Nos. 1–5 and 46–48; Nos. 49 and 50 match 8 of 8 at shifts 40 and 41. An
   `rngdetect` screen of these 8 rows (`screen/`) found no hit in any indexed stream.
4. **Parameters and properties.** The paper predicts the two properties from the six
   parameters, and the reverse. In the 42 reproduced rows, independent draws, a linear fit on
   the six parameters explains 11.7% of the variance of strength and 4.4% of the structure
   parameter; the largest |r| between a parameter and a property is 0.269.
5. **The paper's error statistics are internally consistent.** In Table 2 each "Mean" is the
   average of rows 1 and 2 to within the last printed digit, and the percentage decreases in
   Section 4.3 (for example 55.59%, 13.64% and 10.09% for MAE) follow from the Table 2 means.
   These are prediction errors and cannot be recomputed from Table 1 alone.

## Not explained

- **Nos. 1–5 and 46–48 (64 cells).** No indexed generator and seed reproduces them (observation
  3). They may be measured values, for example from reference 9, or values from a source this
  screen does not index.
- **No. 17, Spinning Jet Drawing Ratio (%).** Printed −55.8; the recipe gives −55.74996
  (observation 2). It may be a slightly different scale, a different rounding path, or an edit.
- **The first 336 draws.** A 42 × 8 matrix of draws precedes the published one. No Table 1
  value comes from it, and the screen found no match in Tables 2 and 3. It may have been used
  for something not printed in the paper.
- **Reference 9.** The footnote attributes the data to Chen, Ding & Hao (2013). That article could not be
  fetched here (the publisher site refused automated access), so whether its data table contains these 50 rows is unknown.

## Open checks

- Compare Table 1 with the data table of reference 9 (Chen J.J., Ding Y.S., Hao K.R.,
  *Math. Probl. Eng.* 2013, [doi:10.1155/2013/768756](https://doi.org/10.1155/2013/768756)),
  which is open access and shares authors Ding and Hao. If it prints the same rows, the
  generator match predates this paper.

## Technical notes

- `np.random.RandomState(5489).random_sample()` returns the same doubles as MATLAB's `rand`
  after `rng('default')`. MATLAB fills `rand(42, 8)` column by column, so matrix entry
  (i, j) of the second call is draw 336 + 42·(j − 1) + (i − 1), counting from 0.
- GNU Octave seeds its Mersenne Twister differently; `replay.m` loads MATLAB's starting state
  from `mt19937_seed5489_state.txt` (624 words of `RandomState(5489).get_state()[1]`, then `1`).
- Whether the temperature came from `floor(13 + 7*rand)` or MATLAB's `randi([13 19])` was not
  checked in MATLAB.
  such as −63.0, as integers, and fits the spinning jet column as `-50.01 - 19.98*u`. At one
  decimal that map gives −62.9 for No. 25, printed −63.0, while `-50 - 20*u` gives −63.0. The
  scripts in this repository compare every cell at the precision the table prints.

## Status

- Found with `rngdetect` version 0.1.0 (Europe PMC table screen, 2026-11-08).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why
  the values entered the paper.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | Table 1, column 'Conversion Ratio (%)' | `np.random.seed(5489)`, then `77 + 22 * np.random.random_sample(418)` | `rng('default')`, then `77 + 22 * rand(418, 1)` | 378–417 | 40 of 40 |
| F1B2 | Table 1, column 'Spinning Jet Drawing Ratio (%)' | `np.random.seed(5489)`, then `-50.01 + -19.98 * np.random.random_sample(502)` | `rng('default')`, then `-50.01 + -19.98 * rand(502, 1)` | 462–501 | 40 of 40 |
| F1B3 | Table 1, column 'Total Drawing Ratio' | `np.random.seed(5489)`, then `5 + 2 * np.random.random_sample(586)` | `rng('default')`, then `5 + 2 * rand(586, 1)` | 546–585 | 40 of 40 |
| F1B4 | Table 1, column 'Strength (CN/d)' | `np.random.seed(5489)`, then `3 + 2 * np.random.random_sample(628)` | `rng('default')`, then `3 + 2 * rand(628, 1)` | 588–627 | 40 of 40 |
| F1B5 | Table 1, column 'Structure Parameter' | `np.random.seed(5489)`, then `12 + 6 * np.random.random_sample(670)` | `rng('default')`, then `12 + 6 * rand(670, 1)` | 630–669 | 40 of 40 |
| F1B6 | Table 1, column 'Viscosity Average Molecular Weight (104)' | `np.random.seed(5489)`, then `6 + 6 * np.random.random_sample(376)` | `rng('default')`, then `6 + 6 * rand(376, 1)` | 336–375 | 40 of 40 |
| F1B7 | Table 1, column 'Solid Content (%)' | `np.random.seed(5489)`, then `17 + 6 * np.random.random_sample(460)` | `rng('default')`, then `17 + 6 * rand(460, 1)` | 420–459 | 40 of 40 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **MATLAB.** `rng(seed); rand` gives the same stream as NumPy's `RandomState(seed).random_sample`;
  `rng('default')` is seed 5489. `replay.m` runs in MATLAB and in GNU Octave (Octave loads the
  MT19937 state file).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | this write-up |
| `carbon_fiber_table1.csv` | Table 1 as published, all 50 rows, from the article's JATS XML (checked against the PDF) |
| `replay.py` | regenerates Table 1 Nos. 6–45 and 49–50 with NumPy and compares every cell; writes `compare.csv` |
| `replay.m` | the same recipe in MATLAB / GNU Octave |
| `mt19937_seed5489_state.txt` | MATLAB's default generator state, for Octave |
| `compare.csv` | every cell: published, generated (unrounded) and difference |
| `checks.py` | ranges, No. 17, search for the other rows, parameter–property fits, Table 2 arithmetic |
| `screen/` | the `rngdetect` screen of Nos. 1–5 and 46–48 (input CSV and output) |
| `requirements.txt` | `numpy` |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, `replay.m` (MATLAB/Octave), and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
octave --no-gui --quiet replay.m
cd rngdetect_replay_kit && python replay.py && octave --no-gui --quiet replay.m
```

**Funding stated** (Acknowledgments). "This work was supported in part by the Key Project of the National Nature Science Foundation of China (No. 61134009), the National Nature Science Foundation of China (No. 61473077, 61473078), Cooperative research funds of the National Natural Science Funds Overseas and Hong Kong and Macao scholars (No. 61428302), Program for Changjiang Scholars from the Ministry of Education, Specialized Research Fund for Shanghai Leading Talents, Project of the Shanghai Committee of Science and Technology (No. 13JC1407500, 11JC1400200), and Innovation Program of Shanghai Municipal Education Commission (No. 14ZZ067)."
