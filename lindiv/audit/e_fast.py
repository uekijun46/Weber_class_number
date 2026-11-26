# Audit (e), part 2: Theorem 1' for ALL primes ell < 10^6 with ell-1 <= 5^s(5^s-1), with the auditor's own
# evaluation of W_1 by prefix sums along the progression q*t (validated against the term-by-term sum of e_small.py).
# usage: python3 e_fast.py validate | python3 e_fast.py all LO HI
import sys, time
import numpy as np
from flint import nmod_poly
from aud_common import *
import e_small

class WF:
    def __init__(self, ell, s):
        self.ell = ell; self.q = q = 5 ** s
        a = np.arange(ell, dtype=np.int64)
        inv = np.ones(ell, dtype=np.int64); base = a.copy(); e = ell - 2      # a^(ell-2) mod ell, products < 2^63
        while e:
            if e & 1: inv = inv * base % ell
            base = base * base % ell; e >>= 1
        inv[0] = 0
        if ell < 2000 and any(int(inv[i]) * i % ell != 1 for i in range(1, ell)): raise RuntimeError('inv')
        t = np.arange(2 * ell, dtype=np.int64)
        self.B = np.concatenate(([0], np.cumsum(inv[(q % ell) * t % ell])))   # B[j] = sum_{t<j} 1/(q t), two periods
        self.qi = pow(q, -1, ell)
        self.inv = inv
    def W1(self, y, h, e):
        ell, q = self.ell, self.q
        top = (ell * q - 3) // 2 + h
        c = np.arange(q, dtype=np.int64)
        cnt = (top - c) // q + 1                      # number of u = c + q t in [0, top]   (top >= q always)
        t0 = (y + c) % ell * self.qi % ell
        val = ((cnt // ell) * (int(self.B[ell]) % ell) + self.B[t0 + cnt % ell] - self.B[t0]) % ell
        out = np.zeros(q, dtype=np.int64)
        np.add.at(out, e * c % q, val)
        return out % ell
    def V1(self, y, h, e):
        a = self.W1(y % self.ell, h, e % self.q)
        b = np.roll(self.W1((1 - y) % self.ell, 1 - h, (-e) % self.q), -(e % self.q))
        return (a + b) % self.ell

def test(ell, e=1, maxpairs=400):
    s, f = sf(ell); q = 5 ** s
    w = WF(ell, s)
    mod = nmod_poly([ell - 1] + [0] * (q - 1) + [1], ell)
    Phi = nmod_poly(phi5(s), ell)
    def pw(v): return pow(nmod_poly([int(t) for t in v], ell), q, Phi)
    v00 = w.V1(0, 0, e)
    if not np.array_equal(v00, 2 * w.W1(0, 0, e % q) % ell): raise RuntimeError('V1 != 2 W1')
    base = pw(v00); g = Phi; used = 0
    half = (ell + 1) // 2
    for y in range(ell):
        for h in (0, 1):
            if (y, h) == (0, 0): continue
            used += 1
            g = g.gcd(pw(w.V1(y, h, e)) - base)
            if g.degree() == 0: return True, used, s, f
            if used >= maxpairs: return False, used, s, f
    return False, used, s, f

if __name__ == '__main__':
    if sys.argv[1] == 'validate':
        bad = 0; n = 0
        for ell in (3, 7, 11, 13, 19, 43, 101, 149, 251, 307, 443, 1249):
            s, f = sf(ell); q = 5 ** s; w = WF(ell, s)
            inv = np.zeros(ell, dtype=np.int64)
            for a in range(1, ell): inv[a] = pow(a, -1, ell)
            for y in sorted({0, 1, 2, ell // 2, (ell + 1) // 2, ell - 1}):
                for h in (0, 1):
                    for e in (1, 2, q - 1, 7 % q):
                        n += 1
                        if not np.array_equal(w.W1(y % ell, h, e), e_small.W1(y % ell, h, e, ell, q, inv)): bad += 1
        print('fast W1 vs term-by-term W1: %d comparisons, %d mismatches' % (n, bad))
    else:
        lo, hi = int(sys.argv[2]), int(sys.argv[3])
        PR = [p for p in sieve(hi - 1) if p >= lo and p not in (2, 5) and e_small.needs(p)]
        nok = 0; t0 = time.time()
        for ell in PR:
            ok, used, s, f = test(ell)
            nok += ok
            print(ell, 's=%d f=%d' % (s, f), 'OK' if ok else 'NOT-OK', 'pairs', used, flush=True)
        print('# tested', len(PR), 'ok', nok, 'time %.0f' % (time.time() - t0))
