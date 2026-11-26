#!/usr/bin/env python3
"""p = 5, ell = 1 mod 5, ell != 1 mod 25 (s = 1, f = 1): reflection + Stickelberger side.

S(chi) = sum_{0<a<F/2, (a,5 ell)=1} chi(a)/a  (F = ell*5^(n+1)), chi even of order 5^n.
If S(chi) != 0 mod ell for every chi of order 5^n, then ell does not divide h_n/h_{n-1}.
For P = Y - rho (rho of order 5 in F_ell) the residue of S splits into T_k (k < 5^(n-1)):
  T_k = rho^(-e_1) V_1(y_1,h_1) + rho^(-e_i/2) V_i(y_i,h_i)
with x_d = d*alpha mod 5^n (alpha = 6^k), y_d = x_d mod ell, h_d = [x_d < 5^n/2].
"""
import sys
p = 5
IOTA = 2  # iota mod p, iota^2 = -1


def tables(ell, P, rho):
    inv = [0] + [pow(a, -1, ell) for a in range(1, ell)]
    rp = [pow(rho, e, ell) for e in range(p)]
    def W(y, h, d):
        dinv = pow(d, -1, p)
        tot = 0
        for u in range((ell * p - 3) // 2 + h + 1):
            v = (y + P * u) % ell
            if v:
                tot += rp[u * dinv % p] * inv[v]
        return tot % ell
    V1 = {}
    Vi = {}
    r1 = pow(rho, -1, ell)
    r2 = pow(rho, (-pow(IOTA, -1, p)) % p, ell)
    for y in range(ell):
        for h in (0, 1):
            V1[(y, h)] = (W(y, h, 1) + r1 * W((P - y) % ell, 1 - h, p - 1)) % ell
            Vi[(y, h)] = (W(y, h, IOTA) + r2 * W((P - y) % ell, 1 - h, p - IOTA)) % ell
    return V1, Vi


def brute_T(ell, n, rho):
    """T_k for all k directly from the definition of S."""
    M = p ** (n + 1); F = ell * M; g = 1 + p
    Delta = [pow(a, p ** n, M) for a in range(1, p)]
    idx = {}
    gj = 1
    for j in range(p ** n):
        for d in Delta:
            idx[d * gj % M] = j
        gj = gj * g % M
    c = [0] * (p ** n)
    for a in range(1, F // 2 + 1):
        if a % p and a % ell:
            c[idx[a % M]] = (c[idx[a % M]] + pow(a, -1, ell)) % ell
    q = p ** (n - 1)
    return [sum(c[k + m * q] * pow(rho, m, ell) for m in range(p)) % ell for k in range(q)]


def formula_T(ell, n, rho):
    M = p ** (n + 1); g = 1 + p; pn = p ** n
    V1, Vi = tables(ell, pn % ell, rho)
    d1 = 1
    di = [d for d in (pow(a, p ** n, M) for a in range(1, p)) if d % p == IOTA][0]
    out = []
    for k in range(p ** (n - 1)):
        al = pow(g, k, M)
        t = 0
        for d, V, dm in ((d1, V1, 1), (di, Vi, IOTA)):
            b = d * al % M
            x, e = b % pn, b // pn
            t += pow(rho, (-e * pow(dm, -1, p)) % p, ell) * V[(x % ell, 1 if 2 * x < pn else 0)]
        out.append(t % ell)
    return out


def roots_of_unity(ell):
    g = 2
    while True:
        r = pow(g, (ell - 1) // p, ell)
        if r != 1:
            return [pow(r, e, ell) for e in range(1, p)]
        g += 1


def n0(ell):
    """least n with ell*5^((n+1)/2)/sqrt(2) <= 5^n/4 - 1 (all tuples attained)"""
    n = 1
    while not (2 * (ell * ell) * 5 ** (n + 1) * 16 <= 4 * (5 ** n - 4) ** 2 and 5 ** n > 4):
        n += 1
    return n


def large_n_check(ell):
    """For every P in <5> mod ell and every rho: is some (V_1, V_i) pair forcing T != 0
    whatever the phase?  Returns list of failures."""
    fails = []
    P = 1
    seen = set()
    while P not in seen:
        seen.add(P)
        for rho in roots_of_unity(ell):
            V1, Vi = tables(ell, P, rho)
            A = {pow(v, p, ell) for v in V1.values()}
            B = {(-pow(v, p, ell)) % ell for v in Vi.values()}
            if len(A) == 1 and len(B) == 1 and A == B:
                fails.append((P, rho))
        P = P * p % ell
    return fails, len(seen)


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "compare":
        for ell, n in [(11, 2), (11, 3), (11, 4), (31, 2), (31, 3), (41, 3)]:
            for rho in roots_of_unity(ell):
                a = brute_T(ell, n, rho); b = formula_T(ell, n, rho)
                print(ell, n, rho, "match" if a == b else "MISMATCH",
                      "nonzero T_k: %d of %d" % (sum(1 for t in a if t), len(a)))
    elif mode == "large":
        for ell in [int(x) for x in sys.argv[2].split(",")]:
            fails, nP = large_n_check(ell)
            print(f"ell={ell}: n0={n0(ell)}, residues of 5^n mod ell: {nP}, "
                  f"(P,rho) pairs failing the test: {fails}", flush=True)
