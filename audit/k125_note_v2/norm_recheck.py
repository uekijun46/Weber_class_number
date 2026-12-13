#!/usr/bin/env python3
"""Auditor's independent recheck of the norm test of Proposition 3.8 (second draft of paper/k125.tex) for the WHOLE
certificate, in exact integer arithmetic only (Python ints and numpy int64; no floating point numbers).

For every element alpha = c + sum_i a_i eta_i of the certificate with the stated factorization P = prod r^e:
  (1) P <= b^125 with b = |c| + 4 sum |a_i|                                   (the bound stated in the proof);
  (2) N(alpha) = s P mod l with the same sign s in {1, -1} for all primes l of a set L whose product exceeds 2 bmax^125.
L is chosen here: primes l = 1 mod 625 below 2^30 (the verifier uses primes below 2^31, descending from 2^31), so the two
sets are disjoint.  The image of eta_i under zeta -> z (z of order 625 in F_l) is sum_{delta in H} z^(2^i delta), and the
image of N(alpha) = prod_j tau^j(alpha) is prod_j (c + sum_i a_i eta_bar_(i+j)).  With (1), (2) gives |N(alpha)| = P.
All values c + sum a_i eta_bar are below 7 * 2^30 + 2 < 2^63, products of two residues below 2^60: int64 is exact.
No assert: every failed check is counted and printed; the last line gives the count.

  python3 norm_recheck.py CERT [chunk] [--neg]
With --neg (negative test), the stated norms of the first two elements are swapped and the third is multiplied by 443 (if
the result stays <= b^125, else divided by its least split prime and multiplied by 443); the test must then fail for 3
elements.
"""
import sys, hashlib, math, time
import numpy as np
from flint import fmpz

ng = 0
def check(ok, msg):
    global ng
    print(("OK  " if ok else "NG  ") + msg, flush=True)
    if not ok: ng += 1

NEG = "--neg" in sys.argv; args = [a for a in sys.argv[1:] if a != "--neg"]
fn = args[0]; chunk = int(args[1]) if len(args) > 1 else 40000
M, N = 625, 125
sha = hashlib.sha256(open(fn, "rb").read()).hexdigest()
check(sha == "7c55f2cd0ce485fb6414e9b582e5d976fd806c4b5a4812224d029a07e4fbc7fb", "certificate sha256 %s..." % sha[:16])

# H = subgroup of order 4 of (Z/625)^x, computed directly
H = [h for h in range(1, M) if math.gcd(h, M) == 1 and pow(h, 4, M) == 1]
check(len(H) == 4, "H = %s" % H)
check(all(pow(2, k, M) != 1 for k in range(1, 500)) and pow(2, 500, M) == 1, "2 is a primitive root mod 625")

cs, idx, av, P = [], [], [], []
for line in open(fn):
    if line.startswith("#") or not line.strip(): continue
    a, b_, f = line.split("|")
    c = int(a); co = [(int(t.split(":")[0]), int(t.split(":")[1])) for t in b_.split()]
    prod = 1
    for t in f.split():
        r, e = t.split("^"); prod *= int(r) ** int(e)
    cs.append(c); idx.append([i for i, _ in co]); av.append([x for _, x in co]); P.append(prod)
n = len(cs); W = max(len(x) for x in idx)
if NEG:
    P[0], P[1] = P[1], P[0]
    b2 = abs(cs[2]) + 4 * sum(abs(x) for x in av[2])
    P[2] = P[2] * 443 if P[2] * 443 <= b2 ** 125 else P[2] // min(r for r in range(7, 10 ** 7) if P[2] % r == 0 and pow(r, 4, 625) == 1) * 443
    print("negative test: norms of elements 0, 1 swapped, element 2 changed")
check(n == 407525, "number of elements %d" % n)
sa = [sum(abs(x) for x in a) for a in av]
check(max(sa) == 7 and min(sa) >= 4, "sum |a_i| between %d and %d (Remark 3.10 uses sum |a_i| <= 7)" % (min(sa), max(sa)))
check(max(abs(c) for c in cs) <= 2, "|c| <= 2")
bs = [abs(c) + 4 * s for c, s in zip(cs, sa)]
viol = sum(1 for p_, b in zip(P, bs) if p_ > b ** N)
check(viol == 0, "P <= b^125 for every element (violations: %d)" % viol)
bmax = max(bs); target = 2 * bmax ** N

# primes l = 1 mod 625 below 2^30, descending
Ls = []; l = (2 ** 30 // M) * M + 1; prod = 1
while prod <= target:
    l -= M
    if fmpz(l).is_prime(): Ls.append(l); prod *= l
K0 = len(Ls)
# two more primes as a margin (the conclusion needs only the product > 2 bmax^125)
while len(Ls) < K0 + 2:
    l -= M
    if fmpz(l).is_prime(): Ls.append(l)
check(math.prod(Ls) > target, "%d primes l = 1 mod 625 in [%d, %d], product %d bits > 2 bmax^125 (%d bits, bmax %d)"
      % (len(Ls), min(Ls), max(Ls), math.prod(Ls).bit_length(), target.bit_length(), bmax))
check(max(Ls) < 2 ** 30, "all l < 2^30 (disjoint from the verifier's primes, which lie in (2^30, 2^31))")

I = np.zeros((n, W), dtype=np.int64); A = np.zeros((n, W), dtype=np.int64)
for r in range(n):
    I[r, :len(idx[r])] = idx[r]; A[r, :len(av[r])] = av[r]
C = np.array(cs, dtype=np.int64)
okp = np.ones(n, dtype=bool); okm = np.ones(n, dtype=bool)
J = np.arange(N, dtype=np.int64)
t0 = time.time()
for l in Ls:
    # z of order 625: the LAST a in [2, 1000) (the verifier takes the first a >= 2) with a^((l-1)/625) of order 625
    z = None
    for a in range(999, 1, -1):
        y = pow(a, (l - 1) // M, l)
        if pow(y, M // 5, l) != 1: z = y; break
    check(z is not None and pow(z, M, l) == 1 and pow(z, M // 5, l) != 1, "l = %d: z of order 625" % l)
    eb = [sum(pow(z, pow(2, i, M) * h % M, l) for h in H) % l for i in range(N)]
    E2 = np.array(eb + eb, dtype=np.int64)
    Pm = np.array([p_ % l for p_ in P], dtype=np.int64); Pn = np.mod(-Pm, l)
    for s0 in range(0, n, chunk):
        s1 = min(n, s0 + chunk)
        V = np.repeat(C[s0:s1, None], N, axis=1)
        for k in range(W):
            V += A[s0:s1, k, None] * E2[I[s0:s1, k, None] + J[None, :]]
        V = np.mod(V, l)
        acc = np.ones(s1 - s0, dtype=np.int64)
        for j in range(N): acc = acc * V[:, j] % l
        okp[s0:s1] &= acc == Pm[s0:s1]; okm[s0:s1] &= acc == Pn[s0:s1]
    print("    l = %d done, %.0f s" % (l, time.time() - t0), flush=True)
bad = int(np.sum(~(okp | okm)))
check(bad == 0, "N(alpha) = +P mod every l, or = -P mod every l, for every element (failures: %d; sign +: %d, sign -: %d)"
      % (bad, int(np.sum(okp)), int(np.sum(okm & ~okp))))
print("\nNG count: %d" % ng)
