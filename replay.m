% Regenerate Table 1 of Xiao, Hao & Ding (2015), Materials 8:117-136, in MATLAB or GNU Octave.
% MATLAB's default stream (Mersenne Twister, seed 5489). Octave reproduces it only after
% loading that state from mt19937_seed5489_state.txt.

if exist('OCTAVE_VERSION', 'builtin')
  rand('state', load('mt19937_seed5489_state.txt'));
else
  rng('default');
end

rand(42, 8);            % draws 0-335: no published value reproduced from them
U = rand(42, 8);        % draws 336-671

G = zeros(42, 8);
G(:, 1) = 6 + 6 * U(:, 1);          % Viscosity Average Molecular Weight (10^4), 1 decimal
G(:, 2) = 77 + 22 * U(:, 2);        % Conversion Ratio (%), 1 decimal
G(:, 3) = 17 + 6 * U(:, 3);         % Solid Content (%), 1 decimal
G(:, 4) = -50 - 20 * U(:, 4);       % Spinning Jet Drawing Ratio (%), 1 decimal
G(:, 5) = floor(13 + 7 * U(:, 5));  % Coagulating Bath Temperature (deg C), integer
G(:, 6) = 5 + 2 * U(:, 6);          % Total Drawing Ratio, 2 decimals
G(:, 7) = 3 + 2 * U(:, 7);          % Strength (CN/d), 2 decimals
G(:, 8) = 12 + 6 * U(:, 8);         % Structure Parameter, 2 decimals
dec = [1 1 1 1 0 2 2 2];

% Table 1 as published: Nos. 6-45 (matrix rows 1-40), then Nos. 49-50 (matrix rows 41-42)
no = [6:45, 49, 50]';
P = [8.2 85.5 21.7 -59.5 15 5.49 4.58 16.61; 7.2 89.8 19.5 -53.1 13 5.88 3.64 15.49; 8.9 82.5 17.5 -56.8 19 6.38 4.07 17.57; 8.0 83.4 18.6 -62.1 17 5.72 3.18 15.48; 11.7 90.6 17.9 -53.8 16 6.47 3.22 12.10; 11.5 82.8 18.7 -64.8 17 5.79 3.27 12.73; 6.3 95.1 19.6 -54.9 16 6.37 4.36 17.18; 10.4 98.6 20.2 -68.3 17 6.41 3.99 14.91; 7.6 93.1 19.7 -55.4 16 5.88 3.38 17.07; 8.5 84.6 22.3 -65.3 18 5.04 3.99 13.26; 9.3 89.8 20.1 -53.8 16 5.66 3.30 15.31; 11.7 79.4 22.7 -55.8 19 5.85 3.11 15.78; 8.5 96.9 20.8 -51.8 14 5.54 4.70 12.19; 11.9 96.4 22.7 -61.5 13 5.39 4.12 15.69; 7.8 95.0 18.4 -63.7 13 6.64 4.86 14.17; 10.2 82.7 21.1 -60.9 13 5.86 4.39 12.30; 10.0 90.1 18.7 -58.5 15 6.78 4.17 14.94; 9.2 77.5 21.0 -62.9 16 5.78 4.63 13.16; 10.2 86.4 21.2 -63.0 15 6.54 4.76 12.74; 10.0 83.9 17.4 -63.6 18 5.79 4.98 13.23; 7.1 80.6 18.5 -62.7 17 6.62 3.00 12.88; 6.8 80.9 18.3 -68.9 18 6.51 4.73 13.13; 12.0 86.3 21.0 -54.2 19 5.75 4.23 12.26; 7.0 79.1 22.1 -64.2 19 5.43 4.98 15.81; 6.2 90.2 19.1 -54.7 14 6.58 4.06 13.69; 9.4 87.4 21.7 -52.4 13 6.90 3.96 15.23; 11.3 92.3 21.1 -62.1 17 5.66 4.60 16.17; 10.0 92.4 17.0 -59.0 13 6.34 3.46 14.99; 7.1 91.0 20.6 -59.2 16 5.88 4.00 15.21; 8.2 77.7 19.3 -63.2 16 6.67 4.80 14.67; 8.8 78.5 22.5 -65.4 19 6.54 4.15 12.74; 11.9 84.0 17.0 -57.0 16 5.33 4.69 14.94; 6.9 88.7 19.8 -63.2 15 6.72 4.48 17.12; 11.1 91.4 19.5 -58.3 17 6.98 4.17 17.24; 9.9 86.0 19.8 -66.8 18 6.03 3.49 13.62; 8.3 95.0 21.6 -66.7 16 6.77 4.33 13.25; 7.1 92.8 18.9 -55.1 15 6.18 3.17 15.39; 8.6 98.3 21.7 -62.3 14 5.31 4.25 15.84; 8.9 88.7 19.8 -61.6 17 5.40 4.32 14.50; 6.7 84.2 17.2 -60.8 14 5.81 4.46 13.24; 9.5 79.3 18.1 -67.4 13 6.50 4.78 17.69; 7.4 90.4 21.3 -55.3 18 6.65 4.96 12.49];

ok = true(42, 8);
for j = 1:8
  if j == 5
    ok(:, j) = P(:, j) == G(:, j);
  else
    ok(:, j) = abs(P(:, j) - G(:, j)) <= 0.5 * 10^(-dec(j)) * (1 + 1e-9);
  end
end
claimed = true(42, 8);
claimed(no == 17, 4) = false;   % No. 17, Spinning Jet Drawing Ratio: see README, 'Not explained'
bad = find(claimed & ~ok);
for k = bad'
  [i, j] = ind2sub([42, 8], k);
  fprintf('MISMATCH No. %d, column %d: published %g, generated %.6f\n', no(i), j, P(i, j), G(i, j));
end
fprintf('No. 17 spinning jet drawing ratio (not claimed): published %.1f, generated %.6f\n', P(no == 17, 4), G(no == 17, 4));
fprintf('%d of %d claimed Table 1 cells reproduced in MATLAB/Octave.\n', nnz(claimed & ok), nnz(claimed));
if ~isempty(bad)
  exit(1);
end
