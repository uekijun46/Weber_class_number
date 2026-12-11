#!/usr/bin/env python3
"""For every line with a second prime (n:R2) in the certificate files that are in the repository,
decide with the auditor's own code, for the exceptional layer n and the MAIN prime R (zeta rule of the files):
  - does the condition of Lemma 2.3 (k = 0 in the shift form) hold?
  - does the gcd condition of Lemma 2.2 hold (shift form over all k; equivalent to the gcd)?
and for the second prime R2: does the gcd condition hold?
Purpose: check the sentence of Section 6.2 "For a few layers, the condition of Lemma 2.2 does not hold with R;
for such a layer, the line contains another prime" and the sentence after Lemma 2.3.
Layers with p^r > 625 are not checked (too slow in this form); they are counted separately.
"""
import gzip, sys
from gmpy2 import mpz, powmod, invert
from flint import nmod_poly

FILES = {5: ["lindiv/out/u_0.txt", "lindiv/out/u_1.txt", "lindiv/out/c24_0.txt.gz", "lindiv/out/c24_1.txt.gz",
             "lindiv/out/c24x_0.txt.gz", "lindiv/out/c24x_1.txt.gz"],
         7: ["lindiv/out7/u_a.txt", "lindiv/out7/u_b0.txt", "lindiv/out7/u_b1.txt",
             "lindiv/out7/c26_0.txt.gz", "lindiv/out7/c26_1.txt.gz"],
         11: ["lindiv/out11/u_0.txt", "lindiv/out11/u_1.txt"],
         13: ["lindiv/out13/u_0.txt", "lindiv/out13/u_1.txt"]}


def opn(fn):
    return gzip.open(fn, "rt") if fn.endswith(".gz") else open(fn)


def zeta_top(p, R, top):
    x = 2
    while True:
        z = powmod(x, (R - 1) // p ** top, R)
        if powmod(z, p ** (top - 1), R) != 1:
            return z
        x += 1


def units_u(p, R, ell, s, n, zeta):
    M = p ** (n + 1); r = min(n, s); g = p + 1
    Delta = sorted(set(pow(t, p ** n, M) for t in range(1, p)))
    ex = (R - 1) // ell
    out = []
    for j in range(p ** r):
        c = pow(g, j * p ** (n - r), M)
        num = mpz(1); den = mpz(1)
        for d in Delta:
            num = num * (1 - powmod(zeta, g * d * c % M, R)) % R
            den = den * (1 - powmod(zeta, d * c % M, R)) % R
        out.append(powmod(num * invert(den, R) % R, ex, R))
    return out


def shift(p, R, ell, r, u):
    X = nmod_poly([0, 1], ell)
    phi = (X ** (p ** r) - 1) // (X ** (p ** (r - 1)) - 1)
    xm1 = X ** (p ** r) - 1
    N = p ** r
    k0 = True; allk = True
    for P, e in phi.factor()[1]:
        a = [int(c) for c in (xm1 // P).coeffs()]
        found = False
        for k in range(N):  # stop at the first k with a product != 1 (enough for the gcd condition)
            prod = mpz(1)
            for j, aj in enumerate(a):
                if aj:
                    prod = prod * powmod(u[(j + k) % N], aj, R) % R
            if prod != 1:
                found = True
                break
            if k == 0:
                k0 = False
        if not found:
            k0 = False
        allk = allk and found
    return k0, allk


for p, fns in FILES.items():
    for fn in fns:
        cnt = {}
        with opn(fn) as fh:
            for ln in fh:
                t = ln.split()
                if len(t) <= 5:
                    continue
                ell, s, f, top, R = (int(x) for x in t[:5])
                for w in t[5:]:
                    n, R2 = (int(x) for x in w.split(":"))
                    r = min(n, s)
                    if p ** r > 625:
                        key = ("p^r>625: not checked",)
                        cnt[key] = cnt.get(key, 0) + 1
                        continue
                    res = []
                    for Rr in (mpz(R), mpz(R2)):
                        zeta = powmod(zeta_top(p, Rr, top), p ** (top - n - 1), Rr)
                        res.append(shift(p, Rr, ell, r, units_u(p, Rr, ell, s, n, zeta)))
                    key = (s <= 2, res[0][0], res[0][1], res[1][1])
                    print(f"   {fn} ell={ell} s={s} n={n}: main R Lemma2.3={res[0][0]} gcd={res[0][1]}; second R gcd={res[1][1]}", flush=True)
                    cnt[key] = cnt.get(key, 0) + 1
        for key, c in sorted(cnt.items(), key=str):
            if len(key) == 1:
                print(f"p={p} {fn}: {key[0]} -> {c} layers"); continue
            print(f"p={p} {fn}: s<=2={key[0]}  main R: Lemma2.3={key[1]} gcd={key[2]};  second R: gcd={key[3]}  -> {c} layers")
        if not cnt:
            print(f"p={p} {fn}: no second primes")
        sys.stdout.flush()
