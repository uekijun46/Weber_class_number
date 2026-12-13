# k125s: fast relation search for K = k_{5^3} (2026-12-06/07)

Nothing here is a proof.  k125s is a *search* program: every relation it writes is re-checked later by exact programs
(`k125post.py` here, then `span_export_n.py` / `span_n.py`).  Speeds and yields are measurements on a shared machine
(2 cores, AVX-512; load average about 3 during the runs), every run on ONE core (`taskset -c 0`), one job at a time; the
program reports **CPU time** of its process, so the contention mostly does not enter the numbers (cache effects may).
The repository `/home/claude/weber_class_number` (branch k53-search) was only read.

## 1. Files

| file | role |
|---|---|
| `k125s.c` | the searcher (port of `k53/k53s.c` to the layer n = 3; generic in p, n) |
| `cofac.h`, `avx512_emul.h` | copies from `k53/` (unchanged; `cof_split` of cofac.h is not used, see `cof_split2` in k125s.c) |
| `prep125.py` | `python3 prep125.py 5 3 Ymax OUT [--ns NSB]`: 24 aux primes l = 1 mod 625 (< 2^31), images of eta_i mod l, factor base (q^4 = 1 mod 625, q < Ymax), the non-split list `ns` of span_search_c.py with residue degrees. `params125_1e7.txt` (5,333 split primes), `params125_1e6.txt` (619) |
| `k125post.py` | candidates -> pickle `(c, [(i,a)], |N|, lp)` (format of span_search_c.py, read by span_export_n.py and analyze125.py); exact re-check of every line (|N| = 5^a * fb * ns * m, m = product of the listed primes, distinct, prime (flint), split, < LP); `--norm` adds an independent fixed-point norm check |
| `gen_supports.py` | the supports of `span_search_c.py --rand S` (seed j0), same order, for `file:` mode |
| `check_partition.py` | rank partition = canonical supports (w <= 5, all of them); rr mode = span_search_c.py J:j order |
| `normcheck.py` | exact norm check: Res(Phi_625, alpha) = N_K(alpha)^4 (flint), integer 4th root, sign from the 125 real conjugates |
| `gram125.py` | numerical check of the trace form Tr(eta_a eta_b) = 500 [a=b] - 125 [a=b mod 25, a!=b] |
| `cmp125.py` | compares two relation pickles as sets |
| `refind.py`, `losscause.py`, `remstat.py` | re-finding the old relations; causes of production losses; stage-1 remainder of relations |
| `k125.yml` | PROPOSED GitHub Actions workflow (not installed) |
| `ref/` | copies of `k125/relations/{span_search_c.py (with --rand), field.py, norms_c.c, span_export_n.py, analyze125.py}` (analyze125.py: import path changed to its own directory) |
| `data/` | copies of `k125/relations/data/*.pkl` (old relations, test vectors) |
| `val/` | validation logs: `compare.log` (+ `cmp_A.log`), `normchecks.log`, `refind.log`, `s1check.log`, `final_retention.log` |
| `speed/` | speed runs (candidate files, pickles) |

## 2. Build and run

```
gcc -O3 -march=native -o k125s k125s.c -lm          # AVX-512 if the CPU has it, else the AVX2+FMA emulation
gcc -O3 -march=x86-64-v3 -o k125s_avx2 k125s.c -lm  # forces the emulation (used for the comparisons)
python3 prep125.py 5 3 1e7 params125_1e7.txt
MFB=1e28 ./k125s params125_1e7.txt w PART Ycut LP NLP AMAX CMAX B1 T1 OUT.txt [maxsupports]
   # e.g.  MFB=1e28 ./k125s params125_1e7.txt 7 rank:600:17 1e7 1e10 3 1 2 5e5 150 out.txt
python3 k125post.py 5 3 Ycut LP NLP OUT.pkl OUT*.txt
```
PART: `rank:J:j` (production), `rr:J:j` (= span_search_c.py `J:j`, walks all combinations), `file:PATH` (one support per line).
Production setting: B1 = 5e5, T1 = 145 (w <= 6) / 150 (w >= 7), MFB = 1e28, RHOCAP = 8192, RHOCAP2 = 131072 (defaults).
Exhaustive setting (= span_search_c.py): T1 = 1e9, RHOCAP = RHOCAP2 = 1e6, MFB unset.
Output lines are the k53s.c format: `c | i:a ... | hex |N| | m | large primes`.

## 3. What changed relative to k53s.c

- N = 125, M = 625, MAXN removed (images R_k[i] allocated per N); w <= 16.
- K from the AM-GM bound with the n = 3 trace form: Tr(alpha^2)/125 = c^2 + 5 sum a_i^2 - sum_{r mod 25} S_r^2 <= CMAX^2 + 5 w AMAX^2
  (gram125.py: 0 mismatches).  K = 10 (w = 5), 11 (w = 6, 7), 12 (w = 8, 9; or w = 7 with |c| <= 3); span_search_c.py uses
  11, 12, 12, 12 primes, so its residues are exact as well.  Largest |N| seen in the norm checks: 314 bits (w = 5, a = +-2).
