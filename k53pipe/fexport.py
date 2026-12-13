#!/usr/bin/env python3
# Fast export (untrusted search data -> certificate for span.py).  Same input, output and semantics as span_export.py:
#   python3 fexport.py p OUT FILE [FILE ...] [--Y bound of the factor base] [--check auto|full] [--stats]
# Output: the same lines in the same order as span_export.py (see NOTES.md for the argument and the tests).
#
# span_export.py keeps the relations that (1) have no large prime occurring only once among all relations read,
# (2) factor completely over p, their large primes and the split primes < Y, (3) pass the ideal check (for every prime
# q != p of the factorization, exactly k_q of the p conjugates vanish modulo one prime above q), and then (4) applies the
# removal of singletons and of "pairs" (two primes occurring only in the same two rows).  The result of (4) is the largest
# subset S with every prime occurring >= 2 times in S and no two primes occurring exactly in the same two rows of S; this
# property is closed under unions, so S does not depend on the order of the removal steps, and S(B) = S(A) whenever
# S(A) <= B <= A.  This program uses that twice:
#   - it first takes the 2-core of the rows with respect to their large primes only (a superset of S), and factors only
#     those rows over the factor base;
#   - it runs the ideal check only on the rows of S(rows that factor), then computes S again on the rows that pass.
# The ideal check: if k_q = 1, then exactly one of the p prime ideals above the split prime q contains the element
# (v_q(N alpha) = sum of the valuations at the p primes above q, residue degree 1), so the check passes for every
# choice of the prime above q.  With --check auto (default) only exponents k_q >= 2 are checked (by F.periods_mod, as in
# span_export.py); --check full checks every prime as span_export.py does (slow; for tests).
import sys, time, random
import numpy as np
sys.path.insert(0, __file__.rsplit("/", 1)[0] if "/" in __file__ else ".")
from k53fast import load, lps, split_primes, lp_labels, strip_p_lp, FBDivisors, factor_fb, core_singleton, core_smax

def main():
    args = sys.argv[1:]; Y = 10 ** 6; check = "auto"; stats = False
    if "--Y" in args: k = args.index("--Y"); Y = int(float(args[k + 1])); del args[k:k + 2]
    if "--check" in args: k = args.index("--check"); check = args[k + 1]; del args[k:k + 2]
    if "--stats" in args: args.remove("--stats"); stats = True
    if check not in ("auto", "full"): raise SystemExit("--check auto|full")
    p, out = int(args[0]), args[1]; T0 = time.time()
    log = (lambda *a: print("[%6.1f s]" % (time.time() - T0), *a, file=sys.stderr, flush=True)) if stats else (lambda *a: None)
    rels = load(args[2:]); log("read %d relations" % len(rels))
    # (1) large primes occurring only once among all relations read
    cnt = {}
    for r in rels:
        for l in lps(r[3]): cnt[l] = cnt.get(l, 0) + 1
    idx = [i for i, r in enumerate(rels) if all(cnt[l] >= 2 for l in lps(r[3]))]
    log("after the large-prime count filter: %d" % len(idx))
    # 2-core with respect to the large primes that divide |N| (a subset of the primes of each row): superset of S
    lab = [lp_labels(rels[i], p) for i in idx]
    alive = core_singleton(lab)
    idx = [i for i, a in zip(idx, alive) if a]
    log("large-prime 2-core: %d rows" % len(idx))
    # (2) factorization
    fb = split_primes(p, Y); fbd = FBDivisors(fb)
    stripped = [strip_p_lp(rels[i][2], rels[i][3], p) for i in idx]
    facs = factor_fb([y for y, f in stripped], fbd)
    rows = []                                    # (index into rels, fac)
    for i, (y, f0), f1 in zip(idx, stripped, facs):
        if f1 is None: continue
        f = dict(f0)
        for q, k in f1.items(): f[q] = f.get(q, 0) + k
        rows.append((i, f))
    log("factored: %d rows" % len(rows))
    sets = [[q for q in f if q != p] for i, f in rows]
    S = core_smax(sets)
    log("S(rows that factor): %d rows" % int(S.sum()))
    # (3) ideal check on the rows of S
    from field import Field
    F = Field(p, 1); N = F.N; rnd = random.Random(1); Rq = {}
    def ok(i, f):
        c, coef = rels[i][0], rels[i][1]
        for q, k in f.items():
            if q == p or (check == "auto" and k == 1): continue
            if q not in Rq: Rq[q] = F.periods_mod(q, rnd)
            R = Rq[q]
            if sum(1 for j in range(N) if (c + sum(a * R[(i_ + j) % N] for i_, a in coef)) % q == 0) != k: return False
        return True
    passed = np.array([bool(S[t]) and ok(*rows[t]) for t in range(len(rows))], dtype=bool)
    nfail = int(S.sum() - passed.sum())
    S2 = core_smax(sets, passed) if nfail else passed
    log("ideal check: %d rows of S fail (primes checked: %d); final %d rows" % (nfail, len(Rq), int(S2.sum())))
    with open(out, "w") as fo:
        fo.write("# field %d 1\n# relations for span.py: c | i:a ... | factorization of |N(c + sum a_i eta_i)|\n" % p)
        for t in np.nonzero(S2)[0]:
            i, fac = rows[t]; c, coef = rels[i][0], rels[i][1]
            fo.write("%d | %s | %s\n" % (c, " ".join("%d:%d" % (i_, a) for i_, a in coef), " ".join("%d^%d" % (q, k) for q, k in sorted(fac.items()))))
    print("relations read %d, written %d" % (len(rels), int(S2.sum())))

if __name__ == "__main__": main()
