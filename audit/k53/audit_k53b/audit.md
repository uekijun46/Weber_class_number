# Audit of k53pipe/span_fast.py, k53pipe/fexport.py (closure.py: low priority)

Auditor: independent (Claude), 2026-12-06.  Repository `/home/claude/weber_class_number`, branch `k53-search`,
HEAD `ef52a6b`.  Audited files were copied to `/home/claude/audit_k53b/src/` (not modified; adapted copies are named
`*_ctl.py`, `span_test_fast.py`).  One core (`taskset -c 0`), `python3 -O`, `OPENBLAS_NUM_THREADS=1`.
python-flint 0.9.0, numpy 2.5.3.

Classes: **(A)** would let a wrong certificate pass / breaks a claim; **(B)** gap that must be fixed or stated;
**(C)** presentation.

## 0. Summary

**(A) None found.**  No way was found in which span_fast.py accepts a certificate that span.py rejects, or in which a
check silently passes.  The gcd-based periods are a correct ring map onto a prime above q (proof §1.1, independent
check against flint's factorization of Phi_M on 30 primes), the prime above q is fixed once per q (essential: §4.2 M3),
pivots are verified exactly, and step (c) is exact for p = 53.

**(B)**
- **B1** Float64 path of step (c) has no guard on p: exact only if (p-1)(2^16-1)(2^31-1) < 2^53, i.e. p <= 65.  For
  p = 131, 257 it returns a WRONG |Nm det| (test t_det_bigp.py); a wrong value can make the gcd 1.  Harmless for k_53
  (52 * 2^47 < 2^53), but span_fast.py accepts any `# field p 1`; add `need`/condition on p (or on the actual bound).
- **B2** span_fast.py cannot be run on the control fields of span_test.py (prime conductor) without changes: `_pre`
  needs `F.n`, and `periods` checks sum R_i = 0 (true for k_p, false for prime conductor, where it is -1).  The
  control experiments of earlier audits therefore do not apply to span_fast.py as written; I ran them with an adapter
  (9 fields, all gcds equal to span.py's and to the class numbers).  An adapter (or a field-supplied value of
  sum eta_i) should be added to the repository if control runs are to be part of the record.
- **B3** NOTES §3/§6 should state the invariant that matters: one R per q for the whole run (any future
  parallelisation of the periods must preserve it; M3 shows false passes otherwise).

**(C)** `--primes` header says "span.py"; `_pre` caches by (F.p, F.n) (wrong if one process handles two fields with
the same key, e.g. prime conductor fields with equal l, different d); unknown options silently ignored (conservative);
fexport header calls q "split" though large primes are never tested (k = 1 forces split, so the argument holds); the
6,039-row export equals `k53/e2e37/k37_cert1.txt`, same rows as `relations/k37_1/span_cert.txt` in another order.

**Verdict.**  span_fast.py can replace span.py for a k_53 certificate, under these conditions: (i) p = 53 (or any
p <= 61; fix B1 before any p >= 67); (ii) the run is single-process as now (one R per q); (iii) python-flint / numpy
with IEEE float64 BLAS (standard on Actions runners); (iv) for the record, the k_53 result should also say that the
verifier is span_fast.py audited here (commit ef52a6b), not span.py.  fexport.py is search-side only (its output is
fully re-verified); its two shortcuts are correct and it is byte-identical to span_export.py on both k_37 data sets.

## 1. Mathematics of the changes in span_fast.py

### 1.1 periods() via gcd (NOTES §3.1)
Claim: m = gcd(Phi_M, S_0 - r) in F_q[t], checked deg m >= 1, m | Phi_M, every S_i = c_i mod m; then for every irreducible
factor m' of m, t -> t mod m' is a ring map Z[zeta_M] = Z[t]/(Phi_M) -> F_q[t]/(m') with eta_i -> c_i.

- Correct.  m' | m | Phi_M mod q, so Phi_M is in the kernel of Z[t] -> F_q[t]/(m'), the map factors through Z[zeta_M];
  the target is a field, so the kernel is a prime of Z[zeta_M] (it contains q).  S_i(zeta) = eta_i
  (S_i is built from `F.exps`, same as verify.K's eta_i), and S_i = c_i mod m implies mod m'.  Restricted to O_K
  it is phi: O_K -> F_q with kernel a prime Q_q above q; residue degree 1 because q splits (checked `F.split(q)`), so
  the p primes ker(phi tau^j) are distinct and fact (3) of span.py applies verbatim.  Irreducibility of m and the
  correctness of Psi (the period polynomial) are not used: a wrong Psi can only make the gcd constant (-> fallback)
  or give some other m that still passes the exact checks.
- If m is reducible with factors over different primes of K, the constancy check forces the same c_i for all of them;
  any one factor gives a valid phi.  No issue.
- Zero remainder: `c.degree()==-1` gives R_i = 0 (correct); `c.degree()>0` rejects this m.
- `fmpz_poly.cyclotomic(M)` checked equal to Phi_p(x^p) for p = 37, 47, 53 (test t_periods.py).
- The chosen prime is fixed once per q (`if q not in R: R[q]=periods(F,q)`), so every row uses the same prime above
  q.  This consistency is essential (see §4, mutation M3) and holds.
- The rotation relative to span.py is irrelevant for soundness: each column uses its own valid prime; changing it
  multiplies the column by a unit x^s, an automorphism of A^T, so "L = A^T" is unaffected.  The unit test
  (+-x^j stays +-x^j), row/column lengths, the trace form p sum e_j^2 - (sum e_j)^2 (invariant under multiplication
  by x^s in A: it is Tr(e conj e) and |x^s|=1) and |Nm det| (det changes by a unit) are all invariant, so pivot choices
  and output coincide with span.py.  Confirmed by the k_37 / k_47 re-runs (§3).
- Fallback periods_irred(): m irreducible by Rabin (Ben-Or only as prefilter, Rabin is decisive), z of order M checked
  (z^M = 1 and z^(M/r) != 1), R_i = sum_k Tr(z^(g^i h_k)) over representatives of H/<q>.  This is the trace from
  F_q[t]/(m) to F_q of z^(g^i h_k) summed over cosets of <q> in H, = sum_{h in H} z^(g^i h) since Frobenius permutes
  each coset (z^(q x) = Frob(z^x)).  The Newton-identity power sums are correct for monic m.  Not exercised on real
  data (the gcd path never failed in my runs); I did not find an error by reading.

**Test t_periods.py** (independent of span_fast's construction): for 30 random split primes (p = 37: 12, 47: 9,
53: 9; q in [10^3,10^4), [10^6,10^7), [10^9,10^10)) I factored Phi_M mod q with flint and checked that some
irreducible factor m' satisfies S_i = R_i mod m' for all i.  0 failures; all 30 R are cyclic rotations of span.py's R.

### 1.2 Step (b) heaps, --units all
- Pivot choice does not affect soundness: any unit pivot preserves A^T/L up to isomorphism; dropping rows only shrinks
  L.  Book-keeping errors in `col` would leave an entry at a removed prime in some row; this is caught by the exact
  check `need(all(set(rows[i])<=cset ...))` after (b), and step (c) reads entries from `rows`, not from `col`.
- `--units all`: `Ring.inverse` checks |Res(a, Phi_p)| = 1, inverts via xgcd over Q, requires denominator 1, and
  checks inv*a = 1 in A exactly; `prove` re-checks `A.red(r[q]*inv)==1` before eliminating.  The last check alone
  proves r[q] is a unit, so a stale `ucache` (only used for selection) can only cause a FAILED exit, never a wrong
  pass.  `ucache` invalidation (pop on every changed (k,q2)) looked correct anyway.
- Elimination: other entries at q are deleted, not computed; justified because inv*r[q] = 1 was checked.

### 1.3 Step (c) float64 path
- Hadamard / AM-GM bound and CRT are as in span.py (re-derived: Tr(e conj e) = p sum e_j^2 - (sum e_j)^2; bound
  = isqrt(num//den+1)+1 > sqrt(num/den) >= |Nm det|; modulus > 2 bound for the symmetric residue).  Correct.
- Float path exact iff all partial sums of sum_d e_d V[d][e] stay below 2^53.  |e_d| <= 2^16-1, V < l < 2^31, p-1
  terms: (p-1)(2^16-1)(2^31-1) < 2^53 iff p-1 <= 64.  For p = 53 fine.  **(B1) The code has no guard on p.**  For
  p >= 67 the stated bound is false; test t_det_bigp.py: with entries just below 2^16, p = 131 and p = 257 give a
  WRONG |Nm det| (3 of 3 cases each), p = 67 happened to be correct.  A wrong Nm det can make the gcd 1 (wrong pass).
  Fix: use the float path only when (p-1)*(max|e|)*(l_max-1) < 2^53 (or p <= 65).  Not an issue for k_53.
- Negative entries: np.mod of an exactly represented integer float returns a value in [0, l); exact.
- Sizes: l31 starts at (2^31//p)*p+1-p < 2^31; Vf entries < 2^31.  Orientation of EV / nmod_mat rows checked by reading
  and by test t_det.py.
- **Test t_det.py**: 64 random n x n (n = 2, 3) matrices over A for p = 5, 7, 37, 53 with entry bounds 3, 2^16-1
  (float path, at the edge), 2^16 and 2^40 (integer path); |Nm det| from span_fast.prove compared with the exact
  |det| of the n(p-1) x n(p-1) integer regular representation (fmpz_mat.det): 0 mismatches.  Two extreme p = 53
  matrices with all entries +-(2^16-1): span_fast and span.py both equal to the exact value.

## 2. Places where a check could silently pass (span_fast.py, fexport.py, k53fast.py)
- No `assert` in any of the audited files; no `try`/`except` in span_fast.py, fexport.py, k53fast.py, closure.py.
  `need` raises SystemExit("FAILED: ...") (exit status 1).  All checks survive `python3 -O`.
- `prove` returns g = 1 only when n = 0, i.e. every prime of T was removed by a verified unit pivot (only `del col[q]`
  after a pivot removes a column after step (a)).  Empty blocks / zero rows give g = 0 -> FAILED.  A column that becomes
  empty stays and forces det = 0 (conservative).
- The final `need(all(set(rows[i])<=cset ...))` catches every inconsistency of the lazy heaps / `col` sets that could
  matter; (c) reads entries from `rows` directly.
- Defaults: `--core 120`, `--rows 4,400` (dropping rows only weakens L), `--units mono`.  An unknown or misspelled
  option (e.g. `--units ALL`) is silently ignored, which can only make the run more conservative (C).
- `--nogrh` returns after SPAN PASS without the GRH bound (stated in the header; fine).
- Relation check, norm check, header check, factor checks: verbatim span.py (`read_cert`, `relation_rows`), diffed.
- (C) `--primes` file header still says "(span.py CERT)" although written by span_fast.py.

## 3. Re-runs (one core, python3 -O, OPENBLAS_NUM_THREADS=1)
| certificate | result | comparison with the recorded output |
|---|---|---|
| relations/k37_1/span_cert.txt | SPAN PASS, 3,832 primes, gcd 1 after 3 sets; GRH h < 2.4082 | every line identical to `k37_1/span_output.txt` except the auxiliary-prime counts (467/557/589 vs 234/279/295, as expected for l < 2^31); `--primes` list identical to `k37_1/span_primes.txt`; wall 4 m 53 s |
| relations/k47_1/span_cert2.txt | SPAN PASS, 9,154 primes, gcd 1 after 2 sets; GRH h < 1.8753 | identical to `k47_1/span_output2.txt` except counts (1881/1980 vs 941/990); primes identical to `span_primes2.txt`; 11 m 11 s CPU (21 min wall, core shared with my tests) |

Control fields with known class numbers (span_test.py; values from audit_k37.md §4.1).  span_fast.py cannot be
plugged into span_test.py as is: `_pre` needs `F.n` and `periods` requires sum R_i = 0, which holds for k_p but not
for prime conductor (sum eta_i = -1).  **(B2)** So the control experiments that earlier audits relied on cannot be
re-run on span_fast.py without an adapter.  With an adapted copy (`src/span_fast_ctl.py`: only the sum check changed
to the right constant; `F.n=1` set in `src/span_test_fast.py`):

| l d B Y (h) | span.py gcd | span_fast gcd |
|---|---|---|
| 13 3 6 150 (1) | 1 | 1 |
| 163 3 6 150 (4) | 4 | 4 |
| 313 3 6 150 (7) | 7 | 7 |
| 349 3 6 150 (4) | 4 | 4 |
| 191 5 3 300 (11) | 11 | 11 |
| 401 5 3 300 (1) | 1 | 1 |
| 941 5 3 300 (16) | FAILED "223: no irreducible polynomial found" | 16 |
| 491 7 2 300 (8) | 8 | 8 |
| 71 7 2 300 (1) | 1 | 1 |

## 4. Negative tests and mutation tests

### 4.1 Corrupted certificates (k_37, from relations/k37_1/span_cert.txt; generator `tests/gen_neg.py`, files in `neg/`)
The corrupted or inserted row is the first data row, so the relation check meets it first.

| test | corruption | span.py | span_fast.py |
|---|---|---|---|
| N1 | one coefficient of row 1 changed by +1 | FAILED: norm | FAILED: norm (same message) |
| N2 | prime 1951 of row 1 replaced by the next split prime 2621 (same exponent) | FAILED: norm | FAILED: norm |
| N3 | beta^2 inserted (beta a certificate row with 1951^1 etc.; all exponents doubled, norm CORRECT, exact product in Z[t]/(t^M-1)); beta^2 lies twice in the SAME prime above each q instead of in two different ones | FAILED: "number of prime ideals above 1951 ... is not the exponent" | same FAILED |
| N7 | header `# field 41 1` | FAILED: factor 1951 is not p or a split prime | same |
| P3 (positive control) | beta * tau(beta) inserted (norm correct, two DIFFERENT primes above each q) | (not run) | accepted; SPAN PASS identical to the original run (6,040 rows) |
| N6 | every row alpha replaced by tau^s(alpha), random s per row (changes WHICH prime contains each element; all relations stay true) | (not run) | SPAN PASS, output identical to the original (each row multiplied by a unit) |
| N10 | row 1 negated | -- | SPAN PASS identical |
| N8 | all rows containing 691 dropped except one (4,931 rows left) | see §4.3 | step (a) removes 691 and 661 other primes (T: 3,170); 7 sets, gcd stays a 4,083-digit number -> **FAILED: gcd not a power of p** |
| N9 | 25 % of the rows dropped at random (4,576 left) | see §4.3 | see §4.3 |

In this certificate format no ideal label is given: the verifier computes which prime above q contains each element.
So a certificate-level corruption either breaks the norm (N1, N2), breaks the "exactly k_q primes" check (N3), or is
again a true relation (N6, N10, P3), which is harmless because L only gets true relations.  A search for
norm-preserving non-Galois relabellings (i -> -i, 2i, 6i) on 400 rows found 7, all of them Galois conjugates of the
original element (common shift of every pattern J_q) -- no new test case.

### 4.2 Mutations of the verifier (copies; `tests/t_mut.py`, `tests/t_mut3.py`)
| mutation | outcome |
|---|---|
| M1: periods returns R_(2i) instead of R_i (not a ring homomorphism) | relation check rejects (k_37 certificate, first row with 1951) |
| M1b: periods of the next split prime reduced mod q | rejected likewise |
| M2: period polynomial Psi corrupted (3 random coefficient changes) | all 21 primes fall back to periods_irred; every result is realized by an irreducible factor of Phi_M mod q (checked by flint factor).  The gcd construction does not rely on Psi being right. |
| M3: each ROW uses its own (valid) prime above q, i.e. the prime choice is not consistent across rows | conductor 163 (h = 4): gcd 1 in 8 of 8 seeds; conductor 313 (h = 7): gcd 1 in 8 of 8 -- **false passes**.  With one prime per q (as span_fast does): gcd 4 and 7. |

M3 is the "wrong prime above q" risk in its pure form: it is fatal if it occurs, and it does not occur in span_fast.py
because `relation_rows` computes `periods(F,q)` once per q and uses the cached R for every row (same as span.py).  Any
future parallelisation of the periods (e.g. per-chunk processes) must keep exactly one R per q for the whole run.

### 4.3 Dropped rows: span.py and span_fast.py side by side
| test | span.py | span_fast.py |
|---|---|---|
| N8 (691 kept in one row only) | (a) T 3,170; 7 sets, gcd = 4,083-digit number; **FAILED** (14 m 33 s) | identical lines except auxiliary-prime counts; **FAILED** (8 m 8 s) |
| N9 (25 % of rows dropped) | (a) T 2,850; gcd 1 after 2 sets; SPAN PASS for the 2,850 primes; GRH h < 2.5362 | identical, `--primes` list identical (2,850 primes) |
| `--units all` on the original k_37 certificate | -- | 3 pivots on units other than +-x^j; gcd 1 after 2 sets; SPAN PASS, same T (confirms NOTES §3) |

N9 is not a false pass: the statement is about the smaller T, and it is true (h(k_37) = 1 is not used by the program).

### 4.4 Random soundness test of prove() (`tests/t_prove_random.py`)
600 random matrices over A = Z[x]/Phi_p, p in {3,5,7}, 2-6 columns, up to 11 rows; entries 0, +-x^j, cyclotomic
units (1-x^a)/(1-x) times +-x^j, random non-units; each with UNITS mono/all and four (core, cap) settings = 4,568 runs.
Exact index [A^T : L] (T, L after step (a)) by HNF of the integer (rows (p-1)) x (|T| (p-1)) matrix.  Claim tested:
g != 0 implies index | g.  Result: 0 violations; 4,343 runs with g != 0, 225 with g = 0, 0 FAILED exits;
854 runs pivoted on units other than +-x^j (`--units all` path exercised); 584 runs had an index with a prime factor
!= p, none of them passed.

## 5. fexport.py
- Shortcut (1) (k_q = 1 -> ideal check skipped) is valid: v_q(N alpha) = sum over the primes above q of f_P v_P(alpha).
  If q != p is not split it is inert in the cyclic degree-p field K, and q^p | N(alpha) whenever q | N(alpha); so
  k_q = 1 forces q split, all f_P = 1, and exactly one P has v_P = 1 -> exactly one conjugate vanishes for ANY valid
  choice of the prime above q.  q = p is skipped by both programs.  "q divides all coefficients" gives q^p | N, so not
  k = 1; the index [O_K : Z[eta]] is a power of p and plays no role for q != p.  (C) The header calls q "the split
  prime q"; the large primes are never tested for splitting in fexport/span_export, so the sentence should say that
  k = 1 forces q to split.
- Order independence (2): the property "every prime occurs >= 2 times and no two primes occur in exactly the same two
  rows" is closed under unions (checked: if q1, q2 occupy exactly {a, b} in S u S', then a, b are both in S or both in
  S', contradiction), and singleton / pair removal never removes a row of a good subset; so the removal ends at the
  largest good subset S(A), and S is monotone; hence S(B) = S(A) for S(A) <= B <= A.  fexport's composition
  S(S(F & LPcore) & P) = S(F & P) follows (S(F) <= LPcore since LPcore is the largest subset closed for the
  large-prime labels).  Random test `tests/t_core_compose.py`: 2,000 hypergraphs (1,413 nonempty), 0 mismatches.
- fexport is search-side: every row it writes is re-verified by the verifier, so no fexport error can make a wrong
  certificate pass; at worst rows are lost or a certificate is rejected.
- Byte comparison (own runs): `k37_nlp1.pkl` (32,092 relations) -> 6,039 rows, `k37.pkl` (163,143) -> 26,561 rows:
  fexport output byte-identical to span_export.py output in both cases (sha256 eac16979..., 921287d1...); 2.3 s vs
  25 s and 8.4 s vs 3 m 53 s wall.  (C) The 6,039-row file equals `/home/claude/k53/e2e37/k37_cert1.txt`; it has the
  same multiset of rows as `relations/k37_1/span_cert.txt` but a different order (NOTES says "= recorded
  k37_cert1.txt", which is correct, but it is not the repository file).

## 6. closure.py (reporting only)
Read; nothing in it is used by the verifier.  It uses the same k53fast functions as fexport.  No findings.


## 7. Files of this audit
`tests/t_periods.py`, `t_det.py`, `t_det_bigp.py`, `t_prove_random.py`, `t_mut.py`, `t_mut3.py`, `gen_neg.py`,
`t_mirror.py`, `t_mirror2.py`, `t_core_compose.py`; outputs in `out/`; corrupted certificates in `neg/`;
adapted copies `src/span_fast_ctl.py`, `src/span_test_fast.py`; scripts `run_ref.sh`, `run_ctl.sh`, `run_neg.sh`,
`run_neg2.sh`.  Not done: an exact comparison of the individual Nm(det) values of span.py and span_fast.py on
k_37/k_47 (only digit counts and the gcd are printed); p = 53 periods only on 9 random primes plus the fallback path
via mutation M2 (the fallback was never needed on real data); no k_53 core exists to run.
