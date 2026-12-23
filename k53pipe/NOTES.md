# k53pipe: export / closure / verifier at the scale of ~1e6 relations (k_53)

Date 2026-12-06.  One core (`taskset -c 0`) of the 2-core Xeon (AVX-512).  Sources: `src/` = `git archive k53-search` of
`/home/claude/weber_class_number` (nothing in either clone was modified); trial pickles copied from
`/home/claude/Weber_class_number/k53/{trial,exp}/*.pkl`.  `work/` = scratch (copies of span.py etc., logs).

## Files

| file | role |
|---|---|
| `k53fast.py` | shared helpers: loading, split primes (sieve), numpy factor-base residues, 2-core / S computations |
| `fexport.py` | fast replacement of `span_export.py` (same arguments, same output) |
| `closure.py` | core of real data at 1e6 scale (rows, primes, coverage of split primes < 1e6) |
| `span_fast.py` | faster verifier (same mathematics, same choices and output as `span.py`; `span.py` untouched) |
| `gen_fake.py` | FAKE relations (analyze.py model written out) -- timing only |
| `synth_prove.py` | span_fast.prove() on a fake core with random entries -- timing only |
| `test_core.py`, `test_trial.py` | tests of the removal functions and of the factorizations / ideal check |
| `span_fast_test.py`, `ctl_run.sh`, `ctl_out.txt` | span_fast.py on control fields with known class numbers (section 8) |
| `field.py`, `verify.py`, `bound_grh.py` | unchanged copies from the k53-search branch |
| `fake/` | fake pickles (1e6, 1.5e6, 2e6 relations); `work/` logs: `k37_*.log`, `k47_fast*.log`, `synth_*.log`, `e2e37/` |


## 1. Exporter: `fexport.py` (task 1)

Usage as `span_export.py`: `python3 fexport.py p OUT FILE... [--Y 1e6] [--check auto|full] [--stats]`.

**Where span_export.py spends its time.** Not in the trial division (31.7 us/relation on the k_53 trial data, i.e. ~30 s
for 1e6 relations), but in the ideal check: it calls `F.periods_mod(q)` for EVERY prime of every factored row, including
every large prime (13-21 ms each for k_53, q ~ 1e9-1e10), plus a 53 x w Python loop per (row, prime).  At 1e6 relations
(~2e5 rows passing the large-prime count filter, ~3e5 distinct large primes) that is 1.5-2 hours.

**What fexport.py does differently (same semantics):**
1. S := the result of span_export's removal (singletons and "pairs") is the largest subset in which every prime occurs >= 2
   times and no two primes occur exactly in the same two rows.  The property is closed under unions, so S is unique and
   the removal order does not matter; and S(B) = S(A) whenever S(A) <= B <= A.  (Proof in the header of fexport.py.)
2. Hence: first the 2-core w.r.t. the large primes only (superset of S), factor only those rows; S of the factored rows;
   ideal check only on rows of S; S again on the rows that pass.
3. Ideal check: for exponent k_q = 1 the check always passes (v_q(N alpha) = sum of the valuations at the p primes above q,
   all of residue degree 1, so exactly one prime above q contains alpha).  Only primes with k_q >= 2 are checked (with
   `F.periods_mod`, exactly as span_export.py).  `--check full` checks everything (for tests).
4. Factor base: numpy sieve (identical list, 1,457 primes); factor-base part by numpy residues (32-bit limbs, Horner mod
   every q).  This is NOT faster than Python trial division (35.8 vs 31.7 us/relation); kept because it is vectorised, but
   either is fine (~35 s per 1e6 rows).

**Tests (all passed):**
| test | result |
|---|---|
| `test_core.py`: core_smax / core_singleton vs span_export's loops (verbatim), 400 random hypergraphs (365 nonempty) | identical sets |
| `test_trial.py` on the k_53 trial (15,379 relations): factorizations vs span_export.factor (all relations) | identical; fb list identical |
| same: ideal check auto vs full on 1,500 random trial rows (212 with an exponent >= 2, 7 fail) | 0 disagreements |
| k_37 `k37_nlp1.pkl` (32,092 relations, <= 1 LP): fexport vs span_export | **byte-identical**, 6,039 rows (= recorded `k37_cert1.txt`); 0.73 s vs 9.1 s |
| k_37 `k37.pkl` (163,143 relations, <= 2 LP): fexport vs span_export | **byte-identical**, 26,561 rows; 2.9 s vs 88 s; `--check full` also byte-identical (35.6 s) |
| k_53 trial data | both write 0 rows (identical header) -- the trial has no core, so this is not a strong test |
| 1e6 FAKE relations (`gen_fake.py`, timing only) | 7.0 s, 550 MB (span_export.py cannot run on fake labels) |

