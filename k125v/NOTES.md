# k125v: a fast verifier of "the prime ideals above T are principal" for layers n > 1 (target K = k_{5^3})

Date 2026-12-06.  Machine: shared, 2 cores (Xeon, AVX-512 BLAS = OpenBLAS 0.3.34), ~7 GB; python 3.13, python-flint 0.9.0,
numpy 2.5.3, cypari2 2.5.3.  Another session ran search jobs on the same machine at the same time, so the wall times
below are upper bounds (most runs got ~50-100 % of one core).  The repository `/home/claude/weber_class_number`
(branch k53-search) was only read; nothing there was modified, committed or pushed.  No GitHub Actions runs.

**Status: written and tested here; NOT independently audited.  Nothing here is a proof of h(k_{5^3}) = 1.**
Versions tested: `span_fast_n.py` sha256 a8039a71711b5e9f..., `det_np_n.py` sha256 14428cec6882458a... (full hashes:
`sha256sum span_fast_n.py det_np_n.py`).

## 1. Files

| file | role |
|---|---|
| `span_fast_n.py` | steps (a), (b) and the choice of the sets of rows for step (c), for any k_{p^n}; step (c) in process (small cases) or a dump for `det_np_n.py` |
| `det_np_n.py` | step (c): residues det C(w^k) mod l (all phi(N) values per auxiliary prime l), `combine` (CRT + checks), `missing`, `gcd`, `final` (combine of all sets + gcd in one process) |
| `ref/` | unchanged copies of `relations/{span_n,span,verify,bound_grh,field,span_export_n,span_search_n,span_search_c,span_n_test}.py`, `norms_c.c` (sha256 in `ref/SHA256SUMS`); `span_fast_n.py` imports `verify.K`, `span_n.periods`, `span_n.resdeg`, `span_n.Ring`, `span.ppower` from here |
| `ref_instr/span_n_values.py` | `span_n.py` + 6 added lines that record T, the pivot count, the matrix after (b), cand, the sets and the exact values `Nm(det)` to JSON (`diff ref/span_n.py ref_instr/span_n_values.py` shows only the recording lines) |
| `ref53/` | unchanged copies of `k53pipe/{span_fast,span_fast2,det_np,verify,field,bound_grh}.py` (n = 1 comparison) |
| `test/` | all tests and logs (section 4): `cmp_rec.py`, `run_cmp.sh`, `run_n1.sh`, `run_q2.sh` (comparisons with span_n.py and det_np.py), `test_random_prove.py`, `run_random.sh`, `test_eval.py`, `pari_check.py`, `gen_neg.py`, `run_neg.sh`, `negres/run_negres.py`, `make_rand_dump.py`, `synth_ab.py`, `time_dense.py`, `export_nodedup.py` (test variant of span_export_n.py), `runm.py` (wall time and peak RSS); new test certificates `k27_cert.txt` (k_{3^3}, 68,159 rows), `k27s_cert.txt`, `k125_nodedup.txt`; search data `search/`, `search27/` |

## 2. Usage

```
# small certificates: everything in one process (same output lines as span_n.py, plus the counts of auxiliary primes)
python3 -O span_fast_n.py CERT [--core 120] [--rows 1000000,0] [--sets 6] [--mode elem|norm|both] [--primes T.txt] [--grh] [--timing]
# large certificates: steps (a), (b) and the sets, then the dense remainder to a file
python3 -O span_fast_n.py CERT --rows 4,400 --rows-protect 2 [--core 700 | --stop-density 0.5] --primes T.txt --dump D.npz --timing
python3 -O det_np_n.py D.npz info                         # n, sets, bounds and the numbers of primes in both modes
python3 -O det_np_n.py D.npz res b k0 k1 R_b_k0.txt       # residues of set b, auxiliary primes k0 <= k < k1 (parallel jobs)
python3 -O det_np_n.py D.npz missing b R_b_*.txt          # ranges still missing
python3 -O det_np_n.py D.npz final R_*.txt                # for the record: combine (elem mode, 4 extra primes) of every set + gcd; exit 0 iff PASS
python3 -O det_np_n.py D.npz combine b R_b_*.txt ; python3 -O det_np_n.py D.npz gcd nmdet_*   # same in two steps
```
`--mode elem` (default) is the new way to get |Nm det| (section 3.3); `--mode norm` is span_n.py's literal method.
Options that are not in span_n.py (`--rows-protect`, `--stop-density`, `--blocks consecutive`, `--mode`, `--dump`,
`--record`) change only the work split or the choice of rows, never the argument.  Unknown options are rejected.
The dump is an `.npz` (no pickles; loaded with `allow_pickle=False`) with: the columns, T, the rows of the sets
(int64 coefficients, or decimal strings if some |coefficient| >= 2^62), cand, the sets, and a JSON header with the
certificate's sha256 and the sha256 of T.  Its sha256 is in every residue file header; the dump is reproducible
(two runs on the k_{3^4} certificate: identical sha256).

