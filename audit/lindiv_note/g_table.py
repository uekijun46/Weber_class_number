#!/usr/bin/env python3
"""Audit of paper/lindiv.tex, Section 7: Table 3 (values of G(p,s,f)), the equivalence of the conditions of
Theorem B with the conditions on (s,f), and the densities.  Uses mpmath (50 digits); the values are numerical, not proved bounds."""
from mpmath import mp, mpf, sqrt, pi, log, factorial
from fractions import Fraction
mp.dps = 50

def K(p):
    if p == 5:   # constant used by Morisawa-Okazaki for p = 5 (as quoted in the note)
        return 2*sqrt(pi)/(mpf(5)**(mpf(3)/8)*log((mpf(5)**(mpf(31)/125)+sqrt(mpf(5)**(mpf(62)/125)+4))/2))
    e = mpf(p+1)/p**2
    return sqrt(pi)*(p-1)*sqrt(p+1)/(2*sqrt(6)*mpf(p)**(mpf(p-2)/(2*(p-1)))*log((mpf(p)**e+sqrt(mpf(p)**(2*e)+4))/2))

def G(p, s, f):
    c = (p-1)*p**(s-1)
    return (K(p)**c*factorial(mpf(c+2)/2))**(mpf(1)/f)

table = {5: [(1,1),(1,2),(1,4),(2,4),(2,2)], 7: [(1,1),(1,2),(1,3),(1,6),(2,6)],
         11: [(1,2),(1,5),(1,10)], 13: [(1,3),(1,4),(1,6),(1,12)]}
for p in table:
    print("p =", p, " K_p =", mp.nstr(K(p), 10))
    for s, f in table[p]:
        print("   G(%d,%d,%d) = %s" % (p, s, f, mp.nstr(G(p, s, f), 14)))
print("classes not used: G(5,2,1)=%s G(7,2,3)=%s G(11,1,1)=%s G(11,2,10)=%s G(13,1,2)=%s G(13,1,1)=%s" % tuple(
    mp.nstr(x, 5) for x in (G(5,2,1), G(7,2,3), G(11,1,1), G(11,2,10), G(13,1,2), G(13,1,1))))
print("p=5 with the general formula (exponent 6/25 instead of 31/125), for comparison: K =", mp.nstr(
    2*sqrt(pi)/(mpf(5)**(mpf(3)/8)*log((mpf(5)**(mpf(6)/25)+sqrt(mpf(5)**(mpf(12)/25)+4))/2)), 10))

def sf(p, ell):
    f = 1
    while pow(ell, f, p) != 1: f += 1
    s = 1
    while pow(ell, f, p**(s+1)) == 1: s += 1
    return s, f

def condB(p, l):
    if p == 5:  return l % 25 != 1 and pow(l, 4, 125) != 1
    if p == 7:  return pow(l, 6, 49) != 1 or (l % 49 in (19, 31) and pow(l, 6, 343) != 1)
    if p == 11: return l % 11 != 1 and pow(l, 10, 121) != 1
    if p == 13: return pow(l, 2, 13) != 1 and pow(l, 12, 169) != 1

def condSF(p, s, f):
    if p == 5:  return s == 1 or (s, f) in ((2,4),(2,2))
    if p == 7:  return s == 1 or (s, f) == (2,6)
    if p == 11: return s == 1 and f in (2,5,10)
    if p == 13: return s == 1 and f in (3,4,6,12)

# equivalence on all residues mod p^5 prime to p (s is determined by the residue mod p^5 when s <= 4; s >= 5 is "false" on both sides)
for p in (5, 7, 11, 13):
    mod = p**5; bad = 0; good = 0; tot = 0
    for l in range(1, mod):
        if l % p == 0: continue
        tot += 1
        f = 1
        while pow(l, f, p) != 1: f += 1
        s = 1
        while s < 5 and pow(l, f, p**(s+1)) == 1: s += 1
        a = condB(p, l); b = condSF(p, s, f)
        if a != b: bad += 1
        good += a
    print("p=%d: residues mod p^5 prime to p: %d, condition of Theorem B holds for %d, density %s; disagreements with the (s,f) form: %d"
          % (p, tot, good, Fraction(good, tot), bad))
# explicit count modulo p^2 or p^3
for p, mod in ((5,125),(7,343),(11,121),(13,169)):
    tot = [l for l in range(1, mod) if l % p]
    good = [l for l in tot if condB(p, l)]
    print("p=%d: modulo %d: %d of %d classes, density %s" % (p, mod, len(good), len(tot), Fraction(len(good), len(tot))))
