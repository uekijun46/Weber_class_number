# k59: feasibility of h(k_59), h(k_61) with the k_53 pipeline (measurements; nothing here is a proof)

Started 2026-12-06.  Work directory /home/claude/k59 (`search/`, `kernel/`, `tests/`, `repo/` = clone on branch `k59-feas`).
Nothing in /home/claude/weber_class_number was modified.  Local runs on ONE core (`taskset -c 0`).
Everything here is floating point / search-side statistics: estimates, not proofs.

Actions runs (2, both on branch k59-feas, dispatched as `k53.yml` / `k53_collect.yml` with `--ref k59-feas`; the files of
these names on k59-feas are new versions, main is untouched):
- 47644826259: search (p = 59, 61; 9 jobs each, 4 vCPU; plan 7:40:40 8:600:200 9:6000:250 10:60000:100, all 1,180 parts
  finished, none stopped by the deadline) + kernel bounds (one job per p).  ~25-45 min wall per job.
- 47648781633: collect (artifacts cannot be downloaded from here: blob host refused by the proxy) -> commit of
  `k59/data/run1/` (rels_p59/61.pkl.gz, done.txt, logs.txt, cpu.txt, out_est_*.txt) to k59-feas.

## 1. Upper bound (task 1; floating point, `kernel/` = copy of the repo's kernel/ with p as a parameter)

`kernel/polyopt.py P@Y 0 1 2` (STEP_LP=128, STEP_CHECK=512, as for k_53), run in Actions run 47644826259 (jobs kernel (59),
kernel (61); logs fetched with the API; outputs also in `act1/kernel{59,61}.log`).  M = all prime ideals of norm < Y (+ inert
q < 2000 + the ramified prime).  "baseline" = psi = 1 WITH the negative term; "inf" = no bound (neg > G).  log10 B:

| field | Y | split q < Y | baseline log10 B (neg/G) | best psi, log10 B |
|---|---|---|---|---|
| k_59 | 1e6 | 1,317 | none (neg/G = 3.20) | 10.901 (quadratic psi = 0.0515 + 3.794 u^2; quartic 10.880, top coef < 0) |
| k_59 | 3e6 | 3,646 | 9.489 (0.31) | 9.468 (quadratic with negative u^2 coef; no real gain) |
| k_59 | 1e7 | 11,229 | 8.393 (0.035) | 8.368 (same remark) |
| k_61 | 1e6 | 1,313 | none (neg/G = 38.4) | 12.299 (quadratic psi = 0.0388 + 3.845 u^2; quartic 12.279) |
| k_61 | 3e6 | 3,590 | none (neg/G = 2.79) | 11.073 (quadratic 0.0507 + 3.797 u^2; quartic 11.053) |
| k_61 | 1e7 | 10,917 | 9.607 (0.24) | 9.586 (negative u^2 coef; no real gain) |

(k_53 for comparison: Y = 1e6, baseline none (neg/G = 2.76), quadratic 9.909, and the rigorous Arb value 7.74e9 = 10^9.889
for the quartic agreed with the float value.)  Kernels with a negative top coefficient are negative for large N (they need
an extra tail bound in a rigorous version); the quadratic ones with positive u^2 coefficient have a single sign change.
The LP for deg 4 at Y = 3e6, 1e7 returned a worse kernel than deg 2 (LP chooses on a coarse grid); not pursued, gain is small.

## 2. Search (task 2)

`search/k53s.c` = repo k53/k53s.c, unchanged except an optional wall-time limit (env TLIMIT; never triggered).  No p = 53
hardcoding that matters: MAXN 64 >= 61; p^4 < 2^24 for the N mod p^4 test; Gram matrix Tr(eta_a eta_b) = p^2 delta - p checked
for 59, 61 (`gram.py p`), so the AM-GM bound and K are valid.  For p = 59, 61 and w = 7..10, K = 9 (> 8), so stage 1 uses the
16-bit split path (about 2x the stage-1 cost of k_53).  `prep.py p 1e7` unchanged.  `analyze.py`: new option `--p`.
Correctness: on 300 supports (w = 7) Python exact norms (`tests/slice_check.py`) give the same candidate counts as k53s
(53 for p = 59, 5 for p = 61).

Yields (Y 1e6, LP 1e10, NLP 3, c in -6..6, a = +-1; Actions run 47644826259; `search/yields.py`):

| p | w | elements | relations | per element | k_53 (same settings) |
|---|---|---|---|---|---|
| 59 | 7 | 4.81e9 (all of w = 7) | 5,779 | 1.20e-6 | |
| 59 | 8 | 2.08e10 | 10,902 | 5.23e-7 | 2.1e-6 |
| 59 | 9 | 2.96e10 | 5,952 | 2.01e-7 | 1.15e-6 |
| 59 | 10 | 1.18e10 | 1,250 | 1.06e-7 | 6.5e-7 |
| 61 | 7 | 5.95e9 (all) | 460 | 7.7e-8 | |
| 61 | 8 | 2.68e10 | 887 | 3.3e-8 | |
| 61 | 9 | 3.94e10 | 510 | 1.3e-8 | |
| 61 | 10 | 1.63e10 | 90 | 5.5e-9 | |

