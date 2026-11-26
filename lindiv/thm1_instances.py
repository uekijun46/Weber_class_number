# Direct check of the conclusion of Theorem 1/1' at n = n0 and n0+1 for a few small ell:
# for every irreducible factor P_i of Phi_{5^s} mod ell, some S_k (brute force) is nonzero mod P_i.
import numpy as np
from refl5g import params, n0, brute_S, phi, to_poly, p
for ell in (3, 11, 13, 19, 7):
    s, f = params(ell)
    for n in (n0(ell, s), n0(ell, s) + 1):
        if ell * p ** (n + 1) > 3 * 10 ** 7:
            continue
        B = brute_S(ell, n, s)
        Phi = phi(ell, s)
        rem = Phi
        nz = 0
        for k in range(B.shape[0]):
            g = to_poly(B[k], ell) % Phi
            rem = rem.gcd(g)
            nz += 1 if g != 0 else 0
        print(f"ell={ell} (s={s},f={f}) n={n} (n0={n0(ell,s)}): gcd of all S_k with Phi has degree {rem.degree()}"
              f" (0 means every component has a nonzero S_k); nonzero S_k: {nz} of {B.shape[0]}", flush=True)
