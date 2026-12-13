# Changing the kernel in Friedman's regulator identity (floating-point feasibility experiment)

2026-12-05. Not a proof: everything here is float64 (contour integrals by the trapezoid rule on the saddle line),
plus an LP over the kernel. The point is only whether a different kernel can give a smaller GS bound.

## Identity

For psi entire with psi(s) = psi(1-s) and moderate vertical growth, phi(s) = (2s-1) psi(s):

    R * psi(1) = 4 * sum_{a principal} g^psi(N a^2 / D),
    g^psi(x) = 2^{-n} (1/2 pi i) int_{(c)} (pi^n x)^{-z} (4z-1) psi(2z) Gamma(z)^n dz,   c > 0.

(Here s = 2z, u = s - 1/2; psi = 1 is Friedman / GS's g_n.) Derivation: the residues of Lambda(s) phi(s) at s = 1, 0
are 2^{n-1} R phi(1) and -2^{n-1} R phi(0) = +2^{n-1} R phi(1), and the integral over Re s = 1-c is minus the one
over Re s = c. Checked numerically: `identity_check.py` (k_5, k_7, psi = 2.68 - 10.66 u^2 + 15.73 u^4):
4 sum_all g^psi = psi(1) hR to 10 digits.

Lower bound: R >= 4 (G_M^psi - neg^psi) / psi(1), with G_M^psi the Mellin integral against the Euler product of M
(as in gsk.py, times psi(2z)) and neg^psi = zeta_K(2 sigma) * sup_{N >= Y0} (-g^psi(N^2/D))_+ N^{2 sigma}
(sup over a grid in log10 N, step 1/2048 for k_31, k_47, plus a curvature correction for dips between grid points).

## Files

- `kern.py`: fields (k_p from a span_primes file; "all prime ideals of norm < Y principal" fields for k_53, k_{5^3},
  Q(zeta_1024)^+), kernel values g^psi(N^2/D) and G_M^psi (float, saddle-point contour).
- `fam.py`: basis of psi's (u^{2k}, cos(lam u), cosh(lam u), sinc^2(lam u)), sign profile, neg bound, h bound.
- `lp.py`: LP over psi in a finite basis (maximize G - zeta_K(2 sigma) t, psi(1) = 1, -g^psi N^{2 sigma} <= t on the
  grid N >= Y0, plus the "lower envelope" rows K_i - (K_{i+1} - 2K_i + K_{i-1})/8).
- `polyopt.py FIELD degs`: polynomial psi (degree 2D in u), LP on a 1/512 grid, check on a 1/2048 grid.
- `run_families.py p`: single-parameter families. `identity_check.py`, `directsum_check.py`: normalization and
  Mellin-vs-direct-sum consistency (toy monoid, 1e-7).
- Outputs: `out_poly_k31.txt`, `out_poly_k47.txt`, `out_est_*.txt`.

## Results: k_31, k_47 (actual certificates)

Baseline (psi = 1) in this float pipeline: k_31 h < 444.9 (gsk: 445.16), k_47 h < 1.4499e5 (gsk: 146,460)
(G_M agrees with gsk to 10 digits; the neg term differs slightly because sigma = 0.52 is allowed here).

Single-parameter families (k_31, `run_families.py 31`):
- cosh(lam u) (positive type): worse for every lam (lam = 1: 478, lam = 4: 883), as predicted.
- cos(lam u): best lam = 0.75, h < 425.8 (4% better); lam >= 1.25: negative lobes at N ~ 10^{32..42}
  (where ideals are dense) make the bound useless.
- sinc^2(lam u): best lam = 1.5, h < 397 (11% better); lam >= 2 useless for the same reason.

Polynomial psi(u) = sum a_k u^{2k} (LP optimum, verified on the 1/2048 grid):

| field | deg 0 | deg 4 | deg 8 | deg 12 | deg 16 |
|---|---|---|---|---|---|
| k_31 | 444.9 | 251.4 | 187.9 | 159.1 | 144.3 |
| k_47 | 144,988 | 62,698 | 38,477 | 28,059 | 22,679 |

(k_47 with the full mixed basis cos/cosh/sinc^2/poly on the coarse 1/64 grid: about 28,000; the coefficients are
+-10^4 with heavy cancellation, not trustworthy beyond "about the same as degree-12 polynomials".)

Best quartic for k_47: psi = 3.845 - 19.20 u^2 + 31.29 u^4 (psi(1) = 1, psi at the M-saddle s = 0.81 is 2.29).
Degree 8: psi = 8.619 - 72.54 u^2 + 267.5 u^4 - 514.7 u^6 + 470.5 u^8.

Mechanism. G_M^psi / psi(1) is about psi(s_M)/psi(1) times G_M, where s_M = 2c_M ~ 0.81 is the saddle of the M-integral,
while the identity is normalized at s = 1. A psi which is small at s = 1 but large at s = 0.81 wins, as long as the
kernel does not acquire negative values beyond Y0 where ideals are dense. On the critical line psi(1/2+it) =
3.845 + 19.20 t^2 + 31.29 t^4 > 0 ("sharpening"). The main negative lobe does not move: g^psi < 0 for N < 10^{22.95}
(k_47; baseline 10^{22.90}), > 0 beyond on the check grid. For k_31 (deg >= 4) the LP optimum has extra double zeros
(tangential near-zeros, width ~0.004 decades) at N ~ 10^{27.5} (deg 4), 10^{26.3}, 10^{30.5} (deg 8), ...; for k_47
the same tangencies (10^{49.05} at deg 4, 10^{47.25}, 10^{52.74} at deg 8) are positive on the 1/2048 grid.
The neg term stays at 1-2% of G (k_31) and ~0.5-0.7% (k_47).
The gain increases with the degree but slowly (roughly another factor 1.3 for each +4 in degree).

## Estimates (all prime ideals of norm < Y assumed principal), see out_est_*.txt

M = all prime ideals of norm < Y (any residue degree), inert q < 2000, the ramified prime; Y0 = next prime-ideal norm >= Y.
"G-only" = hR / (4 G_M / psi(1)) ignoring the negative term (this is what the quoted baselines 10^{11.55}, 10^{9.71},
10^{9.35} are: reproduced to 4 digits). "B" includes the neg bound. LP grid 1/128, check grid 1/512.

| field, Y | baseline G-only | baseline B | best psi B (degree) |
|---|---|---|---|
| k_{5^3}, 1e7 | 10^{11.554} | 10^{11.554} (neg/G = 2e-9) | 10^{10.83} (deg 4, coefficient at the box limit 100) |
| k_{5^3}, 1e8 | 10^{9.706} | 10^{9.706} | 10^{9.055} (deg 4, box limit) |
| k_53, 1e6 | 10^{9.349} | none: neg = 2.76 G_M (lobe [1e6, 10^{28.65}]) | 10^{9.889} (deg 4), 10^{9.909} (deg 2: psi = 0.058 + 3.77 u^2) |
| Q(zeta_1024)^+, 1e6 | 10^{39.87} | none: neg = 1.14 G_M | (LP not finished) |
| Q(zeta_1024)^+, 1e7 | 10^{33.69} | 10^{33.69} (neg/G = 8e-7) | (LP not finished) |
| Q(zeta_1024)^+, 1e8 | 10^{28.88} | 10^{28.88} (neg/G = 1e-11) | (LP not finished) |

- k_{5^3}: the LP with larger boxes (1e4, 1e6) and degree 8 gave kernels that fail on the finer check grid (dips
  between LP grid points at very large N, where N^{2 sigma} ~ 10^{200}); the deg-4 box-100 kernel
  psi = 9.12 - 57.49 u^2 + 100 u^4 is clean (negative only for N < 10^{18.575}, baseline 10^{18.556}). A finer LP grid
  should give more (factor 5.3 at deg 4 is box-limited).
- k_53, Y = 1e6: the psi = 1 bound fails rigorously (the quoted 10^{9.35} ignores neg); here the LP goes the other way:
  psi(s_M)/psi(1) ~ 0.29 < 1 (G/psi(1) = 0.28 G_M), which shrinks the negative lobe by a much larger factor
  (neg/psi(1) = 0.005 G_M) and gives a genuine 10^{9.89}. (deg-4 optimum has negative top coefficient: g^psi < 0 for N > 10^{75}.)
- Q(zeta_1024)^+ = k_{2^8} (degree 256, log10 D = 693.27, sqrt D = 10^{346.6}, log10 hR = 269.03, c_M = 0.33-0.38):
  the zero of g_256(N^2/D) is at N = 10^{48.82} (x = N^2/D = 10^{-595.6}); g < 0 below, > 0 above (checked to
  N = 10^{448}). Pickle naming: poly_5p3_* are k_{5^3}, poly_53_1e6 is k_53, poly_2p8_1e6 is Q(zeta_1024)^+.

## What a rigorous version needs

1. G_M^psi in Arb: gsk.G_M times psi(2z); tail bound gets the factor max |psi| ~ |t|^{2D}. Easy.
2. Kernel enclosures on the negative region: g_residue with (4z-1) replaced by (4z-1) psi(2z) in the residue at 0
   (power series), remainder on Re z = -1/2 with |psi(-1+2it)| <= polynomial in |t|. Easy.
3. Positivity beyond N1 (analogue of GS Theorem A.1): for the LP optima this is the hard part, because the LP makes
   double zeros (tangencies) at large N. One should re-solve the LP with a positive margin (K >= eps * |baseline| on
   [N1, oo)), then certify positivity on a finite range by interval evaluation and prove an asymptotic positivity
   statement for large x (saddle analysis: g^psi(x) ~ psi(2c(x) - 1/2) * (positive Gaussian term), positive when the
   top coefficient is positive and c(x) is large). Kernels whose top coefficient is negative (some k_53 optima) are
   negative for all large N; then neg must cover an unbounded range (still fine since |K| N^{2 sigma} -> 0, but needs
   an explicit tail bound).
4. The sup over intervals: monotonicity is no longer available near the tangencies; use derivative bounds.
