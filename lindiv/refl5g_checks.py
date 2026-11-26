import sys
import numpy as np
from refl5g import *

def check_scaling_and_d(ell):
    s, f = params(ell); ps = p ** s
    U = (ell * ps - 3) // 2
    bad = 0
    half = pow(2, -1, ell)
    for e in [1, 2, 6 % ps, (ps - 1)]:
        if e % p == 0: continue
        for y in range(ell):
            d = (V1(ell, s, y, 1, e) - V1(ell, s, y, 0, e)) % ell
            exp = np.zeros(ps, dtype=np.int64)
            if y != half:
                exp[(-(U + 2) * e) % ps] = 2 * pow((y - half) % ell, -1, ell) % ell
            if not (d == exp).all(): bad += 1
        for P in [2, 3, 5 % ell]:
            if P % ell == 0: continue
            Pi = pow(P, -1, ell)
            for y in range(0, ell, max(1, ell // 7)):
                for h in (0, 1):
                    lhs = (W(ell, s, P, y, h, e) + shift(W(ell, s, P, (P - y) % ell, 1 - h, (-e) % ps), -e)) % ell
                    rhs = Pi * V1(ell, s, y * Pi % ell, h, e) % ell
                    if not (lhs == rhs).all(): bad += 1
    print(f"ell={ell} (s={s},f={f}): difference identity and scaling: {'ok' if bad == 0 else 'BAD %d' % bad}")

def attain(ell, n):
    s, f = params(ell); N = n - s + 1; pN = p ** N; ps = p ** s
    iota = [d for d in (pow(a, p ** n, pN) for a in range(1, p)) if d % p == 2][0]
    seen = set()
    for x in range(1, pN, p):
        y = iota * x % pN
        seen.add((x % ps, x % ell, 2 * x < pN, y % ell, 2 * y < pN))
    tot = p ** (s - 1) * (2 * ell) ** 2
    print(f"ell={ell} s={s} n={n} (n0={n0(ell,s)}): tuples attained {len(seen)} of {tot}")

for ell in (3, 7, 11, 19, 43, 101):
    check_scaling_and_d(ell)
attain(7, 7); attain(7, 6); attain(43, 9); attain(43, 8); attain(3, 3); attain(3, 2); attain(19, 6)
print("explicit non-constancy for small ell (needed when ell-1 <= 5^s(5^s-1)):")
for ell in (3, 7, 11, 13, 17, 19, 43, 101, 149, 151, 199, 251, 307, 443, 499, 599):
    s, f = params(ell)
    print(f"ell={ell} (s={s},f={f}) automatic={automatic(ell,s)} explicit={nonconstant(ell, s)}", flush=True)
