# Audit of k53pipe/span_fast2.py (SPAN_DUMP hook), k53pipe/det_np.py, .github/workflows/k53_det.yml

Auditor: independent (Claude), 2026-12-06.  Repository `/home/claude/weber_class_number`, branch `k53-search`,
HEAD `548d183` (one commit after `a85ec03`: compact int64 dump).  Audited files copied to `src/` (not modified);
sha256 in `src_sha256.txt` (span_fast.py b8eb57af, span_fast2.py 6263cc51, det_np.py 39422301).  One core
(`taskset -c 0`), `python3 -O`, `OPENBLAS_NUM_THREADS=1`, python-flint 0.9.0, numpy 2.5.3, cypari2 2.5.3.
Nothing pushed; audited files untouched.

Classes: **(A)** could let a wrong result pass / breaks the claim; **(B)** gap to fix or state; **(C)** presentation.

## 0. Summary

**(A) None found.**  With fault-free inputs, span_fast2 + det_np compute exactly the matrix, the sets, the bound and
the values |Nm det| of span_fast.py step (c): checked by reading and by exact comparison on k_37 and k_47 (§5), and
the k_37 values were recomputed by an independent method (PARI, inert primes, Gaussian elimination over F_{l^36}):
all three sets equal (0 / 2916 / 3168 digits).

**(B)**
- **B1 (most important).** `combine` has no redundancy: exactly K residues are used, K minimal with
  prod l > 2*bound, and the result is not even checked against the bound.  A single wrong residue (corrupted line,
  truncated digit, a file assembled by hand) is accepted silently and gives a random "|Nm det|"; random values have
  gcd 1, so this can turn a FAIL into PASS.  Demonstrated (§6, T7): honest sets 0,1 of k_37 give "not (yet) a power
  of p" (set 0 has Nm det = 0); changing ONE residue of set 0 gives "PASS: the gcd is a power of p".  In span_fast.py
  the residues never left the process; here they pass through 19 jobs, files and artifacts.  Fix: (i) `need(abs(r) <=
  bound)` (would have caught T2, T6, T7 here, but not in general: 2*bound/mod can be close to 1); (ii) compute a few
  extra residues (e.g. indices K..K+3) and require the CRT value to agree with them (a single wrong residue then
  survives with probability about 1/l^4); (iii) optionally a second independent run for the decisive sets.
- **B2.** det_np has no guard on p.  The float64 path is exact only if (p-1)(2^31-1)(2^16-1) < 2^53, i.e. p <= 65
  (for p = 53: 0.812 * 2^53).  Same issue as B1 of docs/audit_span_fast.md, fixed there but not carried over.  Test:
  p = 521, random coefficients: 3/3 residues WRONG (`residue_tests.txt`).  Harmless for k_53; add `need(p <= 65)` or
  a check on (p-1)(l-1)(2^16-1) < 2^53.
- **B3.** The pipeline does not produce T or the GRH bound.  With SPAN_DUMP, span_fast2 exits before `--primes` and
  before `bound_grh` (the workflow also passes `--nogrh`); det_np `gcd` prints only "PASS: the gcd is a power of p".
  The claimed result (h < X under GRH) needs: the list T from the same certificate (cert.sha256), bound_grh on that
  T, and the link dump hash <-> certificate hash.  State how this is done (e.g. write T into the dump, or run
  span_fast2 with `--primes` before exiting) and record it.  If the gcd is a power of p > 1, the Iwasawa remark of
  span_fast.py is also missing.
- **B4.** Residue files without a header line are accepted with no check of dump or set (§6, T5: set 2's residues
  with headers removed were accepted as set 1).  Same-dump other-set residues give another valid Nm det (harmless),
  but mixed or other-dump residues give garbage (B1).  Require exactly one header as the first line, and the index
  range in it to match the lines.  Also require each line to end in a newline (a truncated last line can still parse).

**(C)**
- README.md / NOTES.md do not mention span_fast2.py / det_np.py / k53_det.yml.
- `gcd` and the workflow exit 0 also when the gcd is not a power of p; the verdict is only in the log text.  Making
  "not a power of p" a nonzero exit would make the Actions status meaningful.
- `gcd` accepts any `nmdet_*` text file with the right hash (values are trusted); `pickle.load` of the dump executes
  code (only load dumps you made).  numpy is not pinned in the workflow (no effect on exactness).
- The plan step silently drops requested sets that are not among the first 6 (`info 6`); combine then fails for
  them under `|| true`.
- det_np's set index b counts all sets; span_fast's printed "set k" counts non-skipped sets (same here, as no alive
  row is zero: rows are removed when they become empty, so the zero-row skip never triggers).

## 1. The hook (span_fast2.py)

`diff span_fast.py span_fast2.py`: only the SPAN_DUMP block after the "(b)" prints and `if g is None: sys.exit(0)`
in main.  span_fast.py at HEAD is the audited 4338050 version.
- `cand` is the same expression as span_fast.py step (c) (trace form p*sum c^2 - (sum c)^2, ties by row index);
  `cols = sorted(col)`; rows dumped for all alive rows, after the check that every row lies in the remaining columns.
