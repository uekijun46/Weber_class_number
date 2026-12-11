#!/usr/bin/env python3
"""Checks of Section 4.1 (p = 5) and of the equivalence (3.1) of paper/lindiv.tex, from the definitions:
 (1) the two-term form of S~ with V_Pi, and V_Pi(y,h;e) = Pi^(-1) V_1(y/Pi,h;e);
 (2) Lemma 4.2: V_1(y,1;e) - V_1(y,0;e) = 2 Y^(-(U+2)e)/(y-1/2);
 (3) Lemma 4.1: exhaustive enumeration, every (b, y_1, h_1, y_iota, h_iota) is realised when the hypothesis holds;
 (4) hypothesis of Theorem 4.4 (non-constancy of V_1(.,.;1)^(5^s) modulo every P_i) for small l;
 (5) conclusions of Theorems 4.3/4.4 and 4.6 at n = n_p(l), n_p(l)+1: S(chi) != 0 for all chi of order p^n, checked in two ways:
     gcd(sum c_j X^j, Phi_{p^n}) = 1, and the right-hand side of (3.1)."""
import sys, itertools
from flint import nmod_poly
from common import *

def W(l, ps, Pi, y, h, e, U):
    out = [0] * ps
    for u in range(U + h + 1):
        den = (y + Pi * u) % l
        if den: out[(e * u) % ps] = (out[(e * u) % ps] + pow(den, -1, l)) % l
    return out
def shift(v, k, l):
    ps = len(v); return [v[(i - k) % ps] for i in range(ps)]
def add(a, b, l): return [(x + y) % l for x, y in zip(a, b)]
def V(l, ps, Pi, y, h, e, U):
    return add(W(l, ps, Pi, y, h, e, U), shift(W(l, ps, Pi, (Pi - y) % l, 1 - h, (-e) % ps, U), -e, l), l)
def phi_ps(p, s, l):
    cf = [0] * ((p - 1) * p ** (s - 1) + 1)
    for i in range(p): cf[i * p ** (s - 1)] = 1
    return nmod_poly(cf, l)

