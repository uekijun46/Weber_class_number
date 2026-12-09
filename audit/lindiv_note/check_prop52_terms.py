#!/usr/bin/env python3
"""Proposition 5.2 of paper/lindiv.tex: does it matter whether a 'term' of a row includes the indices i with
l | b_0(eta) + p^s i (which do not occur in Q)?  The checker lindiv/cfg_check.py counts them (formally).
Here, for configurations from lindiv/cfg/cfg5.txt.gz and cfg7.txt.gz (the accepted configurations for l < 10^6), an own
implementation of conditions (1)-(4) is run in both readings:
   formal  : all 0 <= i < l are terms (as in README_cauchy.md and cfg_check.py),
   literal : only the i with l not| b_0 + p^s i are terms (the terms of Q, as the note's text reads).
Also: the conclusion Psi(zeta) != 0 is checked directly (gcd(Q, Phi_{p^N}) = 1) for small cases."""
import gzip, sys, itertools
from flint import nmod_poly

def types(p, l, n, s):
    M = p ** (n + 1); N = n + 1 - s; pN = p ** N; ps = p ** s
    g = 2 if p == 5 else 3
    w = pow(g, p ** n, M); E = [pow(w, k, M) for k in range((p - 1) // 2)]
    out = []
    for eta in E:
        b0 = pow(eta, -1, ps); kap = (eta * b0 - 1) // ps % pN
        rest = [e for e in E if e != eta]
        for k in range(len(rest) + 1):
            for A in itertools.combinations(rest, k):
                out.append((eta, b0, (kap + l * sum(A)) % pN, (-1) ** k))
    return out, pN, ps

def rows(p, l, n, s, literal):
    """dict row -> list of (type index, i, power)"""
    ty, pN, ps = types(p, l, n, s); u = n + 1 - 2 * s; pu = p ** u
    R = {}
    for ti, (eta, b0, o, sg) in enumerate(ty):
        for i in range(l):
            if literal and (b0 + ps * i) % l == 0: continue
            e = (o + eta * i) % pN
            R.setdefault(e % pu, []).append((ti, i, e // pu % ps))
    return R, ty, pN, ps, pu

def check(p, l, n, s, d, rho0, K, literal, R=None):
    if R is None: R = rows(p, l, n, s, literal)
    Rw, ty, pN, ps, pu = R
    if not (1 <= K <= l): return False
    def lift(x):
        x %= pN
        return x - pN if x > pN // 2 else x
    deta = [lift(pow(eta, -1, pN) * d) for eta, b0, o, sg in ty]
    base = Rw.get(rho0, [])
    c = len(base)
    if c < 1 or K < 2 * c: return False
    if any(deta[ti] % l == 0 for ti, i, m in base): return False
    for t in range(K):
        rho = rho0 + t * d
        if not 0 <= rho < pu: return False
        want = sorted((ti, i + t * deta[ti], m) for ti, i, m in base)
        if sorted(Rw.get(rho, [])) != want: return False
    ys = [(-(ty[ti][1] + ps * i) * pow(ps * deta[ti], -1, l)) % l for ti, i, m in base]
    return any(ys.count(y) == 1 for y in ys)

def Qpoly(p, l, n, s):
    ty, pN, ps = types(p, l, n, s)
    cf = [0] * pN
    for eta, b0, o, sg in ty:
        for i in range(l):
            b = b0 + ps * i
            if b % l: cf[(o + eta * i) % pN] = (cf[(o + eta * i) % pN] + sg * pow(b, -1, l)) % l
    return nmod_poly(cf, l), pN

def sf(p, l):
    f = 1
    while pow(l, f, p) != 1: f += 1
    s = 1
    while pow(l, f, p ** (s + 1)) == 1: s += 1
    return s, f

tot = both = formal_only = literal_only = neither = 0; direct_bad = 0; direct = 0
examples = []
for p in (5, 7):
    with gzip.open(f"../../lindiv/cfg/cfg{p}.txt.gz", "rt") as fh:
        for k, ln in enumerate(fh):
            if k >= (400 if p == 5 else 250): break
            t = ln.split(); l, s, f, nold, nc = map(int, t[:5])
            for n, cfg in zip(range(nc, nold), t[5:]):
                if l * p ** (n + 1 - s) > 3e6: continue                 # keep the row tables small
                d, rho0, K = map(int, cfg.split(":"))
                a = check(p, l, n, s, d, rho0, K, False); b = check(p, l, n, s, d, rho0, K, True)
                tot += 1; both += a and b; formal_only += a and not b; literal_only += b and not a; neither += (not a and not b)
                if a and not b and len(examples) < 3: examples.append((p, l, n, s, d, rho0, K))
                if p ** (n + 1 - s) <= 2e5 and direct < 300:
                    Q, pN = Qpoly(p, l, n, s)
                    cf = [0] * ((p - 1) * pN // p + 1)
                    for i in range(p): cf[i * pN // p] = 1
                    direct += 1
                    if nmod_poly(cf, l).gcd(Q).degree() != 0: direct_bad += 1
print(f"configurations examined: {tot}; pass in both readings: {both}; pass only in the formal reading: {formal_only}; only in the literal reading: {literal_only}; in neither: {neither}")
print("examples (p, l, n, s, d, rho0, K) that pass only in the formal reading:", examples)
print(f"direct check gcd(Q, Phi_(p^N)) = 1 for {direct} of them: failures {direct_bad}")
