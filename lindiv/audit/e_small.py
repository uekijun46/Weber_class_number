# Audit (e): the finite check of Theorem 1' re-implemented from the README:
#   for every irreducible factor P_i of Phi_{5^s} mod ell, (y,h) -> V_1(y,h;1)^{5^s} mod P_i is not constant.
# V_1(y,h;e) = W_1(y,h,e) + Y^{-e} W_1(1-y,1-h,-e),  W_1(y,h,e) = sum_{0<=u<=U+h, y+u!=0} Y^{eu}/(y+u),  U=(ell*5^s-3)/2.
# usage: python3 e_small.py ell [ell ...]   |   python3 e_small.py range LO HI   |  python3 e_small.py files
import os
import sys, time
import numpy as np
from flint import nmod_poly
from aud_common import *

def W1(y, h, e, ell, q, inv):
    U = (ell * q - 3) // 2
    res = np.zeros(q, dtype=np.int64)
    CH = 1 << 24
    for a in range(0, U + h + 1, CH):
        u = np.arange(a, min(U + h + 1, a + CH), dtype=np.int64)
        w = inv[(y + u) % ell]
        res += np.bincount((e * u) % q, weights=w, minlength=q).astype(np.int64) % ell   # exact: sums < 2^53
    return res % ell

def V1(y, h, e, ell, q, inv):
    a = W1(y % ell, h, e % q, ell, q, inv)
    b = W1((1 - y) % ell, 1 - h, (-e) % q, ell, q, inv)
    b = np.roll(b, -(e % q))            # multiply by Y^{-e}
    return (a + b) % ell

def test(ell, maxpairs=60, e=1):
    s, f = sf(ell); q = 5 ** s
    inv = np.zeros(ell, dtype=np.int64)
    for a in range(1, ell): inv[a] = pow(a, -1, ell)
    mod = nmod_poly([ell - 1] + [0] * (q - 1) + [1], ell)       # Y^q - 1
    Phi = nmod_poly(phi5(s), ell)
    def pw(v):
        return pow(nmod_poly([int(t) for t in v], ell), q, mod)
    v00 = V1(0, 0, e, ell, q, inv)
    # audit identity V_1 = 2 W_1
    if not np.array_equal(v00, 2 * W1(0, 0, e % q, ell, q, inv) % ell): raise RuntimeError('V1 != 2 W1')
    base = pw(v00)
    g = Phi; used = 0
    pairs = [(0, 1)] + [(y, h) for y in range(1, ell) for h in (0, 1)]
    for (y, h) in pairs[:maxpairs]:
        used += 1
        g = g.gcd(pw(V1(y, h, e, ell, q, inv)) - base)
        if g.degree() == 0: return True, used, s, f
    return False, used, s, f

def needs(ell):
    s, f = sf(ell)
    return ell - 1 <= 5 ** s * (5 ** s - 1)

if __name__ == '__main__':
    OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'out', '')
    if sys.argv[1] == 'files':
        PR = [p for p in sieve(10 ** 6) if p not in (2, 5)]
        want = [p for p in PR if needs(p)]
        got = {}
        for fn in ('small_0.txt', 'small_1.txt'):
            for ln in open(OUT + fn):
                t = ln.split()
                if not t or t[0].startswith('#') or not t[0].isdigit(): print('non-data line:', fn, ln.strip()); continue
                ell = int(t[0]); s, f = sf(ell)
                good = (t[1] == 's=%d' % s and t[2] == 'f=%d' % f and t[3] == 'ok')
                got[ell] = got.get(ell, []) + [good]
        miss = [p for p in want if p not in got]
        bad = [p for p in got if not all(got[p]) or len(got[p]) != 1]
        extra = [p for p in got if p not in set(want)]
        print('primes needing Theorem 1\' below 1e6:', len(want), ' by s:',
              {s: sum(1 for p in want if sf(p)[0] == s) for s in range(1, 9) if any(sf(p)[0] == s for p in want)})
        print('listed', len(got), 'missing', miss, 'not ok / duplicated / s,f mismatch', bad, 'extra', extra)
        print('largest needed prime', max(want))
    else:
        if sys.argv[1] == 'range':
            PR = [p for p in sieve(int(sys.argv[3])) if p >= int(sys.argv[2]) and p not in (2, 5) and needs(p)]
        else:
            PR = [int(x) for x in sys.argv[1:]]
        nok = 0
        for ell in PR:
            t0 = time.time()
            ok, used, s, f = test(ell)
            nok += ok
            print(ell, 's=%d f=%d' % (s, f), 'needs1prime=%s' % needs(ell), 'OK' if ok else 'NOT-OK', 'pairs', used, '%.1fs' % (time.time() - t0), flush=True)
        print('tested', len(PR), 'ok', nok)
