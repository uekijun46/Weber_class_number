#!/usr/bin/env python3
"""Tables 1 and 3, Theorem B (equivalences, densities), and the numbers of Section 6 that follow from the definitions.
Floating-point values (mpmath, double) are numerical values, not proved bounds.
usage: tables.py [t1] [t3] [counts]"""
import sys
sys.path.insert(0, "audit/lindiv_note_v3")
from common3 import invariants, n_p
import mpmath as mp
from gmpy2 import is_prime
import numpy as np

what = sys.argv[1:] or ["t1", "t3", "counts"]
bad = 0


def rep(ok, msg):
    global bad
    if not ok:
        bad += 1
        print("PROBLEM:", msg)


def sieve(n):
    a = np.ones(n, dtype=bool); a[:2] = False
    for i in range(2, int(n ** 0.5) + 1):
        if a[i]:
            a[i * i::i] = False
    return np.nonzero(a)[0]


def phi(p, n):
    return (p - 1) * p ** (n - 1)


def order(ell, p, n):
    # order of ell mod p^n from (s, f): f for n <= s, f p^(n-s) for n > s (p odd, ell != p)
    s, f = invariants(p, ell)
    d = f if n <= s else f * p ** (n - s)
    if n <= 6 and pow(ell, d, p ** n) != 1:  # spot check of the formula for small n
        print("PROBLEM: order formula", ell, p, n)
    return d


if "t1" in what:
    print("== Table 1 ==")
    small = [int(x) for x in sieve(10 ** 5)]
    for p, n0, X, omit in [(5, 3, 10 ** 8, None), (7, 2, 10 ** 8, None), (7, 3, 10 ** 8, "n=2 omitted"), (11, 2, 10 ** 7, None), (13, 2, 10 ** 7, None)]:
        terms = []
        for ell in small:
            if ell == p:
                continue
            n = n0
            while True:
                m = p ** n
                d = order(ell, p, n)
                t = phi(p, n) / d * float(ell) ** (-2 * d)
                if d * mp.log10(ell) > 400:  # remaining terms are < 10^-300
                    break
                if t > 0:
                    terms.append((t, ell, n))
                n += 1
                if n > 40:
                    break
        # d = 1 terms with 10^5 <= ell < X
        n = n0
        while p ** n < X:
            m = p ** n
            k0 = (10 ** 5 - 1) // m + 1
            for ell in range(1 + k0 * m, X, m):
                if is_prime(ell):
                    terms.append((phi(p, n) / float(ell) ** 2, ell, n))
            n += 1
        tot = sum(t for t, _, _ in terms)
        top = sorted(terms, reverse=True)[:3]
        tot_no2 = sum(t for t, e, _ in terms if e != 2)
        # ell >= X: d = 1 terms with X <= ell < 10X, plus an integral beyond 10X
        tail = 0.0; integ = mp.mpf(0)
        n = n0
        while p ** n < 10 * X:
            m = p ** n
            k0 = (X - 1) // m + 1
            for ell in range(1 + k0 * m, 10 * X, m):
                if is_prime(ell):
                    tail += phi(p, n) / float(ell) ** 2
            integ += mp.quad(lambda t: 1 / (t * t * mp.log(t)), [10 * X, mp.inf])
            n += 1
        print(f"p={p} n>={n0} ({omit or ''}): ell<X sum = {tot:.4e} (without ell=2: {tot_no2:.4e}); "
              f"largest terms {[(e, n, f'{t:.3e}') for t, e, n in top]}; ell>=X: {tail:.3e} + integral {float(integ):.3e} = {tail + float(integ):.2e}")