## 3. What the programs do and why it is exact

The mathematics is span_n.py's (its header, facts (0)-(4), steps (a)-(c)); only the way of computing changes.

### 3.1 Relation check (span_fast_n.read_cert, check_norms, relation_rows)
- read_cert: span_n.read_cert's checks (field line, coefficient indices, primality of every factor, split / non-split with
  the residue-degree condition, distinct factors), except the norm equality, which is done for all lines at once.
- check_norms: |N(alpha)| <= b^N, b = |c| + (p-1) sum|a_i|.  Reject if prod > b^N.  Otherwise prove N(alpha) = s prod
  (s = +-1, the same s for all primes) modulo primes l = 1 mod M (M = p^(n+1)), l < 2^31, with prod l > 2 b_max^N; both
  sides have absolute value <= b^N, so they are equal.  zeta_M -> z (z of order M mod l, checked) is a ring map, so
  N(alpha) = prod_j tau^j(alpha) maps to prod_j (c + sum_i a_i R_(i+j)).  numpy: the dot products are a float64 matmul
  with partial sums < 2^21 * 2^31 = 2^52 (exact; fast path only if sum|a_i| <= 2^21, |c| < 2^40, checked); then int64
  mod l and products < 2^62.  Other lines: verify.K.norm (span_n.py's function).
- relation_rows: the periods R = `span_n.periods(F, q)` (the reference function itself, so the same prime above q as
  span_n.py), computed once per q and cached for the whole run (audit_span_fast.md M3: this is essential).  The N values
  c + sum a_i R_(i+j) mod q with int64 numpy (q < 2^40, sum|a| < 2^22, |c| < 2^40, checked: |values| < 2^63), else
  Python.  The entry sum_{j in J} x^j mod Phi_N is a sum of the cached reduced monomials (reduction is linear).

### 3.2 Steps (a), (b) (prove_ab)
span_n.prove's steps (a), (b) with k53pipe/span_fast.py's heaps (columns by (len, q), rows for the cap by (-len, i), same
ties), so the same pivots in the same order.  The unit test span_n.Ring.unit is cached per (row, prime) and the cache
entry is removed whenever the entry changes; the pivot is re-checked exactly (inv * r[q] = 1 in A) before use; after (b)
every alive row is checked to lie in the remaining columns.  Additions (not in span_n.py, off by default):
`--rows-protect m` (the cap never drops a row that is one of the last m rows of a column; without it the cap emptied 44
of 700 columns in the synthetic run, and an empty column makes every determinant 0) and `--stop-density f`.  Dropping
rows and stopping early are always valid (they only make L smaller / move work to step (c)).

### 3.3 Step (c) (choose_sets, det_np_n)
- Sets: span_n.py's greedy rule (cand = rows sorted by (sum of Tr(e conj e), i); rows independent modulo a prime above
  l0 = first prime = 1 mod N above 1000 N), done with int64 numpy (values < l0 < 2^20, n < 2^20, sums < 2^60).  The chosen
  sets depend only on the order, not on how independence is tested; any choice is valid anyway.
