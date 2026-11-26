# Audit (c): independent re-verification of the unit certificates (Lemma U).
# usage: python3 c_certs.py MODE [args]   MODE = struct | full
#   struct : for every line of out/u_0.txt, out/u_1.txt: recompute s,f,n0, congruences, Pocklington for all moduli
#   full LO HI | full sample K SEED | full s4 : gcd condition for all layers 1..n0-1
import sys, random, math, time
from aud_common import *
from flint import nmod_poly
CROSS = True
import os
PROG = int(os.environ.get('PROG', '2000'))
GSTART = int(os.environ.get('GSTART', '2'))   # first candidate base for zeta, omega (GSTART=2 reproduces the generator's zeta in most cases)

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'out', '')

def read_lines():
    L = []
    for fn in ('u_0.txt', 'u_1.txt'):
        with open(OUT + fn) as fh:
            data = fh.read()
        if not data.endswith('\n'):          # last line may be partially written
            data = data[:data.rfind('\n') + 1]
        for ln in data.splitlines():
            if ln.strip(): L.append((fn, ln))
    return L

def parse(ln):
    t = ln.split()
    ell, s, f, n0, R = map(int, t[:5])
    exc = {}
    for w in t[5:]:
        a, b = w.split(':'); exc[int(a)] = int(b)
    return ell, s, f, n0, R, exc

def struct_check(fn, ln, PR):
    """returns list of problems (strings)"""
    P = []
    if ln.startswith('FAIL'): return ['FAIL line']
    try: ell, s, f, n0, R, exc = parse(ln)
    except Exception as e: return ['unparsable: %r' % e]
    if ell not in PR or ell in (2, 5): P.append('ell not an odd prime != 5')
    s2, f2 = sf(ell)
    if (s, f) != (s2, f2): P.append('s,f mismatch: mine %d %d' % (s2, f2))
    m0 = n0_of(ell, s2)
    if n0 != m0: P.append('n0 mismatch: mine %d' % m0)
    if not lemmaL_ok(ell, s2, n0) or n0 < 2 * s2: P.append('n0 does not satisfy hypotheses')
    mod0 = 2 * ell * 5 ** n0
    if R % mod0 != 1: P.append('R not 1 mod 2*ell*5^n0')
    ok, Fp = pocklington(R, [2, 5, ell])
    if not ok: P.append('R not proved prime (Fpart=%d)' % Fp)
    for n, Rn in exc.items():
        if not (1 <= n < n0): P.append('exception layer out of range')
        if Rn % (2 * ell * 5 ** (n + 1)) != 1: P.append('R_%d not 1 mod 2 ell 5^(n+1)' % n)
        ok, Fp = pocklington(Rn, [2, 5, ell])
        if not ok: P.append('R_%d not proved prime' % n)
    return P

