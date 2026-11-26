# Audit: instances of the CONCLUSION of Theorem 1 / 1' (via Lemma R and sec. 4):
# for n = n0(ell), n0+1: for every irreducible factor P_i of Phi_{5^s} mod ell some S_k is nonzero mod P_i,
# i.e. gcd over k of gcd(S_k, Phi_{5^s}) = 1.  S_k from the closed formula (validated against the definition in a_propF.py).
# Also for some n < n0 (where the theorem says nothing; Lemma R may or may not succeed).
import sys
from flint import nmod_poly
from aud_common import *
from a_propF import formula

def run(ell, n, kmax=400):
    s, f = sf(ell)
    g = nmod_poly(phi5(s), ell); used = 0
    for k in range(min(5 ** (n - s), kmax)):
        g = g.gcd(nmod_poly(formula(ell, n, k), ell)); used += 1
        if g.degree() == 0: break
    return g.degree() == 0, used

if __name__ == '__main__':
    for ell in (3, 7, 11, 13, 17, 19, 23, 29, 31, 41, 43, 61, 101, 151):
        s, f = sf(ell); n0 = n0_of(ell, s)
        res = []
        for n in list(range(max(2 * s - 1, 1), n0)) + [n0, n0 + 1]:
            ok, used = run(ell, n)
            res.append('%d:%s(%d)' % (n, 'ok' if ok else 'NO', used))
        print('ell=%d s=%d f=%d n0=%d  n:result(number of k used; at most 400 tried)  %s' % (ell, s, f, n0, ' '.join(res)), flush=True)
