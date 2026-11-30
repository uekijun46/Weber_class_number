"""Task 2a (intermediate identities of the proof of Theorem S), in the finite field F_ell(zeta) = F_ell[x]/(g).
usage: test_a_chain.py p ell n [nk] [seed]
Identities tested for characters chi^k (chi(delta*(1+p)^j) = zeta^(p*j)):
 I1  Lambda(chi) * 2 * (1 - chibar(2)) == tau(chibar) * S(chi)          [step (2), reduced mod L]
 I2  Lambda(chi) == p^s * sum_{c0 in C0} chibar(c0) F_v(c0)               [step (3)], C0 random representatives
 I3  sum_{tau in T} chi(c1)^tau Lambda(chi^tau) == p^n sum_{delta} F_v(delta c1)   [step (4)]
 I4  F_v(-c) == F_v(c)
 I5  prod_eta(1 - zeta'^(eta p^s ell)) * sum_eta F_v(eta c1) == Psi(zeta'),  zeta' = zeta^c1, c1 = v mod p^s   [step (5)]
 E2E 4 p^n Psi(zeta^c1) == prod_eta(...) * sum_tau chi^tau(c1) tau(chibar^tau) S(chi^tau) / (1 - chibar^tau(2))
"""
import sys, random, time
import numpy as np
from math import gcd
from flint import nmod_poly
from aud_common import *

p, ell, n = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
nk = int(sys.argv[4]) if len(sys.argv) > 4 else 3
rng = random.Random(int(sys.argv[5]) if len(sys.argv) > 5 else 1)
t0 = time.time()
s, f = params(p, ell)
M = p ** (n + 1); N = n + 1 - s; ps = p ** s; pN = p ** N; pn = p ** n
assert N >= s and 2 * N >= n + 1, "need n >= 2s-1"
assert pow(2, p - 1, p * p) != 1
# field
h = cyclo_pk(p, s, ell).factor()[1][0][0]
hc = [int(x) for x in h.coeffs()]
gc = [0] * (len(hc) - 1) * p ** (n + 1 - s) + [0]
gc = [0] * ((len(hc) - 1) * p ** (n + 1 - s) + 1)
for i, a in enumerate(hc):
    gc[i * p ** (n + 1 - s)] = a
g = nmod_poly(gc, ell)
D = g.degree()
assert D == mult_order(ell, M) == f * p ** (n + 1 - s)
one = nmod_poly([1], ell)
_z = {}
def zeta(k):
    k %= M
    if k not in _z:
        _z[k] = nmod_poly([0] * k + [1], ell) % g
    return _z[k]