class Dlog:
    """discrete log base w (order ell) in F_R^*, baby-step giant-step; table size m chosen from the expected
    number of logarithms (m = ell gives a full table)"""
    def __init__(self, w, ell, R, ndl=1):
        self.R = R; self.ell = ell
        m = int(math.isqrt(ell * max(1, ndl))) + 1
        self.m = m = min(ell, max(m, int(math.isqrt(ell)) + 1))
        self.tab = {}
        x = 1
        for i in range(m):
            self.tab.setdefault(x, i); x = x * w % R
        self.step = pow(w, -m, R)
    def __call__(self, v):
        x = v; R = self.R
        for k in range(self.ell // self.m + 2):
            i = self.tab.get(x)
            if i is not None: return (k * self.m + i) % self.ell
            x = x * self.step % R
        raise ValueError('no dlog')

def gcd_is_one(d, r, ell):
    """gcd(sum d_j X^j, Phi_{5^r}) = 1 in F_ell[X]?  own Euclid for r<=3; FLINT for larger degree
    (FLINT and the own routine are compared on all r<=3 cases when CROSS is set)."""
    Phi = phi5(r)
    if r <= 3:
        mine = len(pgcd(d, Phi, ell)) == 1
        if CROSS:
            fl = nmod_poly(d, ell).gcd(nmod_poly(Phi, ell)).degree() == 0
            if fl != mine: raise RuntimeError('gcd implementations disagree')
        return mine
    return nmod_poly(d, ell).gcd(nmod_poly(Phi, ell)).degree() == 0

DLC = {}; NDL = [1]

def layer(ell, s, n, R, maxshift=40, gen=None):
    """Lemma U for layer n with modulus R. returns (ok, shift_used, first_shift_ok)"""
    r = min(n, s); M = 5 ** (n + 1)
    if R % (2 * ell * M) != 1: return False, None, None
    g = GSTART
    while True:
        z = pow(g, (R - 1) // M, R); w = pow(g, (R - 1) // ell, R)
        if pow(z, M // 5, R) != 1 and w != 1: break
        g += 1
    iota = pow(2, 5 ** n, M)
    if pow(iota, 2, M) != M - 1: raise RuntimeError('iota')
    Delta = [1, iota, M - 1, M - iota]
    key = (ell, R, w)
    if key not in DLC:
        DLC.clear(); DLC[key] = Dlog(w, ell, R, NDL[0])
    dl = DLC[key]
    if pow(w, ell, R) != 1: raise RuntimeError('omega')
    step = 5 ** (n - r); q = 5 ** r
    e = (R - 1) // ell
    first = None
    for a in range(min(step, maxshift)):
        d = []
        for j in range(q):
            t = pow(6, a + step * j, M)
            num = den = 1
            for dlt in Delta:
                c = dlt * t % M
                den = den * (1 - pow(z, c, R)) % R
                num = num * (1 - pow(z, 6 * c % M, R)) % R
            val = num * pow(den, -1, R) % R
            d.append(dl(pow(val, e, R)))
        if sum(d) % ell != 0 and n <= s:
            raise RuntimeError('norm relation violated')   # sum_j d_j = phi(N eta) = phi(+-1)=0 when r=n
        if gcd_is_one(d, r, ell):
            return True, a, (a == 0)
    return False, None, False

def full_check(ln):
    ell, s, f, n0, R, exc = parse(ln)
    bad = []; shifted = []
    NDL[0] = sum(5 ** min(n, s) for n in range(1, n0))
    for n in range(1, n0):
        Rn = exc.get(n, R)
        ok, a, first = layer(ell, s, n, Rn)
        if not ok: bad.append(n)
        elif a: shifted.append((n, a))
    return bad, shifted

if __name__ == '__main__':
    mode = sys.argv[1]
    lines = read_lines()
    t0 = time.time()
    if mode == 'struct':
        PR = set(sieve(10 ** 6))
        seen = {}; nbad = 0; nexc = 0; exc_strong = 0; exc_weak = 0
        for fn, ln in lines:
            P = struct_check(fn, ln, PR)
            if P: nbad += 1; print('PROBLEM', fn, ln, P)
            else:
                ell, s, f, n0, R, exc = parse(ln)
                seen[ell] = seen.get(ell, 0) + 1
                for n, Rn in exc.items():
                    nexc += 1
                    if Rn % (2 * ell * 5 ** n0) == 1: exc_strong += 1
                    else: exc_weak += 1
        dup = [l for l, c in seen.items() if c > 1]
        want = [p for p in sorted(PR) if p not in (2, 5)]
        missing = [p for p in want if p not in seen]
        print('lines', len(lines), 'problems', nbad, 'distinct ell', len(seen), 'duplicates', len(dup))
        print('odd primes !=5 below 1e6:', len(want), 'missing:', len(missing), 'first missing:', missing[:10])
        # largest L such that all primes < L present
        print('complete up to (first missing prime):', missing[0] if missing else None)
        print('exceptional entries', nexc, 'of which = 1 mod 2 ell 5^n0:', exc_strong, 'only mod 2 ell 5^(n+1):', exc_weak)
        print('time %.1f' % (time.time() - t0))
    else:
        sel = []
        if sys.argv[2] == 'sample':
            K = int(sys.argv[3]); rnd = random.Random(int(sys.argv[4]))
            big = [x for x in lines if int(x[1].split()[0]) >= 3000 and not x[1].startswith('FAIL')]
            sel = rnd.sample(big, K)
        elif sys.argv[2] == 'all3':      # every line with s <= 3, split by position parity
            part = int(sys.argv[3])
            sel = [x for i, x in enumerate(sorted((y for y in lines if int(y[1].split()[1]) <= 3), key=lambda y: int(y[1].split()[0]))) if i % 2 == part]
        elif sys.argv[2] == 'seq':       # lines with s == S and ell >= 10^5
            S = int(sys.argv[3])
            sel = [x for x in lines if int(x[1].split()[1]) == S and int(x[1].split()[0]) >= 10 ** 5]
            if len(sys.argv) > 4:      # optional split by position parity
                sel.sort(key=lambda x: int(x[1].split()[0])); sel = sel[int(sys.argv[4])::2]
        elif sys.argv[2] == 's4':
            sel = [x for x in lines if int(x[1].split()[1]) >= 4 and int(x[1].split()[0]) < 10 ** 5]
        else:
            lo, hi = int(sys.argv[2]), int(sys.argv[3])
            sel = [x for x in lines if lo <= int(x[1].split()[0]) < hi]
        sel.sort(key=lambda x: int(x[1].split()[0]))
        nok = 0; nlay = 0; nshift = 0
        for cnt_, (fn, ln) in enumerate(sel):
            if cnt_ and cnt_ % PROG == 0: print('# progress: %d lines done, all ok so far: %s, next ell %s, %.0fs' % (cnt_, nok == cnt_, ln.split()[0], time.time() - t0), flush=True)
            bad, shifted = full_check(ln)
            ell, s, f, n0, R, exc = parse(ln)
            nlay += n0 - 1
            if bad: print('LAYERFAIL', ln, 'layers', bad, flush=True)
            else: nok += 1
            if shifted: nshift += 1; print('SHIFT', ell, s, f, n0, shifted, flush=True)
        print('checked lines', len(sel), 'all layers ok', nok, 'layers', nlay, 'lines needing a shifted zeta', nshift,
              'time %.1f' % (time.time() - t0))
        if sel: print('ell range', sel[0][1].split()[0], sel[-1][1].split()[0])
