# Audit (b): exhaustive check of Lemma L, and of the way it is used in the proof of Theorem 1
# (through k in [0,5^{n-s}) and the actual quantities x_delta, e_delta of Proposition F).
import sys, time
import numpy as np
from aud_common import sf, n0_of, lemmaL_ok

def check(ell, n, verbose=True):
    s, f = sf(ell); N = n - s + 1; q = 5 ** s; P = 5 ** N; M = 5 ** (n + 1)
    iotaM = pow(2, 5 ** n, M)           # element of Delta, = 2 mod 5
    iota = iotaM % P
    g = pow(6, 5 ** (n - s), 5 ** (N + s + 2)); v = ((g - 1) // P) % q
    res = {}
    for b in range(1, q, 5):
        # all x in (0,5^N) with x = b mod 5^s
        x = np.arange(b, P, q, dtype=np.int64)
        # x' = iota*x mod 5^N  (avoid overflow: use python ints if needed)
        if P < 2 ** 31:
            xp = (x * iota) % P
        else:
            xp = np.array([(int(t) * iota) % P for t in x], dtype=np.int64)
        code = ((x % ell) * 2 + (2 * x < P)) * (2 * ell) + (xp % ell) * 2 + (2 * xp < P)
        cnt = np.bincount(code, minlength=4 * ell * ell)
        res[b] = int((cnt == 0).sum())
    # the b actually used in the proof: b = v^{-1}; then check through k that e_1 = 1, e_iota = iota^{-1}
    b0 = pow(v, -1, q)
    miss_all = sum(1 for b in res if res[b])
    # direct check via k (only when 5^{n-s} is small enough)
    direct = None
    if 5 ** (n - s) <= 3 * 10 ** 6:
        seen = set(); x = 1
        for k in range(5 ** (n - s)):
            a = x                      # 6^k mod M
            x1 = a % P; xi = (iotaM * a % M) % P
            e1 = pow(x1 * v, -1, q); ei = pow(xi * v, -1, q)
            if e1 == 1:
                if ei != pow(iotaM, -1, q): raise RuntimeError('e_iota != iota^-1')
                seen.add((x1 % ell, 2 * x1 < P, xi % ell, 2 * xi < P))
            x = x * 6 % M
        direct = 4 * ell * ell - len(seen)
    if verbose:
        print('ell=%d s=%d n=%d N=%d  hypothesis of Lemma L %s; tuples 4*ell^2=%d; classes b with a missing tuple: %d of %d; '
              'missing for b=v^-1: %d; via k with e_1=1: missing %s'
              % (ell, s, n, N, lemmaL_ok(ell, s, n), 4 * ell * ell, miss_all, len(res), res[b0], direct), flush=True)
    return res

if __name__ == '__main__':
    for ell in (3, 7, 11, 13, 19, 31, 43, 101, 149, 251, 331):
        s, f = sf(ell); n0 = n0_of(ell, s)
        if 5 ** (n0 - 2 * s + 1) > 3 * 10 ** 8: print(ell, 'too large'); continue
        check(ell, n0)
        if n0 - 1 >= 2 * s - 1: check(ell, n0 - 1)
