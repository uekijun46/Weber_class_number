"""Independent check of luf3.c (auditor's implementation).
For each line "ell R tries checksum" of `luf3 lo hi list`:
  - ell prime, ell = 1 mod 125; R0 = least prime (PARI isprime) with R0 = 1 mod 2*ell*625; report whether R == R0
  - the circular unit eta_3 = prod_{delta in mu_4} (1 - zeta^{6 delta}) / (1 - zeta^{delta}) and sigma^j: zeta -> zeta^{6^j}
  - v_j = (sigma^j eta mod r)^{(R-1)/ell}; d_j by PARI znlog; gcd(sum d_j X^j, Phi_125) over F_ell (PARI)
  - W_k = prod_j v_j^{theta^{kj} mod ell} directly (no DFT), checksum sum_k W_k mod 2^64 compared with luf3
  - the same gcd test with a second, random prime above R (z' = random element of order 625)
Usage: python3 -I indep_luf3.py FILE
"""
import sys, random
import cypari2
pari = cypari2.Pari()
pari.allocatemem(2 * 10**9)

NN, MM = 125, 625
PHI = pari.polcyclo(125)


def zrule(R):
    x = 2
    while True:
        z = pow(x, (R - 1) // MM, R)
        if pow(z, MM // 5, R) != 1:
            return z
        x += 1


def dvec(R, ell, z):
    mu4 = [a for a in range(1, MM) if pow(a, 4, MM) == 1]
    if len(mu4) != 4:
        raise RuntimeError('mu4')
    e = (R - 1) // ell
    v = []
    for j in range(NN):
        s = pow(6, j, MM)
        num = den = 1
        for dl in mu4:
            num = num * (1 - pow(z, 6 * s * dl % MM, R)) % R
            den = den * (1 - pow(z, s * dl % MM, R)) % R
        if den == 0:
            raise RuntimeError('den 0')
        v.append(pow(num * pow(den, -1, R) % R, e, R))
    y = 2
    while pow(y, e, R) == 1:
        y += 1
    om = pow(y, e, R)
    d = []
    for vj in v:
        dj = int(pari.znlog(pari.Mod(vj, R), pari.Mod(om, R), ell)) if vj != 1 else 0
        if pow(om, dj, R) != vj:
            raise RuntimeError('znlog')
        d.append(dj)
    return v, d


def gcddeg(d, ell):
    P = pari('Pol(%s, X)' % str(list(reversed(d)))) * pari.Mod(1, ell)
    return int(pari.poldegree(pari.gcd(P, PHI.subst('x', 'X') * pari.Mod(1, ell))))


def check(ell, R, cs):
    if not (pari.isprime(ell) and ell % 125 == 1):
        return 'bad ell'
    if not pari.isprime(R) or (R - 1) % (2 * ell * MM):
        return 'bad R'
    F = 2 * ell * MM
    R0 = F + 1
    while not pari.isprime(R0):
        R0 += F
    z = zrule(R)
    v, d = dvec(R, ell, z)
    g1 = gcddeg(d, ell)
    # theta by luf3's rule
    t = 2
    while True:
        th = pow(t, (ell - 1) // NN, ell)
        if pow(th, 25, ell) != 1:
            break
        t += 1
    c = 0; anyone = False
    for k in range(1, NN):
        if k % 5 == 0:
            continue
        W = 1
        for j in range(NN):
            W = W * pow(v[j], pow(th, k * j, ell), R) % R
        if W == 1:
            anyone = True
        c += W
    c %= 2 ** 64
    # second prime above R: random z' of order 625
    rng = random.Random(ell)
    while True:
        x = rng.randrange(2, R - 1)
        z2 = pow(x, (R - 1) // MM, R)
        if pow(z2, MM // 5, R) != 1:
            break
    _, d2 = dvec(R, ell, z2)
    g2 = gcddeg(d2, ell)
    return dict(R_is_first=(R == R0), gdeg=g1, gdeg2=g2, cs_match=(c == cs), some_W1=anyone)


if __name__ == '__main__':
    lines = [l.split() for l in open(sys.argv[1]) if l[0].isdigit()]
    bad = 0
    for L in lines:
        ell, R, tries, cs = map(int, L)
        r = check(ell, R, cs)
        ok = isinstance(r, dict) and r['gdeg'] == 0 and r['gdeg2'] == 0 and r['cs_match'] and not r['some_W1']
        if not ok:
            bad += 1
        print(ell, R, tries, r, 'OK' if ok else 'MISMATCH', flush=True)
    print('# lines %d, mismatches %d' % (len(lines), bad))
