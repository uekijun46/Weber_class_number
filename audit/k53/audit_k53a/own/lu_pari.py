# Independent implementation of Lemma U (n = 1) for k_p: discrete logs by PARI znlog, gcd with Phi_p in F_ell[X] by PARI.
# z: g0^((R-1)/p^2) for a PARI primitive root g0 (different prime above R than luf/lu1; the truth value does not depend
#    on the choice for n = 1: zeta -> zeta^a permutes Delta and shifts j cyclically).
# u_j = sigma^j(eta) mod r, sigma: zeta -> zeta^(1+p); eta = prod_{delta in mu_{p-1}} (1-zeta^{g delta})/(1-zeta^delta).
import sys, cypari2
pari = cypari2.Pari(); pari.allocatemem(2*10**8, silent=True) if hasattr(pari,'allocatemem') else None
def test_R(p, ell, R, perturb=None):
    m = p*p; g = 1 + p
    Delta = [pow(a, p, m) for a in range(1, p)]
    g0 = int(pari.znprimroot(R).lift())
    z = pow(g0, (R-1)//m, R)
    om = pow(g0, (R-1)//ell, R)
    u = []
    for j in range(p):
        gj = pow(g, j, m); num = den = 1
        for de in Delta:
            num = num*(1 - pow(z, gj*g*de % m, R)) % R
            den = den*(1 - pow(z, gj*de % m, R)) % R
        if num == 0 or den == 0: return None
        u.append(num*pow(den, -1, R) % R)
    if perturb: u = perturb(u, R)
    d = []
    for x in u:
        y = pow(x, (R-1)//ell, R)
        d.append(0 if y == 1 else int(pari.znlog(pari.Mod(y, R), pari.Mod(om, R), ell)))
    for j in range(p):   # check the logs
        if pow(om, d[j], R) != pow(u[j], (R-1)//ell, R): raise SystemExit("znlog check failed")
    X = pari('x')
    poly = sum(pari.Mod(d[j], ell)*X**j for j in range(p))
    Phi = sum(pari.Mod(1, ell)*X**j for j in range(p))
    G = pari.gcd(poly, Phi)
    return int(pari.poldegree(G)) == 0, d
def run(p, ell, tries=20, perturb=None):
    F = 2*ell*p*p; R = F + 1; used = 0; fails = []
    while used < tries:
        if pari.isprime(R):
            used += 1
            r = test_R(p, ell, R, perturb)
            if r is not None and r[0]: return R, used, fails
            fails.append(R)
        R += F
    return None, used, fails
if __name__ == '__main__':
    p = int(sys.argv[1])
    for ell in map(int, sys.argv[2:]):
        R, used, fails = run(p, ell)
        print(ell, R, used, fails)
