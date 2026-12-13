"""Audit of lindiv note v4 (f995cca), Section 8 (3): logic of "not found" (conclusion for all l in a class).

For each class (p,s,f) listed as not found, list the primes l with these invariants and 13 < l <= G(p,s,f)
(G from Table tab:G of the note, rounded up).  If there are such primes, the conclusion for the whole class
does not follow from Theorem MO (l > G) together with [HH12] (3 <= l <= 13).
Also lists the smallest such primes and the count below min(G, 10^6).  Integer arithmetic; no assert.
"""
from sympy import primerange
G = {(5,1,1): 375.3, (5,2,4): 13980.3, (5,2,2): 1.9545e8, (7,1,1): 141701.8, (7,1,2): 376.5, (7,2,6): 8.0938e7,
     (11,1,2): 492587.8, (11,1,5): 189.3, (13,1,3): 92809.5, (13,1,4): 5317.4, (13,1,6): 304.7}

def sf(p, l):
    f = 1; x = l % p
    while x != 1:
        x = x * l % p; f += 1
    y = pow(l, f, p ** 40) - 1; s = 0
    while y % p == 0:
        y //= p; s += 1
    return s, f

LIM = 10 ** 6
cnt = {k: [] for k in G}
for l in primerange(3, LIM):
    for p in (5, 7, 11, 13):
        if l == p:
            continue
        s, f = sf(p, l)
        k = (p, s, f)
        if k in G and 13 < l <= G[k]:
            cnt[k].append(l)
bad = 0
for k in sorted(G):
    v = cnt[k]
    note = "" if G[k] < LIM else f" (counted only below {LIM})"
    print(f"(p,s,f)={k}: G={G[k]}: primes 13<l<=G with these invariants: {len(v)}{note}; first: {v[:5]}")
    if not v:
        bad += 1
print("classes with no prime in (13, G]:", bad)
