#!/usr/bin/env python3
"""B6: Morisawa-Okazaki constants G(5,s,f), G(7,s,f) with the formulas of lindiv/README.md (Corollary B) and
lindiv/README_p7.md (Corollary B7); counts of primes below them in the remaining classes (order of magnitude)."""
from mpmath import mp, mpf, sqrt, pi, log, factorial, li
mp.dps = 40
def G5(s, f):
    c = 4 * 5 ** (s - 1)
    a = 2 * sqrt(pi) / (mpf(5) ** (mpf(3) / 8) * log((mpf(5) ** (mpf(31) / 125) + sqrt(mpf(5) ** (mpf(62) / 125) + 4)) / 2))
    return (a ** c * factorial((c + 2) // 2)) ** (mpf(1) / f)
def K(p):
    p = mpf(p)
    return sqrt(pi) * (p - 1) * sqrt(p + 1) / (2 * sqrt(6) * p ** ((p - 2) / (2 * (p - 1))) *
           log((p ** ((p + 1) / p ** 2) + sqrt(p ** (2 * (p + 1) / p ** 2) + 4)) / 2))
def G7(s, f):
    c = 6 * 7 ** (s - 1)
    return (K(7) ** c * factorial((c + 2) // 2)) ** (mpf(1) / f)
print("sanity: G(5,1,1)", G5(1, 1), "G(5,2,4)", G5(2, 4), "G(5,2,2)", G5(2, 2))
print("sanity: G(7,1,1)", G7(1, 1), "G(7,2,6)", G7(2, 6))
g51 = G5(2, 1); g73 = G7(2, 3)
print("G(5,2,1) =", mp.nstr(g51, 6), "  G(7,2,3) =", mp.nstr(g73, 6))
# classes: p=5, (s,f)=(2,1): ell = 1 mod 25, != 1 mod 125: 4 of the 100 classes mod 125; all remaining (s>=3 or (2,1)): 8/100
# p=7, (s,f)=(2,3): 12 of the 294 classes mod 343
for name, G, dens in (("p=5 (2,1)", g51, mpf(4) / 100), ("p=5 all remaining (8%)", g51, mpf(8) / 100),
                      ("p=7 (2,3)", g73, mpf(12) / 294)):
    print(f"{name}: about {mp.nstr(li(G) * dens, 3)} primes below G (li(G) = {mp.nstr(li(G), 3)})")
# class sizes, by enumeration
c51 = sum(1 for x in range(125) if x % 5 and x % 25 == 1 and x % 125 != 1)
c73 = 0
for x in range(343):
    if x % 7 == 0: continue
    f = next(k for k in range(1, 7) if pow(x, k, 7) == 1)
    v = 0; y = pow(x, f, 7 ** 4) - 1
    # v_7(x^f - 1) restricted to mod 343: s = 2 means x^f = 1 mod 49, != 1 mod 343
    if f == 3 and pow(x, 3, 49) == 1 and pow(x, 3, 343) != 1: c73 += 1
print("class counts:", c51, "/100 (mod 125);", c73, "/294 (mod 343)")
