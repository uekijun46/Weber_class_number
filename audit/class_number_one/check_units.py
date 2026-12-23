# Audit of paper/class_number_one.tex, Lemma 6.2 and Lemma 6.3: an own implementation of the test, exactly as the target states it
# (tau: zeta -> zeta^(1+p), eta = tau(pi)/pi, d_j from (tau^j(eta) mod r)^((R-1)/l) = beta^(d_j), gcd of sum d_j X^j and Phi_N in F_l[X]).
# Applied to: every l of Table 5 for m = 31, ..., 47; the 89 primes with f >= 2 for m = 5^3; the 422 primes with f = 2 for m = 59
# (first 60 of them unless --all); the 528 for m = 53 (first 60 unless --all); some l = 1 mod m for m = 53, 59, 5^3, where the result of
# Lemma 6.2 (gcd) is compared with the criterion of Lemma 6.3; and l = 4013 for m = 59 (the target says the second R was needed).
# R runs over the primes = 1 mod 2 l M in increasing order (primality: sympy.isprime, a proved test below 2^64 and BPSW above; this
# audit does not prove primality of the larger R).  The primes R of the repository's programs are not read.
import sys
from sympy import isprime, primerange, n_order, primitive_root
from flint import nmod_poly

def phi_N(p, n, l):
    N = p ** n; c = [0] * (N - p ** (n - 1) + 1)
    for i in range(p): c[i * p ** (n - 1)] = 1
    return nmod_poly(c, l)

def units_mod(p, n, R):
    """v_j' = tau^j(eta) mod r for j in Z/N, r chosen by an element z of order M of F_R"""
    N = p ** n; M = p ** (n + 1)
    g0 = primitive_root(R)
    z = pow(g0, (R - 1) // M, R)
    H = [a for a in range(1, M) if a % p and pow(a, p - 1, M) == 1]
    zp = [1] * M
    for i in range(1, M): zp[i] = zp[i - 1] * z % R
    pis = []                                           # tau^k(pi) mod r
    for k in range(N):
        b = pow(1 + p, k, M); v = 1
        for a in H: v = v * (1 - zp[b * a % M]) % R
        pis.append(v)
    return [pis[(j + 1) % N] * pow(pis[j], -1, R) % R for j in range(N)], g0

def test(p, n, l, R, both=False):
    """True if the two polynomials of Lemma 6.2 are coprime.  With both=True (l = 1 mod N) also the criterion of Lemma 6.3."""
    N = p ** n
    us, g0 = units_mod(p, n, R)
    v = [pow(u, (R - 1) // l, R) for u in us]
    beta = pow(g0, (R - 1) // l, R)
    lg = {}; x = 1
    for i in range(l): lg[x] = i; x = x * beta % R
    d = [lg[w] for w in v]
    D = nmod_poly(d, l)
    res1 = (D.gcd(phi_N(p, n, l)).degree() == 0) if any(d) else False
    if not both: return res1
    th = pow(primitive_root(l), (l - 1) // N, l)
    res2 = True
    for k in range(1, N):
        if k % p == 0: continue
        w = 1
        for j in range(N): w = w * pow(v[j], pow(th, k * j, l), R) % R
        if w == 1: res2 = False; break
    return res1, res2

def first_R(p, n, l, count=1):
    M = p ** (n + 1); step = 2 * l * M; R = 1 + step; out = []
    while len(out) < count:
        if isprime(R): out.append(R)
        R += step
    return out

def exclude(p, n, l, tries=20):
    """number of primes R used until the test succeeds (1 = the least prime R works), or 0"""
    for i, R in enumerate(first_R(p, n, l, tries)):
        if test(p, n, l, R): return i + 1
    return 0

bad = []
full = "--all" in sys.argv
BOUND = {31: 445.158, 37: 10731.548, 41: 67081.618, 43: 67100.600, 47: 146459.914}
print("== m = 31, ..., 47: every odd prime l != p with l^f < B (Table 5)")
for p, B in BOUND.items():
    L = [l for l in primerange(3, int(B) + 1) if l != p and l ** n_order(l, p) < B]
    used = [exclude(p, 1, l) for l in L]
    fails = [l for l, u in zip(L, used) if u == 0]
    print("%s m=%d: %d primes, excluded: %d, needed more than the least R: %s" % ("OK      " if not fails else "MISMATCH", p, len(L), len(L) - len(fails),
          [(l, u) for l, u in zip(L, used) if u > 1]), flush=True)
    if fails: bad.append((p, fails))

def f_ge2(m, p, B):
    out = []
    for l in primerange(3, int(B ** 0.5) + 2):
        if l != p:
            f = n_order(l, m)
            if f >= 2 and l ** f < B: out.append(l)
    return out

print("== m = 5^3: the 89 primes with f in {2, 4} (Lemma 6.2 with N = 125)")
L = f_ge2(125, 5, 9.5691e9)
used = [exclude(5, 3, l) for l in L]
fails = [l for l, u in zip(L, used) if u == 0]
print("%s m=125: %d primes, excluded: %d, needed more than the least R: %s" % ("OK      " if (len(L) == 89 and not fails) else "MISMATCH", len(L), len(L) - len(fails), [(l, u) for l, u in zip(L, used) if u > 1]), flush=True)
if fails or len(L) != 89: bad.append((125, fails))

for p, B, want in ((59, 7.6823020e10, 422), (53, 1e11, 528)):
    L = f_ge2(p, p, B); L0 = L if full else L[:60]
    used = [exclude(p, 1, l) for l in L0]
    fails = [l for l, u in zip(L0, used) if u == 0]
    print("%s m=%d: %d primes with f >= 2, tested %d of them, excluded: %d, needed more than the least R: %s" % ("OK      " if (len(L) == want and not fails) else "MISMATCH", p, len(L), len(L0),
          len(L0) - len(fails), [(l, u) for l, u in zip(L0, used) if u > 1]), flush=True)
    if fails or len(L) != want: bad.append((p, fails))

print("== l = 1 mod m: Lemma 6.2 (gcd) against Lemma 6.3 (products), least prime R")
for p, n in ((53, 1), (59, 1), (5, 3)):
    N = p ** n; L = [l for l in primerange(3, 60000 if n == 1 else 40000) if l % N == 1][:40]
    agree = 0; passed = 0
    for l in L:
        r1, r2 = test(p, n, l, first_R(p, n, l)[0], both=True)
        agree += (r1 == r2); passed += r1
    ok = (agree == len(L))
    print("%s m=%d: %d primes l (from %d to %d): the two criteria agree for %d, the test succeeds with the least R for %d" % ("OK      " if ok else "MISMATCH", N, len(L), L[0], L[-1], agree, passed), flush=True)
    if not ok: bad.append((N, "6.3"))

print("== m = 59, l = 4013")
Rs = first_R(59, 1, 4013, 3)
res = [test(59, 1, 4013, R, both=True) for R in Rs]
print("   primes R = 1 mod 2*4013*59^2: %s; (Lemma 6.2, Lemma 6.3) for each: %s" % (Rs, res))
ok = (res[0] == (False, False)) and (res[1] == (True, True))
print("%s m=59, l=4013: the test fails with the least R and succeeds with the second one" % ("OK      " if ok else "MISMATCH"))
if not ok: bad.append((59, 4013))

print("failed checks:", bad if bad else "none")
sys.exit(1 if bad else 0)
