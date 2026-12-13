# k53: faster relation search for h(k_53) (search side only; nothing here is a proof)

Date: 2026-12-05/06.  Machine: 2-core Xeon @ 2.3 GHz with AVX-512 (F/DQ/BW/VL), everything run on ONE core (`taskset -c 0`).
Repository files used: copies of `relations/{span_search_c.py,norms_c.c,field.py,span_export.py,span.py,verify.py,bound_grh.py}`
(unchanged; nothing in `/home/claude/Weber_class_number` was modified).

## Files

| file | role |
|---|---|
| `prep.py` | `python3 prep.py p Ymax OUT`: 20 aux primes l = 1 mod p^2 (< 2^31), images of eta_i mod l, factor base (split primes < Ymax). `params53.txt` (Ymax = 1e7), `params37.txt` |
| `k53s.c` | the search (C, AVX-512).  `gcc -O3 -march=native -o k53s k53s.c -lm` |
| `cofac.h` | cofactor splitting: Montgomery u64/u128, Miller-Rabin, Brent rho with an iteration cap |
| `k53post.py` | candidates (text) -> pickle in the format of `span_search_c.py` (read by `span_export.py`); re-checks the large primes with python-flint |
| `analyze.py` | statistics + singleton-removal model (scale-up simulation) |
| `gram.py` | Tr(eta_a eta_b) = 2809 delta_ab - 53 (used for the norm bound) |
| `cmp.py` | compares two relation pickles |
| `trial/` | main trial (w = 8, parts 0..35 of 64), `trial.log`, `sims_final.txt` |
| `exp/` | parameter experiments, `exp.log` |
| `e2e37/` | end-to-end test on k_37 |
| `k53s_v1.c` | first version (int64 divisibility test; kept for reference) |

Run:
```
python3 prep.py 53 1e7 params53.txt
./k53s params53.txt w J j0 Ycut LP NLP AMAX CMAX B1 T1 OUT.txt      # e.g. 8 64 0 1e6 1e10 3 1 6 1e5 150
python3 k53post.py 53 Ycut LP NLP OUT.pkl OUT.txt [...]
python3 span_export.py 53 CERT.txt OUT*.pkl ; python3 -O span.py CERT.txt
python3 analyze.py 'OUT*.pkl' --LP 1e9 --NLP 3 --sim 1e5,2e5,3e5
```
Environment: `RHOCAP` (default 8192) = rho iterations for a cofactor that needs >= 3 large primes (x16 if it can be a 2-large-prime cofactor).
`J:j0` partition and canonical supports are exactly those of `span_search_c.py` (same t-counter over `combinations(range(1,N), w-1)`).

## 1. Profile of the old pipeline (`span_search_c.py ... --lp3`, Y = 1e6, LP = 1e10, one core)

| slice | elements | wall | per element |
|---|---|---|---|
| w=7, part 0 of 200 | 4.58e6 | 36.4 s | 7.9 us: C norm kernel 2.4 us, bytes->int 0.35 us, Python remainder tree / gcd / cofactor (incl. flint factor) ~5.1 us |
| w=5, part 0 of 20 | 2.19e5 | 5.3 s | 24 us (cofactor factoring dominates at low weight) |

Cofactor factoring is the hidden cost: on the w=6 part 0 of 4 slice the 23.5k candidates with cofactor m < 1e30 took ~105 s of
`flint.fmpz.factor` (~6 us per element); ~9k of them are primes >= LP and ~11k are 2-prime composites with a prime > LP
(hopeless, but only known after factoring).

## 2. New pipeline (`k53s.c`)

Per canonical support I, all elements (sign patterns x c values) are lanes of AVX-512 vectors:
1. Norm mod K aux primes (K = 8 for w <= 10, chosen from the rigorous AM-GM bound |N| <= (c^2 + 53 sum a^2 - (sum a)^2)^(53/2), so the
   symmetric residue is the exact norm): subset sums of R_l[i_t + j] (vectorisable), 32-bit Montgomery products over the 53 conjugates
   (8 lanes), Garner -> mixed-radix digits (vectorised).
2. Sign from the digits; log2|N| from the digits (getexp/getmant).  Stage 1: divisibility by split primes q < B1 (=1e5, 180 primes)
   with an exact double-precision test (x = sum_k d_k (L_k mod q)_sym is an exact integer < 2^53; q | x iff fnmadd(round(x/q), q, x) == 0),
   and N mod 53^4.  Early abort if log2|N| - (found bits) > T1 (=150 for LP^3 = 2^100).
3. Survivors (~5% at w=8): exact |N| as limbs, divisibility by all split q < Ycut vectorised over q (same exact double test; for
   q >= 2^20 or K > 8 the digits are split in 16-bit halves), exact division, cofactor m < LP^NLP; then `cof_split` (MR + Brent rho)
   into at most NLP distinct primes < LP.  Only accepted relations are written (with their large primes).
4. `k53post.py`: checks prod(large primes) = m, primality (flint), split, < LP, distinct; writes the pickle.