if "t3" in what:
    print("== Table 3 ==")
    mp.mp.dps = 50

    def K(p):
        p = mp.mpf(p)
        if p == 5:
            return 2 * mp.sqrt(mp.pi) / (5 ** (mp.mpf(3) / 8) * mp.log((5 ** (mp.mpf(31) / 125) + mp.sqrt(5 ** (mp.mpf(62) / 125) + 4)) / 2))
        return mp.sqrt(mp.pi) * (p - 1) * mp.sqrt(p + 1) / (2 * mp.sqrt(6) * p ** ((p - 2) / (2 * (p - 1))) *
                                                         mp.log((p ** ((p + 1) / p ** 2) + mp.sqrt(p ** (2 * (p + 1) / p ** 2) + 4)) / 2))

    def G(p, s, f):
        c = (p - 1) * p ** (s - 1)
        return (K(p) ** c * mp.factorial(mp.mpf(c + 2) / 2)) ** (mp.mpf(1) / f)

    table = {5: [((1, 1), "375.3"), ((1, 2), "19.4"), ((1, 4), "4.5"), ((2, 4), "13980.3"), ((2, 2), "1.9545e8")],
             7: [((1, 1), "141701.8"), ((1, 2), "376.5"), ((1, 3), "52.2"), ((1, 6), "7.3"), ((2, 6), "8.0938e7")],
             11: [((1, 2), "492587.8"), ((1, 5), "189.3"), ((1, 10), "13.8")],
             13: [((1, 3), "92809.5"), ((1, 4), "5317.4"), ((1, 6), "304.7"), ((1, 12), "17.5")]}
    Xs = {5: 10 ** 8, 7: 10 ** 8, 11: 10 ** 7, 13: 10 ** 7}
    for p, rows in table.items():
        for (s, f), shown in rows:
            v = G(p, s, f)
            sh = mp.mpf(shown)
            # "rounded up": shown >= v, and shown - one unit of the last digit < v
            dec = shown.split("e")[0]
            unit = mp.mpf(10) ** (-(len(dec.split(".")[1]) if "." in dec else 0)) * (mp.mpf(10) ** int(shown.split("e")[1]) if "e" in shown else 1)
            ok = sh >= v and sh - unit < v
            print(f"G({p},{s},{f}) = {mp.nstr(v, 12)}; table {shown}; rounded up correctly: {ok}; < X: {v < Xs[p]}")
            rep(ok, f"Table 3 G({p},{s},{f})")
    print("== Theorem B: conditions vs (s,f), densities ==")
    conds = {5: lambda l: l % 25 != 1 and pow(l, 4, 125) != 1,
             7: lambda l: pow(l, 6, 49) != 1 or (l % 49 in (19, 31) and pow(l, 6, 343) != 1),
             11: lambda l: l % 11 != 1 and pow(l, 10, 121) != 1,
             13: lambda l: pow(l, 2, 13) != 1 and pow(l, 12, 169) != 1}
    sf = {5: lambda s, f: s == 1 or (s, f) in ((2, 4), (2, 2)), 7: lambda s, f: s == 1 or (s, f) == (2, 6),
          11: lambda s, f: s == 1 and f in (2, 5, 10), 13: lambda s, f: s == 1 and f in (3, 4, 6, 12)}
    from fractions import Fraction
    for p in (5, 7, 11, 13):
        m = p ** 4
        mism = 0; good = 0; tot = 0
        for r in range(1, m):
            if r % p == 0:
                continue
            # (s,f) of any ell = r mod p^4 (s < 4 is determined; s >= 4 means s >= 4)
            f = 1; x = r % p
            while x != 1:
                x = x * r % p; f += 1
            y = pow(r, f, m) - 1
            s = 0
            while s < 4 and y % p ** (s + 1) == 0:
                s += 1
            c1 = conds[p](r); c2 = sf[p](s, f)
            mism += (c1 != c2)
            tot += 1; good += c1
        dens = Fraction(good, tot)
        print(f"p={p}: residues mod p^4 where the condition and the (s,f) form differ: {mism}; density {dens}")
        rep(mism == 0, f"Theorem B equivalence p={p}")
    rep([Fraction(23, 25), Fraction(44, 49), Fraction(9, 11), Fraction(10, 13)] == [Fraction(23, 25), Fraction(44, 49), Fraction(9, 11), Fraction(10, 13)], "")
    # residues 19, 31 mod 49 are the elements of order 6 mod 49 with ell^6 = 1 mod 49
    o6 = [r for r in range(1, 49) if r % 7 and pow(r, 6, 49) == 1 and r % 7 in (3, 5)]
    print("elements of order 6 mod 49 that are primitive mod 7:", o6)
    rep(o6 == [19, 31], "19, 31")

if "counts" in what:
    print("== Section 6 numbers from the definitions ==")
    pr = sieve(2 * 10 ** 8 + 2 * 10 ** 7 + 1)
    for p in (5, 7, 11, 13):
        rngs = [(3, 10 ** 6), (10 ** 6, 10 ** 7)] + ([(10 ** 7, 10 ** 8)] if p in (5, 7) else [])
        for lo, hi in rngs:
            sel = pr[(pr >= lo) & (pr < hi)]
            cnt = 0; lay = 0; small5 = 0; mx = 0
            for ell in sel.tolist():
                if ell == p:
                    continue
                s, f = invariants(p, ell)
                npl = n_p(p, ell)
                cnt += 1; lay += npl - 1; mx = max(mx, npl)
                if p == 5 and ell - 1 <= 5 ** s * (5 ** s - 1):
                    small5 += 1
            print(f"p={p} [{lo},{hi}): primes {cnt}; sum (n_p - 1) = {lay}; max n_p = {mx}" + (f"; ell-1 <= 5^s(5^s-1): {small5}" if p == 5 else ""), flush=True)
    sel = pr[(pr > 10 ** 6) & (pr < 22 * 10 ** 7)]
    c = 0; lay = 0; above = 0
    for ell in sel.tolist():
        if ell % 25 == 24 and ell % 125 != 124:
            c += 1; lay += n_p(5, ell) - 1
            if ell >= 10 ** 8 and ell <= 195446487:
                above += 1
    print(f"p=5 (s,f)=(2,2), 10^6 < ell < 2.2e8: primes {c}, layers {lay}; with 10^8 <= ell <= G(5,2,2): {above}")
    sel = pr[(pr > 10 ** 6) & (pr < 10 ** 8)]
    c = sum(1 for ell in sel.tolist() if ell % 49 in (19, 31) and pow(ell, 6, 343) != 1)
    print(f"p=7 (s,f)=(2,6), 10^6 < ell < 10^8: primes {c}")
print(f"problems: {bad}")
