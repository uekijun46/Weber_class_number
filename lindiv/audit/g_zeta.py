# Audit: does the truth of the gcd condition of Lemma U depend on the choice of zeta (i.e. of the prime above R)?
# README sec. 2 and the docstring of units2.py claim that it does not.  Replacing zeta by zeta^(6^a) replaces
# d_j = phi(tau^j eta) by phi(sigma^a tau^j eta); for a not divisible by 5^(n-r) this is not a cyclic shift.
import sys
from aud_common import *
from c_certs import Dlog, read_lines, parse

def truth_by_shift(ell, s, n, R, amax):
    r = min(n, s); M = 5 ** (n + 1)
    g = 2
    while True:
        z = pow(g, (R - 1) // M, R); w = pow(g, (R - 1) // ell, R)
        if pow(z, M // 5, R) != 1 and w != 1: break
        g += 1
    iota = pow(2, 5 ** n, M); Delta = [1, iota, M - 1, M - iota]
    dl = Dlog(w, ell, R); step = 5 ** (n - r); q = 5 ** r; Phi = phi5(r); e = (R - 1) // ell
    out = []
    for a in range(min(step, amax)):
        d = []
        for j in range(q):
            t = pow(6, a + step * j, M); num = den = 1
            for dlt in Delta:
                c = dlt * t % M
                den = den * (1 - pow(z, c, R)) % R; num = num * (1 - pow(z, 6 * c % M, R)) % R
            d.append(dl(pow(num * pow(den, -1, R) % R, e, R)))
        out.append(len(pgcd(d, Phi, ell)) == 1)
    return out

if __name__ == '__main__':
    want = [int(x) for x in sys.argv[1:]] or [3, 11, 31, 41, 61, 71, 101, 151, 251]
    L = {int(ln.split()[0]): ln for fn, ln in read_lines()}
    tot = mixed = 0
    for ell in want:
        ell, s, f, n0, R, exc = parse(L[ell])
        for n in range(s + 1, n0):
            Rn = exc.get(n, R)
            T = truth_by_shift(ell, s, n, Rn, 25)
            tot += 1
            if len(set(T)) > 1:
                mixed += 1
                print('ell=%d s=%d f=%d n=%d R=%d: gcd condition true for %d and false for %d of the first %d conjugate choices of zeta; a=0: %s'
                      % (ell, s, f, n, Rn, sum(T), len(T) - sum(T), len(T), T[0]))
    print('(ell,n) pairs examined: %d, with a zeta-dependent truth value: %d' % (tot, mixed))