Correctness checks (all passed):
- With no early abort (T1 = 1e9) and the old-style cofactor handling: identical relation sets to `span_search_c.py` on
  w=5 part 0/20 (9 = 9), w=7 part 0/200 (21 = 21), w=5 with `--A 2` part 1/200 (K = 9 path; 2 = 2).
- 100 random candidate norms re-computed with `verify.K.norm` (exact): 0 mismatches.
- **k_37 end-to-end:** `k53s` for w = 3..7 (Y 1e6, LP 1e9, all of the ~1e8 elements, no abort) gives 32,092 relations with <= 1
  large prime -- the same count as the recorded k_37 search -- and `span_export.py` on them writes 6,039 rows, the same set of lines
  as `relations/k37_1/span_cert.txt` (line order differs).  `python3 -O span.py e2e37/k37_cert1.txt` (one core, ~10 min): SPAN PASS,
  3,832 primes, gcd 1 after 2 determinant sets, UNDER GRH h < 2.4082 -- the recorded k_37 result (`e2e37/span_output1.txt`).
- Loss of the production settings (B1 = 1e5, T1 = 150, rho caps) vs. the exhaustive test: 19/21 (w=7 slice), 228/256 (w=6 slice):
  ~10%, mostly 3-large-prime cofactors where rho gave up.

## 3. Speed (one core, us per element)

| setting | new | old |
|---|---|---|
| w=7, part 0/200, Y 1e6, LP 1e10, 3 LP | 0.75 (norms 0.29, stage 1 0.15, stage 2 0.29 incl. cofactor 0.14) | 7.9 |
| w=8, C=2 (trial, 36 parts, median part) | 0.65 (best part 0.59) | ~8 (not run) |
| w=8, c in -6..6 | 0.48 | |
| w=9, c in -2..2 / -6..6 | 0.51 / 0.43 | |
| w=10, c in -6..6, part 2 of 40000 | 0.54 (includes ~0.15 for walking all C(52,9) combinations to find the part) | |
| Y = 1e7 (12.4k primes in stage 2) | 3.6 (stage 2: 2.8) | |

Speed-up ~11-13x at w=7/8 (more at low weight, where the old flint cofactor factoring dominated).

## 4. Trial (w = 8, c in -2..2, a = +-1, Y = 1e6, LP = 1e10, NLP = 3, B1 = 1e5, T1 = 150)

- 36 of 64 parts: 6.02e9 elements, 4,372 s process time (0.726 us/elt including periods when the core was shared; clean parts 0.59-0.65).
- **15,379 relations** (yield 2.55e-6 per element): 0 with no large prime, 92 with 1, 1,734 with 2, 13,553 with 3.
- 41,358 distinct large primes; 2,235 occur >= 2 times, 457 >= 3 times (44,219 incidences).
- All 1,457 split primes < 1e6 occur (each >= 2 times).  Singleton removal on the actual data: nothing survives.
- 618,731 rho give-ups (lost 3-LP candidates; estimated ~10% of relations).

Subsets of the same data (all primes > 1e6 below LP', at most NLP' of them):

| LP' | NLP' | relations | per element |
|---|---|---|---|
| 3e7 | 3 | 264 | 4.4e-8 |
| 1e8 | 2 | 183 | 3.0e-8 |
| 1e8 | 3 | 770 | 1.28e-7 |
| 3e8 | 3 | 1,812 | 3.0e-7 |
| 1e9 | 2 | 658 | 1.09e-7 |
| 1e9 | 3 | 4,074 | 6.8e-7 |
| 1e10 | 2 | 1,826 | 3.0e-7 |
| 1e10 | 3 | 15,379 | 2.55e-6 |

## 5. Parameter experiments (same slices; yields per element relative to w=8, c in -2..2)

| experiment | yield | relative | us/elt |
|---|---|---|---|
| w=8, c in -6..6 (13 values) | 2.1-2.2e-6 | 0.85 | 0.48 |
| w=9, c in -2..2 | 1.34-1.42e-6 | 0.54 | 0.51 |
| w=9, c in -6..6 | 1.15e-6 | 0.45 | 0.43 |
| w=10, c in -6..6 (one slice, 40 relations) | 6.5e-7 | 0.25 | 0.54 |
| w=6 with a in {+-1,+-2} (K=9) | 1.7e-7 | 0.07 | 1.06 |
| LP 1e8, NLP 4 | 10 relations vs 5 for NLP 3 on the slice (too few to model; rho cost 0.4 us/elt) | | 1.4 (shared core) |
| Y = 1e7, LP 1e8, NLP 3 (any number of primes in [1e6,1e7)) | 14 vs ~5 | ~2.8x the LP<1e8 subset | 3.6 |

c in -6..6 gives 2.6x more elements per support at 85% of the yield: the cheapest source of relations.  a = +-2 is useless.

## 6. Model and cost estimate

