"""Independent slow check of luf3.c (Lemma U, layer n = 3, p = 5, ell = 1 mod 125), with discrete logarithms and a
polynomial gcd over F_ell (PARI), i.e. the lemma's condition as stated:
    gcd( sum_j d_j X^j , Phi_125(X) ) = 1 in F_ell[X],   v_j = omega^{d_j}.
Input: lines "ell R tries checksum" from `luf3 lo hi list`.  For each line: R prime (PARI isprime), R = 1 mod 2*ell*625,
z by the same rule, eta conjugates computed directly as prod (1 - z^{6^{j+1} delta}) / (1 - z^{6^j delta}),
d_j = znlog(v_j, omega) (omega of order ell), gcd over F_ell, and the checksum sum_k omega^{D(theta^k)} with
theta chosen by the rule of luf3.c.  (Only the R printed is re-checked, not the rejected ones.)
Usage: python3 luf3_slow.py FILE [max_lines]"""
import sys, cypari2
pari = cypari2.Pari()

NN, MM = 125, 625


def check(ell, R, cs):
    out = []
    if not pari.isprime(R): return 'R not prime'
    if (R - 1) % (2 * ell * MM): return 'R != 1 mod 2 ell 625'
    if not pari.isprime(ell) or ell % 125 != 1: return 'bad ell'
    # z: first x with z = x^((R-1)/625) of order exactly 625
    x = 2
    while True:
        z = pow(x, (R - 1) // MM, R)
        if pow(z, MM // 5, R) != 1: break
        x += 1
    Delta = sorted({pow(a, 125, MM) for a in range(1, 5)})
    if len(Delta) != 4: return 'Delta'
    def eta_conj(j):     # sigma^j(eta_3) mod r, sigma <-> 6
        g0 = pow(6, j, MM); g1 = g0 * 6 % MM
        num = den = 1
        for d in Delta:
            num = num * (1 - pow(z, g1 * d % MM, R)) % R
            den = den * (1 - pow(z, g0 * d % MM, R)) % R
        return num * pow(den, -1, R) % R
    e = (R - 1) // ell
    v = [pow(eta_conj(j), e, R) for j in range(NN)]
    # omega: generator of mu_ell in F_R
    y = 2
    while pow(y, e, R) == 1: y += 1
    omega = pow(y, e, R)
    om = pari.Mod(omega, R)
    d = [int(pari.znlog(pari.Mod(vj, R), om, ell)) if vj != 1 else 0 for vj in v]
    for vj, dj in zip(v, d):
        if pow(omega, dj, R) != vj: return 'znlog failed'
    P = pari('Pol(%s, x)' % str(list(reversed(d)))) * pari.Mod(1, ell)
    g = pari.gcd(P, pari.polcyclo(125) * pari.Mod(1, ell))
    gdeg = int(pari.poldegree(g))
    # checksum with theta as in luf3.c
    t = 2
    while True:
        th = pow(t, (ell - 1) // NN, ell)
        if pow(th, 25, ell) != 1: break
        t += 1
    c = 0
    for k in range(1, NN):
        if k % 5 == 0: continue
        Dk = sum(dj * pow(th, k * j, ell) for j, dj in enumerate(d)) % ell
        c += pow(omega, Dk, R)
    c %= 2**64
    return gdeg, c == cs


if __name__ == '__main__':
    lines = [l.split() for l in open(sys.argv[1]) if l[0].isdigit()]
    mx = int(sys.argv[2]) if len(sys.argv) > 2 else len(lines)
    bad = 0
    for L in lines[:mx]:
        ell, R, tries, cs = int(L[0]), int(L[1]), int(L[2]), int(L[3])
        r = check(ell, R, cs)
        ok = isinstance(r, tuple) and r[0] == 0 and r[1]
        if not ok: bad += 1
        print(ell, R, tries, 'gcd-degree %s checksum-match %s' % r if isinstance(r, tuple) else r, 'OK' if ok else 'MISMATCH', flush=True)
    print('# checked %d lines, mismatches %d' % (min(mx, len(lines)), bad))