- K > 8: stage 1 uses one FMA per aux prime with centred digits d_k - floor(l_k/2) while (K 2^30 + 2)(q-1)/2 < 2^53
  (q < 1.5e6 for K = 11), the 16-bit split path (two FMAs) above that.  Both paths are checked by `K125S_S1CHECK=1`.
- Stage 2 works on the binary digits (base 2^26 for Ycut = 1e7) of |N| / 5^a instead of the 2K half-digits (8-9 FMAs per
  8 primes instead of 22), 4 vectors of primes per iteration; the ns primes (373 primes < 1e4) are in the same table.
- 5-adic part: N mod 5^12 in stage 1 (credit v_5 log2 5; v_5 >= 12 always goes to stage 2); stage 2 removes all powers of 5.
- Non-split primes: removed exactly as span_search_c.py (list ns, all powers).  Large primes must be split (checked in C and in
  k125post.py); the cofactor test m^4 = 1 mod 625 is applied before any factoring (as span_search_c.py).
- Cofactor splitting without the "m < Y^2 => prime" shortcut of cofac.h (non-split primes outside ns can remain in m);
  a number accepted as a prime is < LP < 3.3e24, where the 13-base Miller-Rabin test is deterministic.
- Fast norm path (AMAX = 1, w >= 4): lane u of a vector <-> signs of a_1..a_3; A_j (vector) + Bc_j (broadcast, = rest + c) is
  sigma^j(alpha) mod l, multiplied into 8 independent Montgomery accumulators (no reduction of the sum needed: x < 2l gives
  a product < 2^63).  The generic path of k53s.c is kept (AMAX > 1, w < 4, or `K125S_GENERIC=1`); both give identical files.
- MFB: composite cofactors m >= max(MFB, LP^2) are dropped without rho (they took most of the rho time, section 5).

## 4. Partition of the supports (rank mode)

