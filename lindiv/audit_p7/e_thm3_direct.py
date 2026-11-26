#!/usr/bin/env python3
"""Conclusion of Theorem 3 checked directly from the definition (no closed formula, no lemma):
S(chi) != 0 for all chi of order 7^n   <=>   gcd( sum_j c_j X^j , Phi_{7^n}(X) ) = 1 in F_ell[X].
usage: e_thm3_direct.py ell nmax"""
import sys
from flint import nmod_poly
from common import params, n1_p7, brute_c
p = 7
ell, nmax = int(sys.argv[1]), int(sys.argv[2])
s, f = params(p, ell)
n1 = n1_p7(ell, s)
for n in range(1, nmax + 1):
    c, idx = brute_c(p, ell, n)
    pn = p ** n
    C = nmod_poly([int(x) for x in c], ell)
    big = nmod_poly([ell - 1] + [0] * (pn - 1) + [1], ell)
    low = nmod_poly([ell - 1] + [0] * (pn // p - 1) + [1], ell)
    phi = big // low
    g = C.gcd(phi)
    print(f"ell={ell} (s,f)=({s},{f}) n1={n1} n={n}: deg gcd(sum c_j X^j, Phi_(7^n)) = {g.degree()}"
          f"  -> {'all S(chi) != 0' if g.degree() == 0 else 'some S(chi) = 0'}", flush=True)