Speed: 0.84-0.86 us per element per runner vCPU at w = 8, 9 (mix of AVX-512 and AVX2 runners); w = 10 1.2 us because every
part walks all C(p-1, 9) combinations (J = 60000); here (one core, Xeon AVX-512) w = 8, 9: 0.73-1.0 us, w = 10 1.46 us.
k_53 for comparison: 0.43-0.54 us.

Why p = 61 is ~15-20x worse than p = 59 (and p = 59 only ~4-5x worse than k_53 despite norms ~23 bits larger): the small
split primes.  p = 59 has the split primes 53 and 137; for p = 61 the smallest is 601 (k_53: 521).  Expected bits removed by
split q < 1e5 (sum p log2 q / (q - 1)): k_53 7.6, k_59 16.1, k_61 10.0.  Median log2|N| at w = 7 (`tests/smooth_test.py`):
179 (53), 202 (59), 212 (61).

Scale-up model (`analyze.py --sim`, templates from the real relations): check at the actual size: p = 59, 23,883 relations,
model 4,709 large primes occurring >= 2 times vs 4,612 observed (2% optimistic; k_53: 10%).  Closure threshold R* (non-empty core
covering all split primes < 1e6; coverage is complete as soon as the core appears):
- p = 59 (w >= 9 templates): 8e5 core with excess -324, 9e5 excess 2,411, 1e6 excess 6,281, 1.5e6 excess 45,910.  R* ~ 0.9e6.
- p = 61 (all templates): 9e5 excess -1,120, 1e6 excess 850, 1.5e6 excess 26,646.  R* ~ 1.0e6.
(k_53: model R* 1.0e6; the real core appeared at 1.09e6, the proof used 1.69e6.)

Cost (`search/cost.py`: greedy over w, all supports x 2^(w-1) x 13 c per weight, yields above, w >= 11 extrapolated with ratio
0.4-0.5 per weight step, 0.85 us/element/vCPU; for k_53 the same model gives 550 vCPU-h for 1.69e6, actual ~500 core-h):
- p = 59: R = 0.9e6 (barely closed): 7.6e12 elements, ~1,800 vCPU-h (w <= 10 nearly exhausted);
  R = 1.5e6 (as k_53's margin): 1.9-2.1e13 elements, ~4,400-5,000 vCPU-h (17-21% of w = 11).
- p = 61: R = 1.0e6: 6e14-1e15 elements, 1.4e5-2.4e5 vCPU-h; R = 1.7e6: 3-7e5 vCPU-h.

## 3. Step (c), l-check, total (task 3)

Step (c) scaling: cost ~ (number of auxiliary primes) x (p determinants of n x n per auxiliary prime) ~ p^2 n^4
(log|Nm det| ~ p n).  k_53: n = 862, ~300 core-h.  For p = 59: n = 600 -> ~90, n = 862 -> ~370, n = 1200 -> ~1,400 core-h.
The dense size n is not predictable from these data (k_53 real data 862; k_53 fake 1.5e6 model 358); more relations
beyond R* lower it.

l-check (`search/luf.c` = k53/luf.c, works for any p), measured here on one core: 2.0 ms per l (p = 59), 2.1-2.2 ms (p = 61),
independent of the size of l between 1e11 and 1e12 (3e7-wide intervals at 1e11 and 1e12, 20,500 and 18,679 l, all pass).
- p = 59, Y = 1e6: B ~ 8.0e10 -> ~5.7e7 primes l = 1 mod 59 -> ~32 core-h.
- p = 61, Y = 1e6: B ~ 2.0e12 -> ~1.2e9 l -> ~710 core-h (Y = 3e6: B ~ 1.2e11, ~47 core-h, but 3,590 primes to cover).
Primes with f >= 2: a few hundred, minutes (as k_53).

Total, p = 59: search 1,800-5,000 + step (c) 100-1,400 (central ~400) + l-check ~30 + verifier (a)/(b) and Arb bound a few
hours  =>  ~2,000-6,500 vCPU-h, central ~5,000, i.e. ~10x k_53 (~800).  In Actions (20 jobs x 4 vCPU x 6 h = 480 vCPU-h per
run): ~5-13 full runs.
p = 61: > 1e5 vCPU-h for the search alone.

## 4. Conclusion (task 4)

- k_59: borderline.  Same pipeline, ~10x the k_53 compute (search dominates; 4-5x lower yield and 3x more elements needed,
  most from w = 10 and ~20% of w = 11).  Needs before starting: a rank-based support partition (w >= 10), and preferably a
  faster stage 1 for K = 9 (the 16-bit split path doubles the stage-1 cost).  Uncertainty: factor ~2 (w = 11 yield
  extrapolated; dense size n of step (c), which enters as n^4).
- k_61: not feasible with the current tools (search >= 1.4e5 vCPU-h; no small split prime below 601).  Would need a
  different relation search (sieving / special-q), or larger Y with a different covering argument.