bad = 0
# (1), (2)
for l, n in [(3,2),(3,3),(7,3),(7,4),(11,2),(19,3),(101,3),(43,4)]:
    p = 5; s, f = sf(p, l); ps = p ** s; M = p ** (n + 1); N = n - s + 1; pN = p ** N; Pi = pN % l; U = (l * ps - 3) // 2
    Dl = delta_group(p, M); iota = next(d for d in Dl if d % 5 == 2)
    for al in [pow(6, j, M) for j in range(0, p ** n, max(1, p ** n // 40))]:
        q = quantities(p, l, n, s, al)
        tot = [0] * ps
        for d in (1, iota):
            E, y, h, e = q[d]
            tot = add(tot, shift(V(l, ps, Pi, y, h, e, U), -E * e, l), l)
        if tot != brute_St_single(p, l, n, s, al): bad += 1
    for y in range(l):
        for h in (0, 1):
            for e in (1, 2 % ps if ps > 2 else 1):
                if e % 5 == 0: continue
                a = V(l, ps, Pi, y, h, e, U)
                b = [pow(Pi, -1, l) * x % l for x in V(l, ps, 1, y * pow(Pi, -1, l) % l, h, e, U)]
                if a != b: bad += 1
    half = pow(2, -1, l)
    for y in range(l):
        for e in [e for e in range(1, min(ps, 12)) if e % 5]:
            d = [(a - b) % l for a, b in zip(V(l, ps, 1, y, 1, e, U), V(l, ps, 1, y, 0, e, U))]
            rhs = [0] * ps
            if y != half: rhs[(-(U + 2) * e) % ps] = 2 * pow((y - half) % l, -1, l) % l
            if d != rhs: bad += 1
    print(f"(1),(2) p=5 l={l} n={n} (s,f)=({s},{f}): cumulative mismatches {bad}")

# (3) Lemma 4.1
for l, n in [(3,4),(3,5),(7,7),(11,6),(19,6),(31,7)]:
    s, f = sf(5, l); N = n - s + 1; pN = 5 ** N; ps = 5 ** s
    hyp = 8 * l * l * 5 ** (N + s) <= (pN - 4) ** 2
    iota = next(d for d in delta_group(5, pN) if d % 5 == 2)
    seen = set()
    for x in range(1, pN, 5):
        xp = iota * x % pN
        seen.add((x % ps, x % l, 2 * x < pN, xp % l, 2 * xp < pN))
    want = (ps // 5) * l * 2 * l * 2
    print(f"(3) Lemma 4.1: l={l} n={n} N={N} s={s}: hypothesis {'holds' if hyp else 'fails'}; realised {len(seen)} of {want} combinations")
    if hyp and len(seen) != want: bad += 1

# (4) hypothesis of Theorem 4.4
for l in [3, 7, 11, 13, 17, 19, 43, 101, 251, 443]:
    s, f = sf(5, l); ps = 5 ** s; U = (l * ps - 3) // 2
    need = l - 1 <= ps * (ps - 1)
    phi = phi_ps(5, s, l)
    def pw(v):
        return pow(nmod_poly(v, l), ps, phi)
    base = pw(V(l, ps, 1, 0, 0, 1, U)); g = phi
    for y in range(l):
        for h in (0, 1):
            g = g.gcd(pw(V(l, ps, 1, y, h, 1, U)) - base)
            if g.degree() == 0: break
        if g.degree() == 0: break
    print(f"(4) l={l} (s,f)=({s},{f}) l-1<=5^s(5^s-1): {need}; V_1(.,.;1)^(5^s) non-constant modulo every P_i: {g.degree()==0}")
    if g.degree() != 0: bad += 1

# (5) conclusions at n_p and n_p + 1
def conclusion(p, l, n):
    s, f = sf(p, l); pn = p ** n; ps = p ** s
    c = brute_c(p, l, n)
    C = nmod_poly([int(x) for x in c], l)
    cf = [0] * ((p - 1) * p ** (n - 1) + 1)
    for i in range(p): cf[i * p ** (n - 1)] = 1
    g1 = nmod_poly(cf, l).gcd(C).degree() == 0
    # right-hand side of (3.1): for each irreducible factor P_i of Phi_{p^s} there is k with S_k != 0 mod P_i
    facs = [fa for fa, _ in phi_ps(p, s, l).factor()[1]]
    step = p ** (n - s); ok = []
    for P in facs:
        hit = False
        for k in range(step):
            Sk = nmod_poly([int(c[k + m * step]) for m in range(ps)], l)
            if (Sk % P) != 0: hit = True; break
        ok.append(hit)
    return g1, all(ok), len(facs)
for p, l in [(5,3),(5,7),(5,11),(5,13),(5,19),(5,31),(7,3),(7,5)]:
    s, f = sf(p, l); n1 = n_large(p, l, s)
    for n in (n1, n1 + 1):
        if l * p ** (n + 1) > 1.2e8: print(f"(5) p={p} l={l} n={n}: skipped (too large for the brute-force table)"); continue
        g1, g2, nf = conclusion(p, l, n)
        print(f"(5) p={p} l={l} (s,f)=({s},{f}) n_p={n1} n={n}: gcd(C,Phi_(p^n))=1: {g1}; right side of (3.1): {g2}; factors of Phi_(p^s): {nf}", flush=True)
        if g1 != g2 or not g1: bad += 1
# (3.1) as an equivalence: small layers where both sides may fail
agree = 0; tot = 0; fails = 0
for p, l, n in [(5,11,1),(5,11,2),(5,3,1),(5,3,2),(5,7,2),(5,7,3),(3,7,1),(3,7,2),(3,19,2),(3,73,3),(7,29,1),(7,29,2),(7,13,2),(5,101,2),(5,31,1),(5,41,1),(5,61,1),(7,43,1),(11,23,1),(13,53,1)]:
    s, f = sf(p, l)
    if n < s: continue
    g1, g2, nf = conclusion(p, l, n); tot += 1; agree += g1 == g2; fails += (not g1)
    if g1 != g2: bad += 1
print(f"(3.1) on {tot} small layers: the two sides agree in {agree}; S(chi)=0 for some chi in {fails} of them")
print("total problems:", bad)
