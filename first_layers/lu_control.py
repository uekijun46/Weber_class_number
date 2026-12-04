# Generic Lemma U test for the degree-d subfield of Q(zeta_m), m a prime power with cyclic (Z/m)^*.
from flint import fmpz, nmod_poly
def prim_root(m):
    from sympy import primitive_root
    return primitive_root(m)
def check(m, d, ell, tries=20):
    phi = m - m // [q for q in range(2, m + 1) if m % q == 0][0]
    g = prim_root(m)
    H = sorted({pow(g, d * k, m) for k in range(phi // d)})
    # Phi_d over F_ell
    from sympy import cyclotomic_poly, Poly, symbols
    X = symbols('X')
    co = Poly(cyclotomic_poly(d, X), X).all_coeffs()[::-1]
    Phi = nmod_poly([int(c) % ell for c in co], ell)
    step = 2 * ell * m; R = step + 1; used = 0
    while used < tries:
        if fmpz(R).is_prime():
            used += 1
            for x in range(2, 10000):
                z = pow(x, (R - 1) // m, R)
                if all(pow(z, m // q, R) != 1 for q in range(2, m + 1) if m % q == 0 and fmpz(q).is_prime()): break
            for x in range(2, 10000):
                om = pow(x, (R - 1) // ell, R)
                if om != 1: break
            table = {pow(om, k, R): k for k in range(ell)}
            dd = []
            for j in range(d):
                gj = pow(g, j, m); num = den = 1
                for h in H:
                    num = num * (1 - pow(z, gj * g * h % m, R)) % R
                    den = den * (1 - pow(z, gj * h % m, R)) % R
                u = num * pow(den, R - 2, R) % R
                dd.append(table[pow(u, (R - 1) // ell, R)])
            if nmod_poly(dd, ell).gcd(Phi).degree() == 0:
                return R
        R += step
    return None
if __name__ == "__main__":
    for (m, d, ell, expect) in [(313, 3, 7, "h=7: must FAIL"), (313, 3, 13, "pass"), (7, 3, 13, "pass"), (7, 3, 7 * 0 + 19, "pass"),
                                (961, 31, 311, "k_31, pass?"), (1369, 37, 149, "k_37: pass?")]:
        print(m, d, ell, expect, "->", check(m, d, ell))
