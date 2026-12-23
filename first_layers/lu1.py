"""Lemma U (lindiv/README.md, Section 2) for the first layer k_p, general odd prime p.

For an odd prime ell != p: choose a prime R = 1 mod 2*ell*p^2, z in F_R of order p^2, omega of order ell.
eta = prod_{delta in mu_{p-1}} (1 - zeta^{g delta}) / (1 - zeta^{delta}),  g = 1 + p,
d_j = log_omega ( (sigma^j eta mod r)^{(R-1)/ell} ),  0 <= j < p.
If gcd(sum_j d_j X^j, Phi_p(X)) = 1 in F_ell[X], then ell does not divide h(k_p).
Usage: python3 lu1.py p B    -- checks every odd prime ell != p with ell^{ord_p(ell)} < B.
"""
import sys
from flint import fmpz, nmod_poly

def order_mod(a, m):
    k, x = 1, a % m
    while x != 1:
        x = x * a % m; k += 1
    return k

def check(p, ell, tries=20):
    m = p * p
    g = 1 + p
    Delta = sorted({pow(a, p, m) for a in range(1, p)})
    if len(Delta) != p - 1: raise SystemExit('FAIL: H')
    Phi = nmod_poly([1] * p, ell)
    step = 2 * ell * m
    R = step + 1; used = 0
    while used < tries:
        if fmpz(R).is_prime():
            used += 1
            # z of order p^2 in F_R
            # (if none is found below 1000, this R counts as a failed try, as in k53/luf.c)
            for x in range(2, 1000):
                z = pow(x, (R - 1) // m, R)
                if pow(z, m // p, R) != 1: break
            else:
                R += step; continue
            # omega of order ell
            for x in range(2, 1000):
                om = pow(x, (R - 1) // ell, R)
                if om != 1: break
            else:
                R += step; continue
            table = {pow(om, k, R): k for k in range(ell)}
            d = []
            ok = True
            for j in range(p):
                gj = pow(g, j, m)
                num = den = 1
                for de in Delta:
                    num = num * (1 - pow(z, gj * g * de % m, R)) % R
                    den = den * (1 - pow(z, gj * de % m, R)) % R
                if den == 0 or num == 0: ok = False; break
                u = num * pow(den, R - 2, R) % R
                d.append(table[pow(u, (R - 1) // ell, R)])
            if ok and nmod_poly(d, ell).gcd(Phi).degree() == 0:
                return R, d
        R += step
    return None

if __name__ == "__main__":
    p, B = int(sys.argv[1]), float(sys.argv[2])
    todo = []
    ell = 3
    while ell < B:
        if fmpz(ell).is_prime() and ell != p:
            f = order_mod(ell, p)
            if ell ** f < B: todo.append((ell, f))
        ell += 2
    f2 = order_mod(2, p)
    print(f"p={p}, B={B:.6g}: ell=2 has order {f2} mod p, 2^f = {2**f2} {'>= B (excluded by the rank argument)' if 2**f2 >= B else '< B: NEEDS a separate argument'}")
    print(f"odd ell with ell^f < B: {len(todo)}: {todo}")
    bad = []
    for ell, f in todo:
        r = check(p, ell)
        if r is None: bad.append(ell); print("  FAIL", ell)
        else: print(f"  ell={ell} (f={f}): ok with R={r[0]}")
    print("ALL PASS" if not bad else f"FAILED: {bad}")
    if bad: raise SystemExit(1)
