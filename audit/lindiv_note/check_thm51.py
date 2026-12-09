#!/usr/bin/env python3
"""Theorem 5.1 of paper/lindiv.tex on small cases: Psi (as defined in the note, via Psi(T) = T Q(T^(p^s))) has no primitive
M-th root of unity as a zero  ==>  S(chi) != 0 for all chi of order p^n.  Both sides are computed from the definitions.
Also the identity Psi(T) = T Q(T^(p^s)) in F_l[T]/(T^M - 1), from the definition of Psi."""
from flint import nmod_poly
from common import sf, brute_c
from check_prop52_terms import Qpoly, types
import itertools
def phi(p, k, l):
    cf = [0] * ((p - 1) * p ** (k - 1) + 1)
    for i in range(p): cf[i * p ** (k - 1)] = 1
    return nmod_poly(cf, l)
def Psi_def(p, l, n, s):
    M = p ** (n + 1); ps = p ** s; g = 2 if p == 5 else 3
    w = pow(g, p ** n, M); E = [pow(w, k, M) for k in range((p - 1) // 2)]
    tot = [0] * M
    for eta in E:
        inner = [0] * M
        for b in range(1, ps * l):
            if b % l and (b * eta - 1) % ps == 0: inner[eta * b % M] = (inner[eta * b % M] + pow(b, -1, l)) % l
        for ep in E:
            if ep == eta: continue
            sh = ep * ps * l % M
            inner = [(inner[i] - inner[(i - sh) % M]) % l for i in range(M)]
        tot = [(a + b) % l for a, b in zip(tot, inner)]
    return tot
bad = 0; rows = []
for p, l, n in [(5,11,1),(5,11,2),(5,3,1),(5,3,2),(5,3,3),(5,31,1),(5,41,1),(5,61,1),(5,71,1),(5,101,3),(5,7,3),(5,7,4),(5,19,2),(5,13,2),
                (7,29,1),(7,29,2),(7,43,1),(7,3,1),(7,3,2),(7,13,1),(7,13,2),(7,5,2),(7,97,3),(7,197,3),(7,71,1),(7,113,1),(7,127,1)]:
    s, f = sf(p, l)
    if n < 2 * s - 1: continue
    M = p ** (n + 1); N = n + 1 - s
    Q, pN = Qpoly(p, l, n, s)
    if M <= 20000:      # identity Psi = T Q(T^(p^s))
        P = Psi_def(p, l, n, s); P2 = [0] * M
        for e in range(pN): P2[(1 + p ** s * e) % M] = int(Q[e])
        if P != P2: bad += 1; print("identity fails", p, l, n)
    psi_ok = phi(p, N, l).gcd(Q).degree() == 0
    c = brute_c(p, l, n)
    S_ok = phi(p, n, l).gcd(nmod_poly([int(x) for x in c], l)).degree() == 0
    if psi_ok and not S_ok: bad += 1
    rows.append((p, l, n, s, f, psi_ok, S_ok))
    print(f"p={p} l={l} n={n} (s,f)=({s},{f}): Psi nonvanishing: {psi_ok}; all S(chi) != 0: {S_ok}")
print("violations of the implication or of the identity:", bad)
