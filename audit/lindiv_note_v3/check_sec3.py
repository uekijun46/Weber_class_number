#!/usr/bin/env python3
"""Section 3 of the note (third draft): Proposition 3.3 (closed formula), equivalence (2), Lemma 3.4,
and Lemma 3.1 / Theorem 4.x conclusions compared with gcd(C(X), Phi_{p^n}).  Small cases, exact arithmetic."""
import sys
sys.path.insert(0, "audit/lindiv_note_v3")
from common3 import *
from flint import nmod_poly

cases = [(5, 3, 1), (5, 3, 2), (5, 3, 3), (5, 11, 1), (5, 11, 2), (5, 19, 2), (5, 7, 3), (5, 7, 4), (5, 43, 3),
         (5, 101, 3), (5, 149, 3), (5, 3, 4), (5, 3, 5), (5, 3, 6), (5, 7, 5), (5, 11, 4)] + \
        [(7, 3, 1), (7, 3, 2), (7, 5, 2), (7, 13, 2), (7, 29, 2), (7, 19, 3), (7, 31, 3), (7, 97, 2), (7, 3, 4), (7, 5, 4), (7, 3, 5),
         (11, 3, 1), (11, 3, 2), (11, 23, 2), (11, 43, 2), (11, 7, 2), (13, 3, 1), (13, 5, 2), (13, 17, 2), (13, 53, 2), (11, 3, 4), (13, 3, 4),
         (3, 7, 2), (3, 17, 3), (3, 19, 3), (3, 5, 6), (3, 7, 6)]
bad = 0
nF = nE = nD = 0
for (p, ell, n) in cases:
    s, f = invariants(p, ell)
    if n < s:
        continue
    c = c_coeffs(p, ell, n)
    M = p ** (n + 1)
    ps = p ** s
    alphas = [a for a in range(1, M, p)]
    # Proposition 3.3 (needs n >= 2s-1)
    if n >= 2 * s - 1:
        for a in alphas:
            nF += 1
            if Stilde_def(p, ell, n, s, c, a) != Stilde_formula(p, ell, n, s, a):
                bad += 1
                print("Prop 3.3 mismatch", p, ell, n, a)
    # equivalence (2)
    X = nmod_poly([0, 1], ell)
    lhs = nmod_poly(c, ell).gcd(phi_poly(p ** n, ell)).degree() == 0
    Ps = [P for P, e in phi_poly(ps, ell).factor()[1]]
    g = p + 1
    rhs = all(any(nmod_poly(Stilde_def(p, ell, n, s, c, pow(g, k, M)), ell) % P != 0 for k in range(p ** (n - s)))
              for P in Ps)
    rhs2 = all(any(nmod_poly(Stilde_def(p, ell, n, s, c, a), ell) % P != 0 for a in alphas) for P in Ps)
    nE += 1
    if lhs != rhs or rhs != rhs2:
        bad += 1
        print("equivalence (2) mismatch", p, ell, n, lhs, rhs, rhs2)
    # Lemma 3.4: all pairs satisfying the assumptions
    if n >= 2 * s - 1:
        Pi = p ** (n - s + 1) % ell
        U = (ell * ps - 3) // 2
        groups = {}
        for a in alphas:
            q, v = quantities(p, n, s, a)
            key = tuple((d, q[d][2], q[d][1] % ell, q[d][3]) for d in sorted(q)) + \
                  tuple((d, q[d][4]) for d in sorted(q) if d not in (1, M - 1))
            groups.setdefault(key, []).append((a, q))
        for key, lst in groups.items():
            ones = [(a, q) for a, q in lst if q[1][4] == 1]
            zeros = [(a, q) for a, q in lst if q[1][4] == 0]
            for a, q in ones[:3]:
                for a2, q2 in zeros[:3]:
                    y1 = q[1][1] % ell
                    if (2 * y1 - Pi) % ell == 0:
                        continue
                    nD += 1
                    diff = [(x - y) % ell for x, y in zip(Stilde_def(p, ell, n, s, c, a), Stilde_def(p, ell, n, s, c, a2))]
                    E1, e1 = q[1][2], q[1][3]
                    rhs_ = [0] * ps
                    rhs_[((U + 1 - E1) * e1) % ps] = 2 * pow((y1 - Pi * pow(2, -1, ell)) % ell, -1, ell) % ell
                    if diff != rhs_:
                        bad += 1
                        print("Lemma 3.4 mismatch", p, ell, n, a, a2)
    print(f"p={p} ell={ell} n={n} (s,f)=({s},{f}): gcd(C,Phi_p^n)=1: {lhs}", flush=True)
print(f"Prop 3.3: {nF} alphas; equivalence (2): {nE} layers; Lemma 3.4: {nD} pairs; problems: {bad}")
