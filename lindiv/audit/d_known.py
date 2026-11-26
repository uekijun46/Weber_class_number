# Audit (d): Lemma U's criterion on fields of prime conductor p and prime degree d whose class numbers are
# taken from the literature (NOT recomputed here: no PARI in this environment).
# K = the degree-d subfield of Q(zeta_p) (real), eta = prod_{h in H} (1-zeta^{g h})/(1-zeta^h), H = d-th powers.
# criterion: R prime, R = 1 mod 2*ell*p; d_j = log_omega((sigma^j eta mod r)^((R-1)/ell));
#            gcd(sum d_j X^j, 1+X+...+X^{d-1}) = 1 in F_ell[X]  ==>  ell does not divide h(K).
from aud_common import *

def primroot(p):
    fs = [q for q in range(2, p) if (p - 1) % q == 0 and is_prime_td(q)]
    g = 2
    while any(pow(g, (p - 1) // q, p) == 1 for q in fs): g += 1
    return g

def crit(p, d, ell, R):
    g = primroot(p)
    H = sorted({pow(x, d, p) for x in range(1, p)})
    if len(H) != (p - 1) // d or (p - 1) not in H: raise RuntimeError('H')
    a = 2
    while True:
        z = pow(a, (R - 1) // p, R); w = pow(a, (R - 1) // ell, R)
        if z != 1 and w != 1: break
        a += 1
    tab = {pow(w, i, R): i for i in range(ell)}
    ds = []
    for j in range(d):
        t = pow(g, j, p)
        num = den = 1
        for h in H:
            den = den * (1 - pow(z, h * t % p, R)) % R
            num = num * (1 - pow(z, g * h * t % p, R)) % R
        ds.append(tab[pow(num * pow(den, -1, R) % R, (R - 1) // ell, R)])
    if sum(ds) % ell: raise RuntimeError('norm relation')
    G = pgcd(ds, [1] * d, ell)
    return len(G) == 1, ds

def run(p, d, ell, h, nR=40):
    mod = 2 * ell * p; R = 1; cnt = 0; tot = 0
    while tot < nR:
        R += mod
        ok, Fp = pocklington(R, [2, ell, p]) if (mod * mod > R) else (is_prime_td(R), 0)
        if not ok:
            if not is_prime_td(R): continue
        tot += 1
        c, ds = crit(p, d, ell, R)
        cnt += c
    verdict = 'consistent' if ((h % ell == 0 and cnt == 0) or (h % ell != 0 and cnt > 0)) else 'INCONSISTENT'
    print('conductor %d degree %d  h=%d (literature)  ell=%d : gcd=1 for %d of %d primes R  -> %s'
          % (p, d, h, ell, cnt, tot, verdict), flush=True)

if __name__ == '__main__':
    # (conductor, degree, class number from the literature)
    fields = [(229, 2, 3), (257, 2, 3), (401, 2, 5), (313, 3, 7), (877, 3, 7), (163, 3, 4), (7, 3, 1), (13, 3, 1),
              (11, 5, 1), (31, 5, 1), (191, 5, 11), (5, 2, 1), (13, 2, 1)]
    for p, d, h in fields:
        for ell in (3, 5, 7, 11, 13):
            if ell == d or ell == p: continue
            run(p, d, ell, h)