- Compact conversion: per row, column indices `ci[q]` (int32, position in sorted cols) and an int64 array
  (len, p-1) if max |coef| < 2^62, else the Python lists.  Entries are reduced mod Phi_p (degree <= p-2), so
  `a[k,:len(c)] = c` fits; trailing zeros are stripped again by det_np.entries.  Zero entries are never stored.
- Dumping happens also when n = 0; det_np then refuses ("nothing to do") — conservative.
- Mathematically the order of the sets does not matter: any n rows of the lattice give a multiple of the index,
  and the column order changes det only by a sign (Nm(-1) = 1).  What matters is that the rows are the rows after
  (b): checked exactly on k_37 and k_47 (§5) against an instrumented copy of span_fast.py (`src/span_fast_ctl.py`,
  saves blk, ent, D of each set).

## 2. det_np.residue

- Evaluation: V[d, e-1] = w^(e d), e = 1..p-1; EV[:, e-1] = sum_d c_d w^(e d) = entry at x = w^e.  l prime,
  w^p = 1, w != 1, so w^e runs over all roots of Phi_p mod l; x -> w^e are ring maps A -> F_l and
  prod_e det(M_e) = Nm(det) mod l.  Nm is positive (CM field of even degree), so abs() loses nothing.
- Exactness: entries reduced to [0, l), l < 2^31 (np.mod of int64 by a positive int: nonnegative).  Vh = V >> 16
  <= 2^15 - 1, Vl <= 2^16 - 1.  Sums of nonnegative exact products, every partial sum <= final sum:
  Vl part <= 52 (2^31-1)(2^16-1) = 0.812 * 2^53, Vh part <= 0.406 * 2^53; so exact in any summation order
  (BLAS blocking, FMA).  np.mod of an exact float by l is exact.  H*65536 < 2^47 in int64; (H*2^16 + L) mod l
  equals sum c V mod l.  nmod_mat det over a prime modulus: correct (and cross-checked §5).
- Python path for |coef| >= 2^62: v % l; tested against an exact pure-Python evaluation (coefficients up to 2^200),
  also the int64 path at +-2^62 and all coefficients -1 (maximal reduced entry): 0 differences
  (`residue_tests.py`).

## 3. bound_of, nprimes_needed, primes31

Textually the same formulas as span_fast.py (bound = isqrt(num//den + 1) + 1, num = prod(ts)^(p-1),
den = (p-1)^(n(p-1)); loop `while mod <= 2*bound`), same prime sequence (start (2^31//p)*p+1, step -p, first
candidate tested after one step; fmpz.is_prime = verify.is_prime, a proven test), same w.  det_np always uses the
31-bit primes, also when entries >= 2^16 (span_fast then used 62-bit primes); correct, because entries are reduced
mod l first.  K values agree: k_37 467/557/589, k_47 1881/1980 (span_fast.py printed counts).

## 4. combine / gcd

Checks: header hash/set (when a header is present), (l, w) = primes31[k], conflicts, all of 0..K-1 present,
mod > 2*bound; indices >= K ignored; negative k ignored (ls[-1] matches but is never used).  Not checked: bound,
redundancy (B1), header presence (B4).  gcd: g = 0 -> not PASS; p-power test correct.

## 5. Reproduction

k_37 (relations/k37_1/span_cert.txt): span_fast2 dump (19 s; (a) 3832 primes, (b) 3712 pivots, 120 x 883), det_np
res in 5 pieces with overlaps (1613 residues, 3 min), combine: set 0 = 0, set 1 2916 digits, set 2 3168 digits,
gcd 1, PASS — as span.py's record.  Instrumented span_fast.py: cols, cand, rows, entries and the three values
identical (`cmp_ctl.py`: ALL EQUAL).  Independent PARI (inert l ~ 2^62, matdet over F_{l^36}, norm, CRT to
2*bound): set 1 equal (279 primes), set 2 equal (295 primes), set 0 = 0 (234 primes).
k_47 (relations/k47_1/span_cert2.txt): dump ((a) 9154 primes, (b) 9028 pivots, 126 x 904), det_np sets 0, 1
(1881 + 1980 residues): 5444 and 5841 digits, gcd 1, PASS — as span_output2.txt.  Instrumented span_fast.py: ALL EQUAL
(rows, entries, values).  Independent PARI for set 0 (941 inert primes, 27 min): equal (5444 digits).

## 6. Negative tests (`negtests.sh`, `neg_results.txt`)

T1 dropped index -> FAIL missing.  T2 one residue +1 -> ACCEPTED, |Nm det| 5198 digits (bound 5192 digits, i.e. above
the bound: unchecked).  T2b perturbed residue in an overlap -> FAIL conflict.  T3 wrong prime -> FAIL.  T4 other set
with header -> FAIL.  T5 other set without header -> ACCEPTED (gives set 2's value).  T6 truncated digit -> ACCEPTED.
T7 one residue of set 0 changed -> gcd of sets 0,1 goes from "not a power of p" to "PASS".  T8 other dump hash ->
FAIL.  Matrix entry +1 (copy of dump): residues change (5/5), dump hash changes, old residues refused.

## 7. Verdict

span_fast2 + det_np can stand in for span_fast.py's step (c): no (A); the values are those of span_fast.py and were
confirmed independently.  Before the k_53 result is used, fix or state B1 (bound check + extra residues) and B3
(how T and the GRH bound are tied to the same certificate); B2, B4 are cheap fixes.
