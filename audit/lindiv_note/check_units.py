#!/usr/bin/env python3
"""Checks of Section 2 and Lemma 3.1 of paper/lindiv.tex.
 (A) Lemma 2.2 on k_{p^n} for small (p, n, l): the gcd condition holds for some auxiliary prime R (consistent with the
     known h(k_{p^n}) = 1 for these layers); also the stronger condition of Lemma 2.3 implies the gcd condition.
 (B) The same two criteria (Lemma 2.2 and Lemma 3.1, whose proofs do not use that the conductor is a power of p) on cyclic
     fields of prime degree and prime conductor whose class number is divisible by l (class numbers quoted from tables,
     not recomputed here: cubic fields of conductor 313 and 877 have h = 7, the quintic field of conductor 191 has h = 11):
     there the gcd must be nontrivial for every R, and S(chi) must vanish for some chi.
 (C) The regulator identity used in Lemma 2.1(1): |det(log|sigma^i sigma^j eta|)| = prod_{chi != 1} |sum_a chi(a) log|1-zeta^a||
     (floating point, mpmath)."""
import sys
from flint import nmod_poly
import gmpy2
from common import sf, delta_group

def aux_primes(mod, count, start=1):
    out = []; k = start
    while len(out) < count:
        R = 1 + mod * k
        if gmpy2.is_prime(R): out.append(R)
        k += 1
    return out

