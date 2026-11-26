# p = 7: the difference identity checked against the DEFINITION of the sums (no closed formula), ell = 3, 5 at n = n1.
import numpy as np
from refl_p import params, brute_c, brute_St, delta_set
from twopoint7 import witness, predicted, p
from units3 import n1_p7
for ell in (3, 5):
    s, f = params(p, ell); n = n1_p7(ell, s); M = p ** (n + 1); g = 1 + p
    info, found, D1 = witness(ell, n)
    c = brute_c(p, ell, n)
    # discrete logarithm of alpha = 1 mod 7 to the base g:  g^j = alpha mod M
    def dlog(al):
        j = 0; cur = 1
        # g has order 7^n; solve digit by digit
        for i in range(n):
            # find digit t with g^(j + t 7^i) = al mod 7^(i+2)
            mod = p ** (i + 2)
            for t in range(p):
                if pow(g, j + t * p ** i, mod) == al % mod:
                    j += t * p ** i
                    break
            else:
                raise RuntimeError("dlog")
        return j
    for al in found:
        d = (brute_St(p, n, s, c, dlog(al)) - brute_St(p, n, s, c, dlog(al + D1))) % ell
        pr = predicted(p, ell, n, s, al)
        print(f"ell={ell} n={n} alpha={al} alpha'={al + D1}: St(alpha)-St(alpha') from the definition = {d.tolist()}, predicted {pr.tolist()}:",
              "ok" if (d == pr).all() else "MISMATCH", flush=True)