## 2. closure.py (task 3)

`python3 closure.py 'DIR/*.pkl' [--LP 1e9] [--NLP 3] [--Y 1e6] [--cov 1e6] [--peel] [--out S.npy]`: large-prime 2-core,
factor only those rows, then the full 2-core and S (= fexport's set without the ideal check, which removes ~1% of S rows);
reports rows, primes, excess, large primes, coverage of the 1,457 split primes < 1e6.  `--out` saves the indices of S.

FAKE data (analyze.py model written out by `gen_fake.py`; labels are primes >= 1e6 but not split primes; TIMING ONLY):

| fake relations (LP 1e10, NLP 3) | closure.py time / RSS | S: rows | primes | excess | split primes < 1e6 covered |
|---|---|---|---|---|---|
| 1.0e6 | 5.6 s / 618 MB | 22,824 | 22,391 | 433 | 1,421 of 1,457 |
| 1.5e6 | 10.9 s / 993 MB | 124,078 | 97,341 | 26,737 | all |
| 2.0e6 | 19.5 s / 1.26 GB | 289,458 | 205,932 | 83,526 | all |

(The real-data path is the same code; reading the pickles dominates below 1e6.)  The core grows explosively past the
threshold: a closed set exists at ~1e6, but it is barely closed (excess 433, coverage incomplete).

## 3. Verifier: span.py profile and `span_fast.py` (task 2)

**span.py, measured (one core):**
| certificate | rows / primes | norms | periods (prime ideals) | (b) pivots | (c) dets | total | peak RSS |
|---|---|---|---|---|---|---|---|
| k_37 `relations/k37_1/span_cert.txt` | 6,039 / 3,832 | 1.3 s | 349 s (91 ms/prime) | 11 s (3,712) | 213 s (3 sets, 234-295 aux primes) | 576 s | 183 MB |
| k_47 `relations/k47_1/span_cert2.txt` | 13,107 / 9,154 | | ~45 min (recorded) | | | 70-80 min (recorded) | |

`span.periods` costs 0.9-1.9 s per k_53 prime with f = ord(q mod 53^2) = 52 (24 of 52 split residue classes) because the
Rabin test is run in full on ~260 sparse candidate polynomials.  With 1e4-1e5 primes in a k_53 core this alone is 3-50 h.
Two hidden quadratic costs appear at k_53 scale: step (b) sorts all columns at every pivot (O(C^2 log C)), and the check
after step (a) builds `set(T)` once per row (O(R C): 35 s at 22,824 x 22,391, ~15 min at 1.2e5).

**span_fast.py** (new file; span.py untouched).  Same certificate format and options (+ `--timing`, `--nogrh`).
1. periods: R_i = S_i(t) mod m, where S_i(t) = sum_{e in g^i H} t^e, m = gcd(Phi_M(t), S_0(t) - r) in F_q[t] and r is a
   simple root mod q of the period polynomial Psi = prod (X - eta_i) (exact, CRT over verify.K's auxiliary primes).
   Rigour does not depend on Psi or on irreducibility: the program checks deg m >= 1, m | Phi_M, and that EVERY S_i is a
   constant c_i mod m; then for any irreducible factor m' of m, t -> t mod m' is a ring map Z[zeta] -> F_q[t]/(m') with
   eta_i -> c_i, whose kernel is a prime above q (fact (2) of span.py).  Fallback (never needed so far): span.py's
   construction with Ben-Or prefilter + Rabin certification (`periods_irred`).  Different prime above q than span.py, so
   each column of the matrix is multiplied by a unit x^s; the unit tests, lengths, Markowitz costs, trace-form sort and
   |Nm det| are invariant, so the output is the same (checked below).  Check: sum_i R_i = 0.
   14 ms per k_53 prime (gcd 5.4 ms, 53 remainders 3.9 ms, roots of Psi 1.3 ms), 5.6 ms for k_37.  Test: on 26 random
   split primes each for p = 37 and 53, the new R is a cyclic rotation of span.py's R (`work/test_periods2.py`).
2. step (b): span.py's pivot rule unchanged, columns in a lazy heap keyed (len, q), rows for `--rows` dropping in a heap
   keyed (-len, i) (same ties), heaps compacted when stale; `set(T)` once.
3. step (c): same determinants; when all entries are < 2^16 in absolute value the evaluations are a float64 matrix product
   with auxiliary primes l < 2^31 (exact: partial sums < 52 * 2^16 * 2^31 < 2^53), else span.py's code.  The printed count
   of auxiliary primes is therefore ~2x span.py's; |Nm det| and the gcd are the same.  Gain only ~1.3x (the 52 nmod_mat
   constructions per auxiliary prime dominate).

**Final version, one core:** k_37 175 s (periods 12 s, (b) 8 s, dets ~150 s; 148 MB); **k_47 603 s** (periods 61 s,
(b) 41 s, dets 475 s, GRH 16 s; 302 MB) against 70-80 min for span.py.  Both outputs identical to the recorded ones except
the auxiliary-prime counts.  `--units all` on k_37: 3 pivots on units other than +-x^j, SPAN PASS after 2 blocks (gcd 1).

**Earlier equivalence checks:** k_37: output identical to `relations/k37_1/span_output.txt` except the auxiliary-prime counts
(203 s total: periods 12 s, pivots 10 s, dets ~170 s).  k_47: the first version (span.py's periods with Ben-Or + 62-bit
dets) gave output identical to `relations/k47_1/span_output2.txt` line by line, 961 s total (periods 157 s, pivots 80 s,
dets 690 s, GRH bound 18 s), peak RSS 616 MB.

## 4. Scaling to a k_53 core: synthetic runs (`synth_prove.py`; FAKE data, TIMING ONLY)

Rows = the S set of the fake relations (real c, coef and factor-base part; fake large primes), entries random x^j
(random k-subsets for exponent k).  `span_fast.prove(F, rows, 120, (4,400))`, one core.  Other costs, measured on real data:
exact norm check (verify.K.norm) 0.41 ms per k_53 row (300 trial rows, 0 mismatches) -> ~1 min per 1.2e5 rows;
periods 14 ms per prime -> ~25 min per 1e5 primes; GRH bound ~2 ms per prime (k_47: 18 s for 9,154).

| fake relations | rows x primes | sparse part of (b) | dense end of (b) | stop | peak RSS |
|---|---|---|---|---|---|
| 1.0e6 (excess 433) | 22,824 x 22,391 | 21,000 pivots in 58 s; then 1,391 primes x 1,824 rows, 533 entries/row | >4 min per 1,000... killed at RSS 3.4 GB (before the heap fix) | -- | >3.4 GB |
| 1.5e6 (excess 26,737) | 124,078 x 97,341 | 96,000 pivots in 80-130 s (row cap 4n+400 active from ~9,000 primes); 1,341 primes x 5,767 rows, 93 entries/row | 1,341 -> 358 primes in ~500 s (2-4 s per pivot at 500 primes, 270-340 entries/row) | **unit pivots +-x^j run out at 358 primes, 1,832 rows** | 2.7 GB |

So the elimination itself is fine (~10 min), but it ends in a dense 358-column matrix (max |coefficient| 23 bits), far
above span.py's 120.  Step (c) on it (measured start): first block |Nm det| <= 10^20256, ~2,183 auxiliary primes < 2^31
(the float path applies to the first block), **1.0 s per auxiliary prime -> ~36 min per block**; k_37/41/47 needed 2-4
blocks, so ~1.2-2.5 h.  `--units all` (pivot also on units other than +-x^j, |Nm| = 1) changed nothing here: no entry of
the dense 358-column remainder was a unit.

**Estimate for a real k_53 core of the 1.5e6-model size (1.2e5 rows, 1e5 primes), one core:** norms ~1 min, periods
~25 min, (a)+(b) ~10-12 min, (c) ~1.2-2.5 h, GRH bound ~4 min; total ~2-3.5 h, peak RSS ~2.7-3 GB (fits the 7 GB machine
and an Actions runner).  With span.py: periods alone ~1e5 x 1 s = ~28 h, plus the O(C^2 log C) pivot sorting and the
O(R C) check -- not feasible.  Caveats: random entries instead of real ones; whether the gcd reaches 1 (or a power of 53)
with 4-5 blocks of the remainder is not known; a barely closed core (1e6 model, excess 433) gives a much worse dense
phase (1,391 primes x 1,824 rows at 533 entries/row; abandoned), so collect clearly more relations than the threshold.

## 5. Pipeline for real k_53 data

```
python3 k53post.py 53 1e6 1e10 3 OUT.pkl CAND...                  # as before (src/k53/k53post.py)
python3 closure.py 'DIR/*.pkl'                                     # is there a closed set covering all 1,457 primes < 1e6?
python3 fexport.py 53 CERT.txt DIR/*.pkl --stats                   # = span_export.py, seconds instead of hours
OPENBLAS_NUM_THREADS=1 python3 -O span_fast.py CERT.txt --timing   # = span.py (rigorous), hours instead of days
```
On the real trial data (15,379 relations) closure.py reports an empty core (as analyze.py) and fexport.py writes the same
empty certificate as span_export.py.

## 6. What is verified and what is not

Verified (exact comparisons): fexport.py = span_export.py byte for byte on k_37 (two data sets, 6,039 and 26,561 rows) and
on the k_53 trial (empty); factorizations identical on all 15,379 k_53 trial relations; the removal functions identical to
span_export's loops on 400 random cases; the k = 1 shortcut of the ideal check agreed with the full check everywhere it
was compared (k_37 163k relations; 1,500 k_53 trial rows).  span_fast.py gives span.py's recorded outputs for k_37 and k_47
(except the printed number of auxiliary primes); its periods are cyclic rotations of span.py's on 52 random primes.
NOT verified: anything on a real k_53 core (none exists yet); the synthetic timings use fake large primes and random
entries; the `--units all` option and the gcd-based periods have been checked only by these runs, not by an independent
audit; span_fast.py is a new verifier and needs the same kind of independent audit that span.py had before any k_53
certificate is relied on.

## 7. Further speed-ups (not done)

- Step (c) is the remaining cost.  Its auxiliary primes are independent: the residues Nm(det) mod l could be computed in
  parallel Actions jobs and combined by CRT (needs a small driver; the verifier would then only re-check the CRT).
- Per auxiliary prime, most of the time is the 52 nmod_mat constructions from Python lists + dets; a C helper (or
  python-flint with a reshaping constructor) would cut it 2-5x.  The float path also needs entries < 2^16; a 2-limb split
  would extend it to the 23-bit entries of the synthetic remainder.
- A smaller dense remainder: (i) more relations than the threshold (the remainder is driven by the ~1,457 factor-base
  columns and the excess); (ii) a tighter `--rows` cap near the end; (iii) a localized end game -- pivot on non-units e
  with small |Nm e| over A[1/N], then check the rank of the remainder modulo the primes above each l | N.  (Idea only.)

## 8. Control fields with known class numbers for span_fast.py (2026-12-23; item B2 of `docs/audit_span_fast.md`)

The audit (B2, section 3) says: span_fast.py could not be run on the control fields of `relations/span_test.py` (cyclic
fields of prime degree d and prime conductor l, class numbers known), because `_pre` needs `F.n` and `periods` checks
sum_i R_i = 0 mod q, which is right for k_p (sum_i eta_i = 0) and wrong for prime conductor (sum_i eta_i = -1); the
auditor used an adapted copy that is not in the repository.  The control experiment matters because it shows that the
verifier does not print gcd 1 when T contains a prime with a non-principal prime ideal (the gcd of step (c) is then a
multiple of the order of the subgroup of the class group generated by the primes of T).

What was added:
- `span_fast.py`: the three checks "sum of the periods" (in `periods`, and twice in `periods_irred`) are now
  `need((sum(R)-getattr(F,"sum_eta",0))%q==0, ...)` instead of `need(sum(R)%q==0, ...)`, and three comment lines in the
  header say so.  Nothing else was changed.  `verify.K` has no attribute `sum_eta`, so for k_p the condition tested is
  the same as before (sum_i R_i = 0 mod q).  `span_fast2.py` (the copy used for the k_53 runs) was not changed.
- `span_fast_test.py l d B Y h`: the driver, modelled on `relations/span_test.py` (class `PrimeConductorField` and
  `relations()` copied; the field object also has `sum_eta = -1`, a key `n` for `_pre`, and `_add_aux`).  It runs
  `span_fast.periods`, `span_fast.relation_rows` and `span_fast.prove(F, rows, 0)` (steps (a), (b), (c)) and applies
  the criterion of span_test.py (h = 1: the gcd is a power of d; h > 1: the gcd is > 1 and not a power of d).
- `ctl_run.sh`: runs the nine fields of the audit's table with both programs; `ctl_out.txt`: its output (of the lines
  "(c) set ..." only the number and the last one are kept).

Results (`python3 -O`, `OPENBLAS_NUM_THREADS=1`, python 3.13.18, python-flint 0.9.0, numpy 2.5.3; both programs
together 7 min on one core):

| l d B Y | known h | relations | primes of T | span.py gcd | span_fast.py gcd |
|---|---|---|---|---|---|
| 13 3 6 150 | 1 | 1,754 | 10 | 1 | 1 |
| 163 3 6 150 | 4 | 933 | 10 | 4 | 4 |
| 313 3 6 150 | 7 | 694 | 12 | 7 | 7 |
| 349 3 6 150 | 4 | 800 | 15 | 4 | 4 |
| 191 5 3 300 | 11 | 1,484 | 12 | 11 | 11 |
| 401 5 3 300 | 1 | 184 | 8 | 1 | 1 |
| 941 5 3 300 | 16 | 105 | 11 | FAILED "223: no irreducible polynomial found" | 16 |
| 491 7 2 300 | 8 | 103 | 8 | 8 | 8 |
| 71 7 2 300 | 1 | 2,709 | 7 | 1 | 1 |

All nine gcds of span_fast.py are equal to the known class numbers and, where span.py runs, to span.py's; the lines
printed for (a), (b) and the last line of (c) are the same for both programs.  These are the values of the audit's
table.  The failure of span.py for conductor 941 is a limit of its search for an irreducible polynomial, not a wrong
result: the order of 223 modulo 941 is 94, and none of the 19,900 candidates t^94 + a_1 t + a_0 (0 <= a_1 < 100,
0 < a_0 < 200) of the search is irreducible over F_223 (checked with flint's factorization).  That the gcd is EQUAL
to h is an observation; what the argument gives is that it is a multiple of the order of the subgroup generated by the
primes of T.

Further checks made by hand (scratch scripts, not in the repository):
- the relation lists and the auxiliary primes of `span_fast_test.py` are equal to those of `relations/span_test.py`
  for the nine fields;
- in the nine runs every prime went through the gcd construction of `periods` (the fallback `periods_irred` was never
  called).  Called directly with `sum_eta = -1`, `periods_irred` gives a cyclic rotation of the result of `periods`
  for every prime of the nine runs except 4 of the 11 primes of conductor 941, where it stops with FAILED (for 167:
  "no irreducible polynomial found", the same limit as span.py's);
- without the attribute `sum_eta` the driver stops at the first prime with "FAILED: q: sum of the periods" for each of
  the nine fields (this is B2 as the audit describes it; the check is active);
- for k_37 and k_53, `periods` and `periods_irred` of the changed file and of the file before the change return the
  same lists on the 25 smallest split primes (k_37: 691 to 7193, k_53: 521 to 14797).

Regression on a real certificate, as in section 3 of the audit: `OPENBLAS_NUM_THREADS=1 python3 -O span_fast.py
../relations/k37_1/span_cert.txt --primes OUT` with the changed file: SPAN PASS, 3,832 primes, gcd 1 after 3 sets,
GRH line h < 2.4082; every line equal to `relations/k37_1/span_output.txt` except the numbers of auxiliary primes
(467/557/589 instead of 234/279/295, the numbers the audit reports); the list of primes equal to
`relations/k37_1/span_primes.txt` (the header line differs only in the path of the certificate); 216 s wall.
The k_47 certificate was not re-run.

Not done: the mutation M3 of the audit (a different prime above q in each row) was not repeated; the changed
span_fast.py and the driver have not been audited.
