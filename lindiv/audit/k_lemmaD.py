# Audit: Lemma D checked term by term:  V_1(y,1;e) - V_1(y,0;e) = 2 Y^{-(U+2)e} / (y - 1/2)  (0 if y = 1/2), in A.
import numpy as np
from aud_common import sf
from e_small import V1
tot = bad = 0
for ell in (3, 7, 11, 13, 19, 31, 43, 101):
    s, f = sf(ell); q = 5 ** s; U = (ell * q - 3) // 2
    inv = np.zeros(ell, dtype=np.int64)
    for a in range(1, ell): inv[a] = pow(a, -1, ell)
    half = (ell + 1) // 2
    for e in sorted({1, 2, 5 % q, q - 1, 7 % q}):
        for y in range(ell):
            d = (V1(y, 1, e, ell, q, inv) - V1(y, 0, e, ell, q, inv)) % ell
            exp = np.zeros(q, dtype=np.int64)
            if y != half: exp[(-(U + 2) * e) % q] = 2 * pow((y - half) % ell, -1, ell) % ell
            tot += 1; bad += not np.array_equal(d, exp)
print('Lemma D: %d cases (ell in 3,7,11,13,19,31,43,101; several e including e divisible by 5; all y), mismatches %d' % (tot, bad))