- Residues: auxiliary primes l = 1 mod N, l < 2^47 (decreasing from 2^47), w of order N (checked w^N = 1, w^(N/p) != 1);
  for each l the phi(N) values det C(w^k) mod l, k in (Z/N)^* ascending, by FLINT nmod_mat.det.  The evaluations
  e(w^k) mod l are exact: W = w^(ka) mod l < 2^47 split into 16-bit limbs; small path (|c| < 2^30 for phi = 100):
  every partial sum of a float64 dot product of length phi is an integer of absolute value < phi 2^30 2^16 < 2^53 (any
  summation order, FMA or not); big path: c reduced mod l and also split into 16-bit limbs (sums < phi 2^32); the limbs
  are recombined by Horner steps x -> (x 2^16 mod l) + y in int64 (x < 2^47, so x 2^16 < 2^63).
- Two ways to get |Nm det C| from the same residue files:
  * norm mode (span_n.py): prod_k det C(w^k) = Nm(det C) mod l; CRT to span_n.py's bound
    |Nm det| <= isqrt(prod(t_i)^phi // phi^(n phi) + 1) + 1, t_i = sum_j Tr(e_ij conj e_ij).
  * elem mode (new, default): interpolate d = det C in A = Z[x]/(Phi_N) modulo l (d(w^k) for the phi(N) distinct
    points w^k; Vandermonde inverse by nmod_mat.inv), CRT each coefficient to the bound
    |c_a| <= Bc = isqrt((p-1) U) + 1, U = prod_i sum_j L1(e_ij)^2, L1(e) = sum_a |coefficient_a(e)|,
    then |Nm d| = |Res(Phi_N, d)| (fmpz_poly.resultant, exact).
    Proof of the bound: |s(e)| <= L1(e) for every embedding s; Hadamard gives |s(d)|^2 <= U; so
    Tr(d conj d) = sum_s |s(d)|^2 <= phi U.  And Tr(d conj d) = N sum c_a^2 - m sum_r S_r^2 (m = p^(n-1), S_r the sum of
    the c_a with a = r mod m; this is span_n.py's trace form) >= m sum c_a^2, because each class r mod m contains exactly
    p-1 exponents a < phi = (p-1) m and S_r^2 <= (p-1) sum_{a = r} c_a^2 (Cauchy-Schwarz).  So c_a^2 <= (p-1) U.
    The bound has ~1/phi of the bits of the norm bound up to the L1/L2 loss, so elem mode needs 50-90 times fewer
    auxiliary primes (measured: section 5).
- combine checks (audit_det_np.md B1, B4 carried over): exactly one header line first (dump hash, set, index range,
  number of values), final newline, phi(N) values per line in [0, l), (l, w) equal to the k-th auxiliary prime, no
  conflicting duplicates, all indices 0..K-1 present, |value| <= bound (every coefficient in elem mode), and E extra
  primes (indices K..K+E-1, default 4; from the files or computed) agree (elem mode: at all phi(N) points).
  Deterministic guarantee (new, checked in the code: lmin^(K+1) > 2 bound): if at most E-1 of the K+E residue lines
  used are wrong, combine either fails or returns the true value.  (The difference of the result and the true value is
  divisible by every correct prime, whose product is > 2 bound.)
- Final criterion: g = gcd of the |Nm det| of the sets; [A^n : L] divides g.  PASS iff g != 0 and g is a power of p
  (printed as is; a power of p > 1 uses Iwasawa's theorem, p does not divide h(k_{p^n})).  `final` does combine + gcd
  in one process and prints the dump / certificate / T hashes; `gcd` trusts combined files (convenience only).

## 4. Validation (all in `test/`; logs `*.out`, `*.time`, `cmp_*.txt`, `random*.log`, `negres/negres.log`, `run_neg.log`)

### 4.1 Same results as span_n.py on certificates (instrumented reference `ref_instr/span_n_values.py` vs
`span_fast_n.py --mode both --grh --record`; `cmp_rec.py` compares T, pivot count, the remaining columns, the alive rows,
EVERY entry of the matrix after (b), cand, all chosen sets, the sets used and the exact |Nm det| values)

| certificate (options) | n | T | pivots | remaining | sets used, |Nm det| | result | ref / fast wall |
|---|---|---|---|---|---|---|---|
| k_{5^2} `span_n_checks/k5_2_cert.txt` (`--rows 1000000,0`) | 2 | 1,612 | 1,492 | 120 x 6,923 | 1: 1 | all equal, PASS | 10 / 10 s |
| same, `--core 250` | 2 | 1,612 | 1,362 | 250 x 7,240 | 1: 1 | all equal | 22 / 14 s |
| k_{7^2} `k7_2_cert.txt` (`--rows 1000000,0`) | 2 | 2,724 | 2,604 | 120 x 4,142 | 1: 1 | all equal, PASS | 49 / 27 s |
| same, `--core 200` | 2 | 2,724 | 2,524 | 200 x 4,222 | 1: 1 | all equal | 212 / 74 s |
| k_{3^4} `k3_4_cert.txt` (`--rows 1000000,0`) | 4 | 601 | 481 | 120 x 1,121 | 1: 1 | all equal, PASS | 24 / 11 s |
| same, `--core 200` | 4 | 601 | 401 | 200 x 1,206 | 1: 1 | all equal | 189 / 65 s |
| same, default `--rows 4,400` | 4 | 601 | 481 | 120 x 883 | no set of 120 independent rows | both FAIL, all equal | |
| k_{3^3}: new certificate, 68,159 rows (search `test/search27`, `span_export_n.py`) | 3 | 8,490 | 8,370 | 120 x 55,283 | 1: 1 | all equal, PASS | 161 / 67 s |
| same, `--core 300` | 3 | 8,490 | 8,190 | 300 x 58,768 | 1: 1 | all equal | 194 / 97 s |
| k_{5^3}: 1,447 relations of the k125 search data, NOT merged (`test/export_nodedup.py`) | 3 | 1,744 | 514 | 1,230 x 0 | none | both FAIL identically | 12 / 9 s |
| k_37 `relations/k37_1/span_cert.txt` (defaults) | 1 | 3,832 | 3,712 | 120 x 883 | 2: 2,382 and 2,910 digits | all equal, PASS, GRH line identical | 860 / 784 s |

All recorded outputs in `relations/span_n_checks/*_output.txt` and `k37_regression_output.txt` are reproduced line by
line (the printed number of auxiliary primes differs: l < 2^47 instead of 2^62, and elem mode needs fewer).
(The fast runs above include `--mode both` and the GRH bound; e.g. k_{3^3} alone takes 9 s in elem mode.  For k_37 most
of the time is span_n.periods (Rabin tests, f up to 36); for k_{5^3} periods cost ~1-2 ms per prime, f <= 4.)
The k_{5^3} search data merged by `span_export_n.py` give only 6 rows (886 distinct ideals among 6,892 relations;
`test/k125_cert.txt`), so no real k_{5^3} certificate with a nonempty dense part exists yet; p = 5, n = 3 is covered by
the random tests below and by the synthetic runs.

### 4.2 n = 1 against k53pipe/span_fast2.py + det_np.py (k_37)
`span_fast_n.py --blocks consecutive --sets 3` (span.py's choice of sets) vs `span_fast2.py` (SPAN_DUMP) + `det_np.py`
res/combine for sets 0, 1, 2: |Nm det| = 0, a 2,916-digit and a 3,168-digit number, **exactly equal** (`test/k37np/`);
T equal to `relations/k37_1/span_primes.txt` (3,832 primes).  (These three values were checked against PARI in
docs/audit_det_np.md.)  Elem mode needed 15, 17, 18 auxiliary primes of 47 bits; det_np.py 467, 557, 589 of 31 bits.

### 4.3 Random rows (`test_random_prove.py`, FAKE rows with unit and non-unit entries): span_n.prove (reference) vs
prove_ab + choose_sets + nm_det in both modes, all fields compared as in 4.1; for small n also the exact |det| of the
integer (n phi) x (n phi) matrix of multiplication (fmpz_mat.det).  Final code, `random_final.log`:

| field | trials | values compared with span_n.py | also with the exact integer determinant |
|---|---|---|---|
| k_{5^3} (C 5 / 6 / 16 / 24 columns; coefficients up to 3, 50, 1000) | 40 | 91 (up to 2,823 digits) | 61 |
| k_{5^2} | 30 | 61 | 61 |
| k_{7^2} | 30 | 60 | 60 |
| k_{3^4} | 30 | 62 | 62 |
| k_{3^3} | 30 | 63 | 63 |
| k_{3^5} | 5 | 12 (up to 860 digits) | 0 |
| k_37 | 20 | 45 | 45 |
| k_5 | 40 | 75 | 75 |

469 values, 0 differences (T, pivots, matrices after (b), sets and values all equal; norm mode = elem mode every time).

### 4.4 Evaluation paths (`test_eval.py`)
eval_entries and residues against pure Python big-integer evaluation and nmod_mat determinants, for coefficients on the
small path (random, +-(2^30 - 1), -1), the big int64 path (2^30, random 61-bit, +-(2^62 - 1)) and the big Python path
(200-bit): p = 5, n = 3: 24,300 evaluations equal; p = 37, n = 1: 8,748; p = 3, n = 4: 13,122.  All equal.

### 4.5 Independent check with PARI (`pari_check.py`, cypari2)
(1) inert primes l (primitive roots mod N, so A/lA = F_{l^phi}): PARI computes det C in F_{l^100} (matdet over t_FFELT)
and its norm to F_l, compared with |Nm det| mod l from det_np_n.py (no evaluation at roots of unity, other primes, other
library); (2) PARI evaluates the entries at Mod(w, l)^k and computes matdet, compared with the residue files.
- random p = 5, n = 3 dump `test/negres/rd.npz` (12 x 12, |Nm det| of 1,976 digits for set 1): sets 0, 1, 2 x 3 inert
  primes: all equal; residue lines (2 primes x 4 points per set): all equal.
- random p = 5, n = 3 dumps in `test/pari60/`: 60 x 60 (sets of 4,609 and 12,524 digits; set 0 also in norm mode with 634
  primes: same value), 40 x 40 (11,299 and 15,530 digits; 668 nonzero entries), 150 x 150 (3,932 nonzero entries,
  |Nm det| of 31,810 digits, 35 primes): 2-3 inert primes each, and residue lines: all equal.
- synthetic 700 x 700 set (section 5): residues at 2 points of the first auxiliary prime: equal.  The inert check of this
  set was killed by the memory limit (PARI held the 490,000 polynomial entries in ~6.2 GB); not repeated.

### 4.6 Negative tests
Certificates (`run_neg.sh`, from k5_2_cert.txt and the k_{3^3} certificate; span_n.py and span_fast_n.py side by side):

| test | span_n.py | span_fast_n.py |
|---|---|---|
| N1 one coefficient +1 | FAILED: norm | FAILED: norm |
| N2 a split prime replaced by the next split prime | FAILED: norm | FAILED: norm |
| N3 a true relation whose element lies twice in ONE prime above 163 (k_{3^3}, from the search data) | FAILED: number of prime ideals above 163 ... | same |
| N4 header of another field (5 3) | FAILED: non-split factor ... | same |
| N5 a non-split prime with exponent 1 | FAILED: ... residue degree | same |
| N8 a line without the factor field | Python exception (exit 1) | FAILED: line format |
| N6 every row replaced by tau^s(row), random s (true relations) | PASS, identical output | PASS, identical output |
| N7 all but one row containing 193 removed | PASS for 1,400 primes (193 and others removed in (a)) | identical |
| P2 a duplicated line | PASS | PASS |

Residue files (`negres/run_negres.py`, random p = 5, n = 3 dump): honest elem and norm modes give the same 1,976-digit
value; one wrong value (elem, norm, and elem with `--extra 1`), a missing index, header of another set / of another dump /
no header, file without final newline, conflicting duplicate, wrong prime at an index, wrong extra residue, a line with
99 values, files of set 0 given for set 1: all FAILED with the expected message; `missing` reports the gap; `gcd` of a
non-power of p exits 1; `gcd` of a combined file of another dump FAILED.  17 of 17 as expected.

### 4.7 python3 -O
No `assert` in span_fast_n.py, det_np_n.py (checked by grep); every check is `need` (SystemExit "FAILED: ...", exit 1).
All runs above used `python3 -O`.

## 5. Timings and cost extrapolation (one core each, shared machine; FAKE data where marked)

### 5.1 Steps (a), (b) at scale (`test/synth_ab.py`, FAKE rows: 2-4 real split primes < 1e7 of k_{5^3} drawn with weight
1/sqrt(rank) plus 1-3 "large-prime" labels; entries x^j (93 %) or x^j + x^j'; rows passed to prove_ab directly)

| run | after (a) | sparse phase | stop | remaining | peak RSS |
|---|---|---|---|---|---|
| A: 1e5 rows, 60,000 labels, `--rows 4,400 --rows-protect 2 --core 700` | 54,618 primes, 91,696 rows | 50,000 pivots in 14 s; 4,618 -> 700 columns in ~60 s | core 700 at 82 s (incl. 9 s to build rows) | 700 x 3,203, 1.5 M entries (67 %), max 6 bits | 2.2 GB (2.5 with sets + dump) |
| A without `--core` | same | same | not stopped: 700 -> 653 columns took 140 s more (2-4 s per pivot, 550 entries per row) | -- | 2.7 GB |
| A without `--rows-protect` | same | same | core 700 | 44 of the 700 columns EMPTY (the cap dropped their rows): no set possible | 2.1 GB |
| B: 1e5 rows, 100,000 labels, `--rows 4,400 --rows-protect 2 --stop-density 0.5` | 46,405 primes, 58,680 rows | 45,000 pivots in ~60 s | density 0.5 at 1,175 columns, 154 s | 1,175 x 5,103, 3.0 M entries, max 6 bits | 3.7 GB (4.3 with sets + dump) |

Choosing the sets (greedy, numpy): 34 s (A, 1 set), ~150 s (B, 1 set).  Dumps: 164 MB (A), 318 MB (B) (deleted after the runs; remade by the commands in the logs).
Not measured on real k_{5^3} data (no such certificate yet).  Other costs of a real run, from the small real runs:
norms ~0.14 ms per k_{5^3} line (1,447 lines in 0.2 s), periods ~1.3 ms per split prime (2,773 in 3.7 s), so 2e5 lines
and 1e5 primes take a few minutes.  Memory: the dense part is held as fmpz_poly (~1 KB per entry): ~3 M entries is
~3.7 GB, so on a 7 GB machine stop (b) at <= ~4-5 M entries (`--core` / `--stop-density`).

### 5.2 Step (c) per auxiliary prime (l < 2^47; 100 determinants), `test/time_dense.py` (FAKE dense matrices) and the
synthetic dumps

| matrix | s per prime | norm mode: bound bits, primes, time per set | elem mode: bound bits, primes, time per set |
|---|---|---|---|
| 600 x 600, all entries, 20-bit coefficients | 12.5 | 1,568,640; 33,376; 116 h | 17,558; 374; 78 min |
| 700 x 700, 64 % entries, 5-bit | 16.2 | 765,310; 16,284; 73 h | 9,836; 210; 57 min |
| 1000 x 1000, all entries, 20-bit | 39.5 (evaluation 9.5, building 12, det 18) | 2,651,235; 56,410; 619 h | 29,631; 631; 6.9 h |
| synthetic A, set 0 (700 x 700, 202,775 entries, 5-bit) | 14-16 | 340,549; 7,246; ~30 h | 4,862; 104 (+4 extra); 28 min (measured, `res` + `final`) |
| synthetic B, set 0 (1,175 x 1,175, 393,367 entries, 5-bit) | 48 | 565,297; 12,028; ~160 h | 7,954; 170; ~2.3 h |

Synthetic A end to end: |Nm det| = a 38,072-digit number (126,471 bits; norm bound 340,549 bits); the largest
coefficient of det C has 1,285 bits (elem bound 4,862 bits).  CRT + resultant at the end: 1.5-3.3 s and 5-13 s (n = 600-
1,000); peak RSS 1.7 GB at n = 1,000.

### 5.3 Extrapolation for K = k_{5^3}
- (a) + (b): minutes, 2.5-4.5 GB, if stopped at 700-1,200 columns (beyond that each pivot costs seconds).
- (c) in elem mode: 0.5-2.5 core-hours per set at n = 700-1,200 (5-bit entries), ~7 core-hours at n = 1,000 with
  20-bit entries; with 3-4 sets (k_37-k_47 needed 2-3): ~2-10 core-hours, ~30 core-hours in the worst measured case.
  Split over auxiliary-prime ranges (`res b k0 k1`), it is one GitHub Actions run or one night on 2 cores.
- (c) in norm mode (span_n.py's way): 70-160 core-hours per set (n = 700-1,200), 600+ at n = 1,000 dense: 300-2,500
  core-hours for 3-4 sets.  The elem mode is what makes the step feasible.
- The number of auxiliary primes in elem mode is (bits of 2 Bc)/46.99; Bc was ~3.8 times the actual coefficient size in
  the synthetic run, so a sharper bound would save up to a factor ~3 (section 6, item 8).

## 6. Open issues (what an independent audit should look at)

1. **span_n.py itself has not been independently audited** (docs/grh.md §11 (6)).  This program reproduces span_n.py
   (same T, matrices, sets, values), so it inherits span_n.py's mathematics: facts (0)-(4), in particular the module
   structure over A = Z[x]/(Phi_N) under H(n) and the treatment of non-split primes.  An audit of the n > 1 argument is
   needed before a k_{5^3} result relies on either program.
2. The elem-mode coefficient bound Bc (det_np_n.py header, NOTES 3.3) is new; check the trace-form inequality
   Tr(d conj d) >= p^(n-1) sum c_a^2 and the Hadamard / L1 step.  Also the deterministic detection statement of combine
   (<= E-1 wrong lines among K+E are always caught; condition lmin^(K+1) > 2 bound checked in the code).
3. check_norms is a re-implementation of verify.K.norm's predicate (prod <= b^N, and N(alpha) = s prod modulo primes with
   product > 2 b^N, one sign s for all primes).  Check the fast-path bounds (float64 partial sums < 2^52, int64 < 2^62).
4. Trusted external code: FLINT (nmod_mat.det / inv, fmpz_poly.resultant, fmpz.is_prime), numpy int64 semantics
   (np.mod is floor modulo; no overflow by the stated bounds) and IEEE float64 in BLAS (the exactness argument only needs
   every partial sum to be an integer of absolute value < 2^53, whatever the order).
5. The PASS line of `final` relies on the dump having been made by span_fast_n.py from the certificate whose sha256 is
   in the dump.  Dumps are reproducible (same sha256 on rerun), so an auditor can recompute it.  `gcd` trusts combined
   files (convenience); use `final` for the record.
6. With the row cap (`--rows a,b`), a column can lose all its rows; then every set has det 0 and the run fails (seen in
   synthetic run A: 44 of 700 columns).  Use `--rows-protect 2` (or no cap).  The span_n.py default `--rows 4,400` also
   fails on the k_{5^2} and k_{3^4} certificates (docs/grh.md §11 (2)); use `--rows 1000000,0` for small certificates.
7. The dense phase of (b) holds entries as fmpz_poly (~1 KB each); beyond ~5 M entries it does not fit in 7 GB.
   A numpy representation of the dense part (unit pivots are signed permutations of the 100 coefficients) would be
   faster and smaller; not done.
8. Sharper bounds: Bc is ~4x too large in the synthetic run (L1 vs actual size).  A per-embedding Hadamard bound with
   interval arithmetic would cut the elem-mode primes by up to ~3x.  Also, elem mode yields det C in A exactly, so a
   stronger final test is possible (the ideal generated by det C_1, det C_2, ... is A), which can succeed where the gcd
   of the norms is not 1.  Neither is implemented; the criterion is span_n.py's.
9. Not tested on a real k_{5^3} certificate with a dense part (none exists yet); real remainders may be denser or have
   larger coefficients than the synthetic ones.  The synthetic data are FAKE (timing only).
10. For n = 1 with large f (k_37) span_n.periods (Rabin) dominates the run (~0.1-0.2 s per prime); for k_{5^3} it is
   1-2 ms.  k53pipe/span_fast.py's gcd-based periods could be ported if needed (it changes the prime above q, so the
   bit-for-bit comparison with span_n.py would then be up to units).
11. Timings were taken on a shared machine (another session's search jobs ran on the same cores).
