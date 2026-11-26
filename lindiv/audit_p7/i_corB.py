#!/usr/bin/env python3
"""Corollary B7 (p = 7) and the extension of Corollary B (p = 5): residue classes, densities, constants G.
The formulas for G are those QUOTED in README_p7.md section 1 (p = 7) and docs/audit_lindiv.md section 3.6 (p = 5);
they are not verified against the typeset paper here."""
from mpmath import mp, mpf, sqrt, log, pi, factorial
from math import gcd
import numpy as np
from common import params
mp.dps = 50

# --- p = 7: condition ell^6 != 1 mod 49  <=>  s = 1
units49 = [a for a in range(1, 49) if a % 7]
good = [a for a in units49 if pow(a, 6, 49) != 1]
print(f"p=7: units mod 49: {len(units49)}, with a^6 != 1: {len(good)}  -> density {len(good)}/{len(units49)}")
N = 10 ** 6
sv = np.ones(N, dtype=bool); sv[:2] = False
for i in range(2, 1001):
    if sv[i]:
        sv[i * i::i] = False
primes = [int(q) for q in np.nonzero(sv)[0]]
bad = 0; cnt = 0; sf = {}
for l in primes:
    if l == 7:
        continue
    s, f = params(7, l)
    sf[(s, f)] = sf.get((s, f), 0) + 1
    c = pow(l, 6, 49) != 1
    cnt += c
    if c != (s == 1):
        bad += 1
print(f"p=7: primes != 7 below 10^6: {len(primes)-1}; condition <=> s=1 violated: {bad}; satisfying: {cnt} ({100*cnt/(len(primes)-1):.3f} %)")
print("p=7: (s,f) counts of odd primes != 7 below 10^6:", {k: v - (1 if k == params(7, 2) else 0) for k, v in sorted(sf.items())})

def K(p):
    return sqrt(pi) * (p - 1) * sqrt(p + 1) / (2 * sqrt(6) * mpf(p) ** (mpf(p - 2) / (2 * (p - 1)))
            * log((mpf(p) ** (mpf(p + 1) / p ** 2) + sqrt(mpf(p) ** (mpf(2 * (p + 1)) / p ** 2) + 4)) / 2))
def G7(s, f):
    c = 6 * 7 ** (s - 1)
    return (K(7) ** c * factorial((c + 2) // 2)) ** (mpf(1) / f)
print("K_7 =", mp.nstr(K(7), 15))
for f in (1, 2, 3, 6):
    print(f"G(7,1,{f}) = {mp.nstr(G7(1, f), 12)}")
print("G(7,1,1) < 141703:", G7(1, 1) < 141703, "  largest prime below G(7,1,1) with (s,f)=(1,1):",
      max(l for l in primes if l < 141702 and l != 7 and params(7, l) == (1, 1)))
for f in (1, 2, 3, 6):
    print(f"G(7,2,{f}) = {mp.nstr(G7(2, f), 8)}")
print("K_7 needed for G(7,1,1) >= 10^6:", mp.nstr((mpf(10) ** 6 / 24) ** (mpf(1) / 6), 8), "; >= 2*10^5:", mp.nstr((mpf(2) * 10 ** 5 / 24) ** (mpf(1) / 6), 8))

# --- p = 5 extension
u125 = [a for a in range(1, 125) if a % 5]
ok = [a for a in u125 if a % 25 != 1 and pow(a, 4, 125) != 1]
print(f"p=5: units mod 125: {len(u125)}; a != 1 mod 25 and a^4 != 1 mod 125: {len(ok)} -> density {len(ok)}/100")
bad = 0; cnt = 0; c24 = []
for l in primes:
    if l == 5:
        continue
    s, f = params(5, l)
    c = (l % 25 != 1) and pow(l, 4, 125) != 1
    cnt += c
    if c != (s == 1 or (s == 2 and f in (2, 4))):
        bad += 1
    if (l % 25 == 24 and l % 125 != 124) != ((s, f) == (2, 2)):
        bad += 1
    if (s, f) == (2, 2):
        c24.append(l)
print(f"p=5: primes != 5 below 10^6: condition <=> (s=1 or (s=2, f in {{2,4}})) violated: {bad}; satisfying: {cnt} ({100*cnt/(len(primes)-1):.3f} %)")
have = {}
for fn in ("../out/u_0.txt", "../out/u_1.txt"):
    for ln in open(fn):
        t = ln.split()
        have[int(t[0])] = (int(t[1]), int(t[2]))
miss = [l for l in c24 if have.get(l) != (2, 2)]
print(f"p=5: primes with (s,f)=(2,2) below 10^6: {len(c24)}; not present (with s=2,f=2) in out/u_0.txt, out/u_1.txt: {len(miss)}")
K5 = 2 * sqrt(pi) / (mpf(5) ** (mpf(3) / 8) * log((mpf(5) ** (mpf(31) / 125) + sqrt(mpf(5) ** (mpf(62) / 125) + 4)) / 2))
G522 = (K5 ** 20 * factorial(11)) ** (mpf(1) / 2)
print("K_5 =", mp.nstr(K5, 15), " G(5,2,2) =", mp.nstr(G522, 15), " < 195500000:", G522 < 195500000,
      " margin:", mp.nstr(195500000 - G522, 8), " relative:", mp.nstr((195500000 - G522) / G522, 4))
print("K_5 for which G(5,2,2) = 195500000:", mp.nstr((mpf(195500000) ** 2 / factorial(11)) ** (mpf(1) / 20), 12),
      " relative change of K_5:", mp.nstr((mpf(195500000) / G522) ** (mpf(1) / 10) - 1, 4))
K5alt = 2 * sqrt(pi) / (mpf(5) ** (mpf(3) / 8) * log((mpf(5) ** (mpf(30) / 125) + sqrt(mpf(5) ** (mpf(60) / 125) + 4)) / 2))
print("if the exponent 31/125 were 30/125: K_5 =", mp.nstr(K5alt, 10), " G(5,2,2) =", mp.nstr((K5alt ** 20 * factorial(11)) ** (mpf(1) / 2), 10),
      " G(5,1,1) =", mp.nstr(K5alt ** 4 * 6, 8), " (formula as quoted gives G(5,1,1) =", mp.nstr(K5 ** 4 * 6, 8), "; the paper's Example 1.6: 3.8e2)")
print("Theorem 1 hypothesis for s = 2: ell - 1 > 5^2 (5^2 - 1) = 600: true for all ell > 10^6")