A canonical support (span_search_c.py: I is the smallest of its translates containing 0) corresponds to its gap sequence
g = (g_1, ..., g_w), g_t = i_t - i_(t-1) (i_w = N), sum g = N; the lexicographic order of supports equals that of gap
sequences, so "canonical" = "g is lexicographically <= all its rotations".  Necessary: g_1 = min g.  The candidate set
C_w = {g : g_t >= g_1, sum g = N} is counted exactly (#{x_1..x_k >= lo, sum S} = binom(S - k lo + k - 1, k - 1)) and ordered
lexicographically; part j of J takes the ranks [jT/J, (j+1)T/J), unranks its first element, steps to the next element of C_w
(rightmost position that can be increased; then g_1 + 1) and skips the non-canonical ones (a rotation starting at another
minimal gap is smaller).  No part walks other parts' supports.
Checks: the union of the J parts equals the canonical supports of span_search_c.py, each once (w = 2, 3, 4, 5 with
J = 3, 5, 7, 13, 1000; `check_partition.py`); totals over the parts equal the number of translation orbits
C(125, w)/125 for w = 6, 7 (37,525,004 and 637,925,068); w = 7, J = 600: part sizes 681,179 .. 1,196,011 supports
(mean 1,063,208, sd 10%).  rr mode reproduces span_search_c.py's J:j order exactly (w = 2..5).

## 5. Validation

**Relation sets, k125s (exhaustive setting) vs span_search_c.py (same Y, LP 1e10, NLP, c range, a range, ns < 1e4)**
(`val/compare.sh`, `val/compare.log`, `val/cmp_A.log`):

| slice | elements | span_search_c.py | k125s | sets | AVX-512 vs AVX2 files |
|---|---|---|---|---|---|
| A: w=4, Y 1e6, rand 2000 | 80,000 | 83 | 83 | identical | identical |
| B: w=5, Y 1e7, rand 2000 | 160,000 | 62 | 62 | identical | identical |
| C: w=6, Y 1e7, rand 2000 | 320,000 | 19 | 19 | identical | identical |
| D: w=7, Y 1e7, rand 3000 | 960,000 | 17 | 17 | identical | identical |
| E: w=8, Y 1e7, rand 1500 (K = 12) | 960,000 | 3 | 3 | identical | identical |
| F: w=5, Y 1e6, J:j = 200:3 (rr mode) | 752,720 | 98 | 98 | identical | identical |
| G: w=6, Y 1e6, c in -3..3 (K = 12) | 224,000 | 5 | 5 | identical | identical |
| H: w=4, Y 1e6, a in +-1,+-2 (generic path, K = 13) | 192,000 | 23 | 23 | identical | identical |
| I: w=6, Y 1e7, NLP = 2 | 320,000 | 4 | 4 | identical | identical |
| J: w=3, Y 1e6, all supports (generic path) | 50,840 | 370 | 370 | identical | identical |

684 relations in total, no difference.  `k125post.py`: 0 inconsistent lines in all slices.  (The exhaustive runs still report
rho give-ups at cap 1e6; none of them was a relation of span_search_c.py on these slices.)

**Exact norms** (`val/normchecks.sh`, `val/normchecks.log`): 1,640 elements (w = 8 c = 2: 600 + the 20 largest; w = 7 c = 3,
w = 7 c = 2, w = 5 a = +-2: 200 + 20 each; w = 4, 3, 9: 100 + 20 each), signed norm of k125s vs the exact resultant: 0
mismatches; largest |N| 314 bits.  The full dumps (18,352 elements) of the AVX-512 and AVX2 builds are identical.

**Stage 1** (`K125S_S1CHECK=1`, `val/s1check.log`): stage-1 credits (primes < B1, both the one-FMA and the 16-bit path:
B1 = 2e6, 3e6) and v_5 recomputed from the exact norm for 120,000 elements (w = 5..8, both builds): 0 mismatches.

**Old relations** (`refind.py`, `val/refind.log`): all 15 files of `k125/relations/data/` (1,628 relations, Y 1e6 and 1e7,
w = 4..8) on the same supports.  Production setting of that time (B1 1e6, T1 140, MFB 1e27): 1,322 re-found (81.2%), no
relation outside the old sets; the 306 missed ones were searched again on their supports in the exhaustive setting: **all
306 found**.  Final production setting on the two largest Y = 1e7 files (`val/final_retention.log`): w = 6: 361 of 434
(83.2%), w = 7: 92 of 115 (80.0%), and nothing outside the old sets.

Causes of the production losses (setting B1 1e6, T1 140, MFB 1e27; `losscause.py`; Y = 1e7 files):
w = 6: T1 21, MFB 78, rho 13 of 489; w = 7: T1 9, MFB 32, rho 2 of 135.  The lost relations have large primes
(median of the largest large prime 10^9.4 .. 10^9.9).

## 6. Speed (one core, CPU time, us per element; Y = 1e7 (5,333 split primes), LP = 1e10, NLP = 3, |c| <= 2, a = +-1)

| setting | AVX-512 | AVX2 emulation | breakdown (AVX-512): norms / stage 1 / stage 2 incl. cofactor |
|---|---|---|---|
| w=7, rank:6000:1500 (3.41e7 elts), B1 5e5, T1 150 | 1.152 | 1.650 | 0.449 / 0.279 / 0.423 (cofactor 0.205) |
| w=7, rank:6000:4500 (3.45e7 elts) | 1.175 | 1.722 | 0.449 / 0.270 / 0.454 (0.233) |
| w=6, rank:300:60 (1.83e7 elts), B1 5e5, T1 145 | 2.078 | 2.810 | 0.645 / 0.278 / 1.152 (0.750) |
| w=6, rank:300:200 (2.13e7 elts) | 2.034 | 2.704 | 0.637 / 0.273 / 1.121 (0.722) |
| w=5, rank:20:3 (7.8e6) | 4.97 | | 0.839 / 0.251 / 3.879 (2.881) |
| w=4, all (3.1e6) | 17.7 | | (cofactor 13.7) |
| w=8, one part (2.5e7) | 0.82 | | 0.413 / 0.280 / 0.126 |

Estimate in k125/NOTES.md: ~2.5 us (AVX-512), ~3.5 us (AVX2).  Measured: w = 7 1.16 / 1.69, w = 6 2.06 / 2.76.  Old pipeline
(span_search_c.py): 17 us (w = 7), 43 us (w = 6), i.e. 15x and 21x faster, at ~80-83% of the relations (section 5).
Candidate files of the two builds are identical on all four rank parts.

Parameter choice (relations found / time on the old w6_Y1e7_b, w7_Y1e7_b supports, 6.4e6 elements each):
w = 7: (B1, T1, MFB) = (1e6, 140, 1e27) 80 rel 1.33 us; (1e6, 140, 1e28) 91, 1.33; (1e6, 150, 1e28) 94, 1.36; (1e6, 150, none) 97,
1.69; (1e6, 160, 1e28) 95, 1.96; (5e5, 150, 1e28) 92, 1.09; (3e5, 150, 1e28) 89, 1.12 -> chosen (5e5, 150, 1e28), 76 ms of CPU per
relation.  w = 6: (1e6, 140, 1e27) 338, 1.90; (1e6, 140, 1e28) 361, 2.20; (1e6, 150, 1e28) 372, 2.84; (1e6, 150, none) 378, 3.64;
(5e5, 140, 1e28) 350, 1.88; (5e5, 145, 1e28) 361, 2.10 -> chosen (5e5, 145, 1e28), 37 ms per relation.  Rho time by cofactor size
(w = 6 slice, `K125S_CANDLOG`): composites >= 1e27 took 66% of the rho time and gave 17 of 197 relations (>= 1e28: 51%, 1).

## 7. Yields (production setting) and cost

| w | elements | relations / element | relations (all of w) | core-hours AVX-512 (AVX2) |
|---|---|---|---|---|
| 4 | 3.1e6 | 1.45e-3 | 4,484 (measured, all) | 0.015 |
| 5 | 1.50e8 | 2.49e-4 | 3.7e4 | 0.21 (0.3) |
| 6 | 6.00e9 | 5.5e-5 (5.25-5.76e-5) | 3.3e5 | 3.4 (4.6) |
| 7 | 2.04e11 | 1.53e-5 (1.38-1.67e-5) | 3.1e6 | 66 (96) |
| 8 | 6.0e12 | 3.0e-6 | (273 ms per relation, 3.5x worse than w = 7) | |

Duplicates: 9,713 relations of the speed runs (incl. all of w = 4) give 9,587 distinct ideals up to Galois (1.3%), 40 dropped
for an exponent > 1 (analyze125.py).  The model (`ref/analyze125.py --sim`, shapes from the 3,219 production relations at
w = 6, 7): COV 1e7: R = 4e5 covers 4,790 of 5,333 (no positive-excess core), 5e5 covers 5,321 (peeling 5,330), 6e5 all;
COV 3e7: R = 1e6 covers 14,898 of 14,902, 1.4e6 all.  Same thresholds as k125/NOTES.md section 3.

Cost (one core of this machine; floating-point estimates):
- all of w <= 6: 3.7 core-hours (AVX2 ~5), ~3.7e5 relations.
- 1e6 relations in total (model x1.7 for COV 1e7, the k_53 experience): + 4.1e10 w = 7 elements = 13.3 core-hours ->
  **~17 core-hours AVX-512, ~24 AVX2**.  With a x1.3 margin for unit-multiple duplicates (1.3e6): ~23 / ~33.
- COV 3e7 (B ~ 10^9.1 in k125/NOTES.md): ~2.4e6 relations -> 1.3e11 w = 7 elements -> ~47 / ~67 core-hours.
- all of w = 7 (~3.5e6 relations with w <= 6): ~70 / ~100 core-hours.
For comparison k125/NOTES.md: old pipeline 110-215 core-hours for COV 1e7.

**Actions layout (proposal, `k125.yml`; runners 4 vCPU, 16 GB, 6 h, <= 20 jobs; one process per vCPU, ~10 MB each):**
- run A: w = 4 (parts 4, jobs 4), w = 5 (parts 40, jobs 10), w = 6 (parts 400, jobs 20; 1.5e7 elements per part): T1 = 145.
  Minutes of wall time.
- run B: w = 7, parts = 600 (1.06e6 supports = 3.4e8 elements per part, ~6.5 min AVX-512 / ~10 min AVX2 on one core here),
  jobs = 20, T1 = 150.  p0 = 0, p1 = 200 gives ~6.8e10 elements (~1.0e6 relations from w = 7; with run A ~1.4e6 in total,
  the COV 1e7 target with margin); p1 = 600 is all of w = 7.  With 80 processes, 200 parts are 2.5 rounds (~30-40 min wall),
  600 parts 7.5 rounds (~1.5-2.5 h), if a runner vCPU is about one core here (not measured on runners).
- Each job converts its files with k125post.py; the summary job merges and runs analyze125.py (19 s for 9.7e3 relations,
  i.e. ~30 min per 1e6: pure-Python trial division).

## 8. Open issues

- The production setting loses 17-20% of the relations of the exhaustive search (mostly MFB and T1; the lost ones have large
  primes).  Faster 128-bit rho or ECM for 3-large-prime cofactors would recover part of it; rho is ~30-50% of the w = 6 time.
- Speed on GitHub runners not measured (AVX2 measured here only with -march=x86-64-v3 on this Intel CPU, not on AMD EPYC).
- Rank parts are not equal in size (w = 7, J = 600: 0.64x .. 1.12x the mean).
- `span_export_n.py` and `analyze125.py` factor by Python trial division over the factor base; at 1e6 relations this is
  ~0.5-1 hour.  The candidate lines contain |N| and the large primes; an export that uses them is not written.
- The verifier for n = 3 at this size (span_n.py port, k125/NOTES.md section 4) is still the missing piece.
- Yields are from 4 rank parts and random slices (~1e3 relations per w); the cost numbers scale with them.
- Machine shared during all measurements (load ~3 on 2 cores); CPU times reported.
