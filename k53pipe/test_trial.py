#!/usr/bin/env python3
# Test on the k_53 trial data (15,379 relations): fexport's factorization = span_export.factor for EVERY relation, and the
# ideal check with --check auto = the full check (span_export.py's) on a random sample of rows.
import sys, glob, random, time
sys.path.insert(0, __file__.rsplit("/", 1)[0] if "/" in __file__ else ".")
import flint
from field import Field
from k53fast import load, lps, split_primes, strip_p_lp, FBDivisors, factor_fb
p = 53; F = Field(p, 1); N = F.N; Y = 10 ** 6
rels = load(sys.argv[1:])
fb_orig = [q for q in range(2, Y) if F.split(q) and flint.fmpz(q).is_prime()]
fb = split_primes(p, Y); print("factor base identical:", fb == fb_orig, len(fb))
def factor(x, lp, primes):                       # span_export.py, verbatim
    fac = {}
    for r in [p] + list(lps(lp)):
        while x % r == 0: x //= r; fac[r] = fac.get(r, 0) + 1
    for q in primes:
        if x == 1: break
        while x % q == 0: x //= q; fac[q] = fac.get(q, 0) + 1
    return fac if x == 1 else None
t = time.time(); A = [factor(r[2], r[3], fb_orig) for r in rels]; t1 = time.time() - t
t = time.time()
st = [strip_p_lp(r[2], r[3], p) for r in rels]; fs = factor_fb([y for y, f in st], FBDivisors(fb))
B = []
for (y, f0), f1 in zip(st, fs):
    if f1 is None: B.append(None); continue
    f = dict(f0); f.update(f1); B.append(f)
t2 = time.time() - t
print("factorizations identical for all %d relations: %s  (span_export.factor %.1f us/rel, numpy %.1f us/rel)" % (len(rels), A == B, t1 / len(rels) * 1e6, t2 / len(rels) * 1e6))
rnd = random.Random(1); Rq = {}
def count_ok(c, coef, fac, auto):
    for q, k in fac.items():
        if q == p or (auto and k == 1): continue
        if q not in Rq: Rq[q] = F.periods_mod(q, rnd)
        R = Rq[q]
        if sum(1 for j in range(N) if (c + sum(a * R[(i + j) % N] for i, a in coef)) % q == 0) != k: return False
    return True
smp = random.Random(2).sample(range(len(rels)), int(sys.argv[0] and 1500))
dis = sum(1 for i in smp if A[i] is not None and count_ok(rels[i][0], rels[i][1], A[i], True) != count_ok(rels[i][0], rels[i][1], A[i], False))
nfail = sum(1 for i in smp if A[i] is not None and not count_ok(rels[i][0], rels[i][1], A[i], False))
nk2 = sum(1 for i in smp if A[i] is not None and any(k > 1 for q, k in A[i].items() if q != p))
print("ideal check on %d random rows (%d with an exponent >= 2, %d fail the full check): auto and full disagree on %d rows" % (len(smp), nk2, nfail, dis))