`analyze.py --sim R`: synthetic relations whose "shape" (number of primes in each quarter-octave band) is copied from a random trial
relation, with prime identities drawn uniformly from the split primes of the band (real primes below 1e6); then iterated singleton
removal and "peeling" (a relation with exactly one prime outside the core proves that prime).  Check: at the actual size (R = 15,379)
the model gives 728 repeated large primes vs 663 observed (model ~10% optimistic); for the LP < 1e9, NLP 2 subset 3 vs 3.

Threshold R* = smallest simulated R with a non-empty core of positive excess covering all 1,457 split primes < 1e6
(the core appears abruptly; coverage is complete as soon as it appears; peeling adds nothing):

| LP | NLP | R* | elements at w=8 c in -2..2 yield |
|---|---|---|---|
| 3e7 | 3 | 2.5e4 | 5.7e11 |
| 1e8 | 2 | 3.0e4 | 9.9e11 |
| 1e8 | 3 | 6.0e4 | 4.7e11 |
| 3e8 | 3 | 1.4e5 | 4.6e11 |
| 1e9 | 2 | 1.0e5 | 9.2e11 |
| 1e9 | 3 | 2.8e5 | 4.1e11 |
| 1e10 | 2 | 2.5e5 | 8.2e11 |
| 1e10 | 3 | 1.0e6 | 3.9e11 |

NLP = 3 is about twice as good as NLP = 2; the large-prime bound matters little (1e9-1e10 slightly best).

Available elements (a = +-1, c in -6..6): w=8 2.8e10, w=9 2.8e11, w=10 2.45e12.  For LP 1e10, NLP 3 (R* = 1e6):
w=8 gives ~6e4 relations (3.7 core-h), w=9 ~3.2e5 (33 core-h), the remaining ~6.2e5 need ~9.5e11 w=10 elements (~140 core-h).
**Total ~180 core-hours (~1.3e12 elements); with the 10% model optimism and rho losses, ~200 core-hours.**  LP 1e9 / NLP 3 gives
about the same (~195 core-hours) with a smaller final matrix.  Uncertainty: at least a factor 1.5-2 (w=10 yield from one slice; the
shape distribution is taken from w=8; the model ignores correlations).

GitHub Actions: 20 jobs x 6 h = 120 job-hours per workflow run (= 240-480 vCPU-hours with 2-4 vCPU runners).  So 200 core-hours is
one or two runs **if the runners have AVX-512**.  Not verified: the hosted runners are often AMD EPYC 7763 (Zen 3, no AVX-512), where
this binary dies with SIGILL; an AVX2 port is needed (estimated 1.5-2x slower, not written).

## 7. Caveats / not done

- `k53s.c` requires AVX-512F/DQ/BW/VL.  No AVX2 fallback yet.
- Support partitioning walks all C(52, w-1) combinations in every job (fine for w <= 9; ~0.15 us/elt at w=10 with J = 40000).
  For Actions use a rank- or prefix-based partition.
- `span_export.py` factors every relation by Python trial division over the factor base; with ~1e6 relations this will take hours.
  The candidate lines already contain |N| and the large primes; export should be adapted (not done).
- The early abort and the rho caps lose ~10% of relations (measured on two slices).  ECM would recover most of the 3-LP give-ups.
- Y = 1e7 needs a nested abort before it can be competitive; NLP = 4 needs better cofactorisation.  Neither was modelled.
- The model numbers are estimates, not measurements of a closed set; the first Actions run should be followed by `analyze.py` on real
  data before committing to the full budget.

## 8. AVX2 fallback (2026-12-06)

GitHub-hosted runners (cpu-check run 47542724220, 5 jobs): 3 had AVX-512 (AMD EPYC 9V45 x2, Intel Xeon 6975P-C), 2 had not
(AMD EPYC 7763); 4 vCPU each.  On the AVX-512 runners the w=5 test slice gave the same 2 relations as here, 1.0-1.3 us/elt.

`avx512_emul.h`: the AVX-512 intrinsics used by `k53s.c`, emulated with AVX2 + FMA (a 512-bit vector is a pair of 256-bit
halves, masks stay 8-bit integers; unsigned 64-bit -> double is rounded once, as vcvtuqq2pd).  `k53s.c` includes it when
`__AVX512F__` is not defined, so `gcc -O3 -march=native` picks the right version on each machine.

Check (this machine, the AVX2 build made with `-march=x86-64-v3`, which has no zmm instruction; also `-march=znver3` on one slice):
identical candidate files (all lines) on 6 slices -- w=5, w=7, w=8 c in -6..6, w=6 with a = +-2 (K = 9 path), w=7 without early
abort, w=9 with LP 1e9 and 2 large primes.  Speed: 1.3-1.6x slower than the AVX-512 build (w=8 c in -6..6: 0.79 vs 0.52 us/elt).

w=9, c in -6..6, 1600 parts: one part here is 1.75e8 elements in 76 s (0.435 us/elt, the walk over all supports included) and gave
158 relations, so all of w=9 is about 34 core-hours and 2.5e5 relations.  Workflow: `.github/workflows/k53.yml`.
