#!/usr/bin/env python3
"""Structural check, written from the note (Definition 2.4, Section 6.2) and independent of lindiv/*.py, of the certificate
files for l < 10^6 that are in the repository (p = 5, 7, 11, 13), and of the class files for Section 6.4:
 every odd prime l != p in the range exactly once; s, f, T = n_p(l) as defined in the note; R and every R' prime,
 = 1 mod 2 l p^T, with (2 l p^T)^2 > R (so that the Pocklington criterion applies) and a Pocklington witness found here;
 exceptional layers in [1, T).   The gcd condition of Lemma 2.2 is recomputed only for a few hundred lines with small s
 (own implementation, same rule for zeta as stated in lindiv/README.md: first x = 2, 3, ... with z = x^((R-1)/p^T) of exact
 order p^T, zeta = z^(p^(T-n-1)) for layer n)."""
import sys, gzip, random
import gmpy2
from gmpy2 import mpz
from sympy import primerange
from flint import nmod_poly
from common import sf, n_large, delta_group

def pocklington(R, l, p, T):
    """R - 1 = F * U with F = 2 l p^T fully factored and F^2 > R: R is prime if some a has a^(R-1) = 1 and
       gcd(a^((R-1)/q) - 1, R) = 1 for q in {2, l, p}"""
    Fp = 2 * l * p ** T
    if (R - 1) % Fp or Fp * Fp <= R: return False
    for q in {2, l, p}:
        ok = False
        for a in range(2, 2000):   # (first run used a < 60 and missed l = 210527, whose smallest witness for q = 2 is 71)
            if gmpy2.powmod(a, R - 1, R) != 1: return False
            if gmpy2.gcd(gmpy2.powmod(a, (R - 1) // q, R) - 1, R) == 1: ok = True; break
        if not ok: return False
    return True

def gcd_condition(p, l, s, n, T, R):
    M = p ** (n + 1); r = min(n, s); g = p + 1
    x = 2
    while True:
        z = gmpy2.powmod(x, (R - 1) // p ** T, R)
        if gmpy2.powmod(z, p ** (T - 1), R) != 1: break
        x += 1
    zeta = gmpy2.powmod(z, p ** (T - n - 1), R)
    y = 2
    while True:
        om = gmpy2.powmod(y, (R - 1) // l, R)
        if om != 1: break
        y += 1
    logt = {}; w = mpz(1)
    for k in range(l): logt[int(w)] = k; w = w * om % R
    Delta = delta_group(p, M)
    d = []
    for j in range(p ** r):
        t = pow(g, p ** (n - r) * j, M); num = den = mpz(1)
        for dl in Delta:
            num = num * (1 - gmpy2.powmod(zeta, g * t * dl % M, R)) % R
            den = den * (1 - gmpy2.powmod(zeta, t * dl % M, R)) % R
        d.append(logt[int(gmpy2.powmod(num * gmpy2.invert(den, R) % R, (R - 1) // l, R))])
    cf = [0] * ((p - 1) * p ** (r - 1) + 1)
    for i in range(p): cf[i * p ** (r - 1)] = 1
    return nmod_poly(cf, l).gcd(nmod_poly(d, l)).degree() == 0

def run(p, files, want, label, nsample):
    seen = {}; bad = []; layers = 0; exc = 0; lines = []
    for fn in files:
        for ln in (gzip.open(fn, "rt") if fn.endswith(".gz") else open(fn)):
            t = ln.split()
            if not t: continue
            l, s, f, T = map(int, t[:4]); R = int(t[4])
            if l in seen: bad.append(("duplicate", l))
            seen[l] = 1
            if (s, f) != sf(p, l) or T != n_large(p, l, s): bad.append(("s, f or T", l)); continue
            ex = {}
            for e in t[5:]:
                a, b = e.split(":"); a = int(a); b = int(b)
                if not 1 <= a < T or a in ex: bad.append(("exception", l))
                ex[a] = b
            for RR in [R] + list(ex.values()):
                if not pocklington(mpz(RR), l, p, T): bad.append(("R", l))
            layers += T - 1; exc += len(ex); lines.append((l, s, f, T, R, ex))
    missing = [q for q in want if q not in seen]; extra = [q for q in seen if q not in want]
    random.seed(20261209)
    cand = [x for x in lines if x[0] < 3000 and p ** x[1] <= 200] if nsample else []
    smp = random.sample(cand, min(nsample, len(cand))); nl = 0; fail = 0
    for l, s, f, T, R, ex in smp:
        for n in range(1, T):
            nl += 1
            if not gcd_condition(p, l, s, n, T, mpz(ex.get(n, R))): fail += 1
    print(f"{label}: lines {len(seen)}, expected primes {len(want)}, missing {len(missing)}, unexpected {len(extra)}, problems {len(bad)} {bad[:3]}, "
          f"layers {layers}, exceptional entries {exc}; gcd condition recomputed on {len(smp)} lines / {nl} layers, failures {fail}")

L = "../../lindiv/"
pr6 = set(primerange(3, 10 ** 6))
run(5, [L + "out/u_0.txt", L + "out/u_1.txt"], pr6 - {5}, "p=5  l<10^6", 12)
run(7, [L + "out7/u_a.txt", L + "out7/u_b0.txt", L + "out7/u_b1.txt"], pr6 - {7}, "p=7  l<10^6", 8)
run(11, [L + "out11/u_0.txt", L + "out11/u_1.txt"], pr6 - {11}, "p=11 l<10^6", 3)
run(13, [L + "out13/u_0.txt", L + "out13/u_1.txt"], pr6 - {13}, "p=13 l<10^6", 3)
if "--classes" in sys.argv:
    w = {q for q in primerange(10 ** 6, 220_000_000) if q % 25 == 24 and q % 125 != 124}
    run(5, [L + f"out/c24{x}_{i}.txt.gz" for x in ("", "x") for i in (0, 1)], w, "p=5 class (2,2), 10^6<l<2.2e8", 0)