def root_of_order(R, m):
    """an element of F_R^x of exact order m (m | R-1), m = q^k prime power or prime"""
    x = 2
    fac = [q for q in range(2, 200) if m % q == 0 and gmpy2.is_prime(q)]
    while True:
        z = pow(x, (R - 1) // m, R)
        if all(pow(z, m // q, R) != 1 for q in fac): return z
        x += 1

def dvec(R, l, zeta, modulus, Delta, g, ts):
    """d_j in Z/l with (eta^{t_j} mod r)^((R-1)/l) = omega^{d_j};  eta^{t} = prod_delta (1-zeta^{g t delta})/(1-zeta^{t delta})"""
    om = root_of_order(R, l)
    logt = {pow(om, k, R): k for k in range(l)}
    out = []
    for t in ts:
        num = den = 1
        for d in Delta:
            num = num * (1 - pow(zeta, g * t * d % modulus, R)) % R
            den = den * (1 - pow(zeta, t * d % modulus, R)) % R
        v = pow(num * pow(den, -1, R) % R, (R - 1) // l, R)
        out.append(logt[v])
    return out

def phi_poly(p, r, l):
    cf = [0] * ((p - 1) * p ** (r - 1) + 1)
    for i in range(p): cf[i * p ** (r - 1)] = 1
    return nmod_poly(cf, l)

bad = 0
print("(A) layers k_{p^n}")
for p, n, l in [(3,1,7),(3,2,7),(3,3,7),(3,2,19),(3,3,19),(3,2,5),(3,3,17),(5,1,11),(5,2,11),(5,1,3),(5,2,7),(5,2,101),(5,2,31),(7,1,29),(7,1,3),(7,1,13),(7,1,197),(5,2,251),(3,3,163)]:
    s, f = sf(p, l); r = min(n, s); M = p ** (n + 1); g = p + 1
    Delta = delta_group(p, M)
    ts = [pow(g, p ** (n - r) * j, M) for j in range(p ** r)]
    phi = phi_poly(p, r, l)
    facs = [fa for fa, _ in phi.factor()[1]]
    # irreducibility of P_i(X^{p^{n-r}}) (claim before Lemma 2.2): Phi_{p^n} mod l has the same number of irreducible factors
    if len(phi_poly(p, n, l).factor()[1]) != len(facs): bad += 1; print("   number of factors differs!")
    xr = nmod_poly([0, 1], l)
    full = nmod_poly([l - 1] + [0] * (p ** r - 1) + [1], l)
    res = []
    for R in aux_primes(2 * l * M, 6):
        zeta = root_of_order(R, M)
        d = dvec(R, l, zeta, M, Delta, g, ts)
        gcd1 = phi.gcd(nmod_poly(d, l)).degree() == 0
        # Lemma 2.3: sum_j a_ij d_j != 0 for every i
        l23 = True
        for P in facs:
            q = full // P; a = [int(q[j]) for j in range(p ** r)]
            if sum(x * y for x, y in zip(a, d)) % l == 0: l23 = False
        if l23 and not gcd1: bad += 1; print("   Lemma 2.3 holds but gcd != 1 !")
        res.append((gcd1, l23))
    print(f"   p={p} n={n} l={l} (s,f)=({s},{f}) r={r}: gcd condition for 6 primes R: {[int(a) for a, b in res]}, Lemma 2.3 condition: {[int(b) for a, b in res]}")
    if not any(a for a, b in res): bad += 1

print("(B) prime conductor, l | h (class numbers from tables)")
def prime_conductor(q, deg, l, expect_div):
    global bad
    # generator of (Z/q)^x
    g = next(x for x in range(2, q) if all(pow(x, (q - 1) // r, q) != 1 for r in range(2, q) if (q - 1) % r == 0 and gmpy2.is_prime(r)))
    Delta = sorted({pow(x, deg, q) for x in range(1, q)})
    s, f = sf(deg, l); r = 1
    ts = [pow(g, j, q) for j in range(deg)]
    phi = phi_poly(deg, 1, l)
    res = []
    for R in aux_primes(2 * l * q, 8):
        zeta = root_of_order(R, q)
        d = dvec(R, l, zeta, q, Delta, g, ts)
        res.append(int(phi.gcd(nmod_poly(d, l)).degree() == 0))
    # Lemma 3.1 analogue: S(chi) = sum_{0<a<F/2,(a,ql)=1} chi(a) a^{-1}, chi of order deg with values in F_{l^f}
    F = l * q
    idx = {}
    x = 1
    for j in range(q - 1):
        idx[x] = j % deg; x = x * g % q
    cj = [0] * deg
    for a in range(1, (F - 1) // 2 + 1):
        if a % q and a % l: cj[idx[a % q]] = (cj[idx[a % q]] + pow(a, -1, l)) % l
    gS = phi.gcd(nmod_poly(cj, l))                      # roots of the gcd <-> characters chi with S(chi) = 0
    two = idx[2 % q] == 0
    print(f"   conductor {q}, degree {deg}, l={l} (s,f)=({s},{f}): gcd condition for 8 primes R: {res}; number of chi with S(chi)=0: {gS.degree()} of {deg-1}; chi(2)=1: {two}")
    if expect_div and (any(res) or gS.degree() == 0): bad += 1
    return res, gS.degree()
prime_conductor(313, 3, 7, True)
prime_conductor(877, 3, 7, True)
prime_conductor(191, 5, 11, True)
print("   controls (h prime to l according to the tables; nothing is required here):")
for q, deg, l in [(13,3,7),(19,3,7),(37,3,7),(61,3,7),(73,3,7),(11,5,11),(31,5,11),(41,5,11),(163,3,7)]:
    prime_conductor(q, deg, l, False)

print("(C) regulator identity")
from mpmath import mp, mpf, mpc, log, exp, pi, matrix, det, fabs
mp.dps = 30
for p, n in [(3,1),(3,2),(5,1),(7,1)]:
    M = p ** (n + 1); g = p + 1; pn = p ** n; Delta = delta_group(p, M)
    z = lambda a: exp(2j * pi * mpf(a % M) / M)
    def logeta(t):   # log |eta^{sigma_t}|
        v = mpf(0)
        for d in Delta: v += log(fabs(1 - z(g * t * d))) - log(fabs(1 - z(t * d)))
        return v
    L = matrix(pn - 1, pn - 1)
    for i in range(pn - 1):
        for j in range(pn - 1): L[i, j] = logeta(pow(g, i + j, M))
    lhs = fabs(det(L))
    rhs = mpf(1)
    # characters of G = <g> of order p^n: chi_k(delta g^j) = exp(2 pi i k j / p^n)
    lg = {}
    x = 1
    for j in range(pn):
        for d in Delta: lg[x * d % M] = j
        x = x * g % M
    for k in range(1, pn):
        sm = mpc(0)
        for a in range(1, M):
            if a % p: sm += exp(2j * pi * mpf(k * lg[a]) / pn) * log(fabs(1 - z(a)))
        rhs *= fabs(sm)
    print(f"   p={p} n={n}: |det| = {mp.nstr(lhs, 15)}, product over chi = {mp.nstr(rhs, 15)}, ratio = {mp.nstr(lhs/rhs, 12)}; product / 2^(p^n-1) = {mp.nstr(rhs/2**(pn-1), 12)} (= h R if the class number formula is applied)")
    if fabs(lhs / rhs - 1) > mpf(10) ** -15: bad += 1
print("problems:", bad)