assert zeta(1) ** 1 != one and (nmod_poly([0] * M + [1], ell) - one) % g == 0 and (nmod_poly([0] * (M // p) + [1], ell) - one) % g != 0
def lin(exps, weights):
    A = np.zeros(M, dtype=np.int64)
    np.add.at(A, np.asarray(exps, dtype=np.int64) % M, np.asarray(weights, dtype=np.int64) % ell)
    return nmod_poly([int(x) for x in A % ell], ell) % g
def finv(a):
    d, u, v = a.xgcd(g)
    assert d == one
    return u % g
def mul(a, b):
    return a * b % g

inv = inv_table(ell)
cj, jidx = S_coeffs(p, ell, n)            # jidx[c] = j with c = delta*(1+p)^j
units = [c for c in range(1, M) if c % p]
E = E_reps(p, n); Dl = Delta(p, n)
psi = psi_coeffs(p, ell, n, s, E)
nzpsi = np.nonzero(psi)[0]

def chi(k, c):      # chi^k(c)
    return zeta(p * k * int(jidx[c]))
def S_of(k):
    return lin([(p * k * j) % M for j in range(pn)], cj)
def tau_bar(k):     # tau(chibar^k) = sum_c chibar^k(c) zeta^c
    return lin([(c - p * k * int(jidx[c])) % M for c in units], [1] * len(units))
bs = np.arange(1, ell, dtype=np.int64)
def R(c):
    num = lin((c * bs) % M, inv[bs])
    return mul(num, finv(one - zeta(c * ell)))
Rsum = [nmod_poly([0], ell) for _ in range(pn)]
Rtab = {}
for c in units:
    Rtab[c] = R(c)
    Rsum[int(jidx[c])] += Rtab[c]
def Lam(k):
    acc = nmod_poly([0], ell)
    for j in range(pn):
        acc += zeta(-p * k * j) * Rsum[j]
    return acc % g
def v_of(k):
    x = (p * k * int(jidx[(1 + pN) % M])) % M
    assert x % pN == 0
    v = (x // pN) % ps
    assert chi(-k, (1 + pN) % M) == zeta(-v * pN) and v % p
    return v
ball = [b for b in range(1, ps * ell) if b % ell]
def Fv(v, c):
    ex = [(c * b) % M for b in ball if (c * b - v) % ps == 0]
    wt = [int(inv[b % ell]) for b in ball if (c * b - v) % ps == 0]
    return mul(lin(ex, wt), finv(one - zeta(c * ps * ell)))
def Psi_at(c1):
    return lin([(c1 * int(e)) % M for e in nzpsi], psi[nzpsi])

ks_all = [k for k in range(1, pn) if k % p]
ks = ks_all if len(ks_all) <= nk else rng.sample(ks_all, nk)
res = dict(I1=0, I2=0, I3=0, I4=0, I5=0, E2E=0); fail = []
zeroS = sum(1 for k in ks_all if S_of(k) == 0) if len(ks_all) <= 400 else None
T = [1 + ps * y for y in range(p ** (n - s))]
# U-cosets
Uel = [(1 + pN * x) % M for x in range(ps)]
seen = set(); cosets = []
for c in units:
    if c not in seen:
        co = [c * u % M for u in Uel]; seen.update(co); cosets.append(co)
assert len(cosets) * ps == len(units)
info = []
for k in ks:
    L = Lam(k); Sk = S_of(k); tb = tau_bar(k)
    # I1
    ok = mul(L * 2, one - chi(-k, 2)) == mul(tb, Sk)
    res["I1"] += 1; fail += [] if ok else [("I1", k)]
    v = v_of(k)
    # I2
    C0 = [rng.choice(co) for co in cosets]
    acc = nmod_poly([0], ell)
    for c0 in C0:
        acc += chi(-k, c0) * Fv(v, c0)
    ok = (acc * ps) % g == L
    res["I2"] += 1; fail += [] if ok else [("I2", k)]
    # Lambda(chi^(k tau)) for tau in T
    LT = {t: Lam(k * t % pn) for t in T}
    for t in T:
        assert v_of(k * t % pn) == v
    c1s = [rng.choice(units), rng.choice([c for c in units if (c - v) % ps == 0])]
    for c1 in c1s:
        lhs = nmod_poly([0], ell)
        for t in T:
            lhs += chi(k * t % pn, c1) * LT[t]
        FD = [Fv(v, d * c1 % M) for d in Dl]
        rhs = nmod_poly([0], ell)
        for x in FD:
            rhs += x
        ok = lhs % g == (rhs * pn) % g
        res["I3"] += 1; fail += [] if ok else [("I3", k, c1)]
        c = rng.choice(units)
        ok = Fv(v, c) == Fv(v, (-c) % M)
        res["I4"] += 1; fail += [] if ok else [("I4", k, c)]
    c1 = c1s[1]
    prod = one
    for eta in E:
        prod = mul(prod, one - zeta(c1 * eta * ps * ell))
    sE = nmod_poly([0], ell)
    for eta in E:
        sE += Fv(v, eta * c1 % M)
    P1 = Psi_at(c1)
    ok = mul(prod, sE % g) == P1
    res["I5"] += 1; fail += [] if ok else [("I5", k, c1)]
    acc = nmod_poly([0], ell)
    for t in T:
        kt = k * t % pn
        acc += mul(mul(chi(kt, c1), tau_bar(kt)), mul(S_of(kt), finv(one - chi(-kt, 2))))
    ok = (P1 * (4 * pn)) % g == mul(prod, acc % g)
    res["E2E"] += 1; fail += [] if ok else [("E2E", k, c1)]
    info.append((k, v, int(Sk == 0), int(L == 0), int(P1 == 0)))
print(f"p={p} ell={ell} s={s} f={f} n={n} M={M} deg={D} | tests {res} | failures {len(fail)} {fail[:5]} | #chi with S=0: {zeroS} | (k,v,S=0?,Lambda=0?,Psi(zeta^c1)=0?): {info[:6]} | {time.time()-t0:.0f}s", flush=True)
