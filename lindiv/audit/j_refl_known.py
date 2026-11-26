# Audit: direction of Lemma R on fields of prime conductor p and prime degree d (class numbers from the literature):
# S(chi) = sum_{0<a<F/2, (a,F)=1} chi(a)/a  (F = ell*p) = sum_j c_j xi^j,  c_j = sum over a in g^j H of 1/a mod ell.
# If ell | h(K) then S(chi) = 0 for some chi of order d, i.e. gcd(sum c_j X^j, Phi_d) != 1 in F_ell[X].
from aud_common import *
from d_known import primroot

def test(p, d, ell):
    g = primroot(p); F = ell * p
    idx = {}
    for i in range(p - 1): idx[pow(g, i, p)] = i % d
    c = [0] * d
    for a in range(1, (F + 1) // 2):
        if a % p and a % ell:
            c[idx[a % p]] = (c[idx[a % p]] + pow(a, -1, ell)) % ell
    G = pgcd(c, [1] * d, ell)
    return len(G) == 1, c

for p, d, h in [(229, 2, 3), (257, 2, 3), (401, 2, 5), (313, 3, 7), (877, 3, 7), (191, 5, 11), (163, 3, 4), (13, 3, 1), (11, 5, 1), (31, 5, 1), (5, 2, 1), (13, 2, 1)]:
    for ell in (3, 5, 7, 11, 13):
        if ell in (d, p): continue
        ok, c = test(p, d, ell)
        v = 'consistent' if not (h % ell == 0 and ok) else 'INCONSISTENT'
        print('conductor %d degree %d h=%d ell=%d: all S(chi) != 0: %s  -> %s' % (p, d, h, ell, ok, v))
