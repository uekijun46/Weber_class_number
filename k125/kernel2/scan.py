"""Rigorous upper bound for NEG = sum_{N a >= Y0} max(0, -g^psi(N a^2/D)).

For ell = log N in [a, b] (m = (a+b)/2, delta = b - a), Taylor's theorem gives
    |g(ell) - g(m) - g'(m)(ell - m)| <= sup_{[a,b]} |g''| delta^2 / 8,
with g(m), g'(m) enclosed by the residue series (gpsi.Kernel, for P and for Q1 = -2zP) and sup|g''| bounded by the
crude bound for Q2 = 4z^2 P on the line Re z = c (any c > 0; e^{-Lam c} is largest at ell = a).
So  max(0, -g) <= max(0, -(g(m) - |g'(m)| delta/2 - D2 delta^2/8))  on [a, b], and on [a,b] we use N^{2 sigma} <= e^{2 sigma b}.
Far range N >= N_far: |g(N^2/D)| N^{2 sigma'} <= crude(P, c) e^{-Lam(ell_far) c} e^{2 sigma' ell_far} for c >= sigma'.
"""
import math
from fractions import Fraction as Fr
from flint import arb, ctx
from gpsi import Kernel, Crude, zmul
from scipy.special import digamma
from scipy.optimize import brentq

LN10 = math.log(10)


def saddle(n, Lam):
    f = lambda c: n * digamma(c) - Lam
    hi = 1.0
    while f(hi) < 0: hi *= 2
    return brentq(f, 1e-9, hi, xtol=1e-12)


class Scanner:
    def __init__(self, F, P, precs=(320, 640, 1280, 2560), cratio=1.02):
        self.F, self.P, self.n = F, P, F.n
        self.K0 = [Kernel(F.n, F.D, P, prec=pr, Kmax=80) for pr in precs]
        self.K1 = [Kernel(F.n, F.D, zmul(P, 1), prec=pr, Kmax=80) for pr in precs]
        self.Q2 = zmul(P, 2)
        self.cr = Crude(F.n, len(self.Q2))
        self.cratio = cratio
        self.nevals = 0

    def cgrid(self, cf):
        """nearby exactly representable c values (Fractions) on a geometric grid."""
        j = round(math.log(cf / 0.01) / math.log(self.cratio))
        out = []
        for jj in (j - 1, j, j + 1):
            c = 0.01 * self.cratio ** jj
            out.append(Fr(round(c * 4096), 4096))
        return [c for c in out if c > 0]

    def crude(self, Q, ell, cmin=0.0):
        """min over a few grid c (>= cmin) of the crude bound of |int Q| at ell (arb, upper)."""
        old = ctx.prec; ctx.prec = 128
        Lam = self.K0[0].Lam(arb(ell))
        ctx.prec = old
        cf = max(saddle(self.n, float(Lam.mid())), float(cmin) * 1.0001, 0.011)
        best = None
        for c in self.cgrid(cf):
            if c < cmin: continue
            b = self.cr.bound(Q, c, Lam, self.n)
            if best is None or b < best: best = b
        if best is None:
            c = Fr(math.ceil(cmin * 4096 + 1), 4096)
            best = self.cr.bound(Q, c, Lam, self.n)
        return best

    def val(self, Ks, ell):
        for Kn in Ks:
            v, K = Kn.value(arb(ell))
            self.nevals += 1
            if v.rad() < 1e-6 * abs(v.mid()) and v.is_finite():
                return v
        return v

    def interval(self, a, b):
        """returns (lower bound of g on [a,b], upper bound of |g| on [a,b], g(m))"""
        m = (a + b) / 2  # a double in [a, b] (not necessarily the exact midpoint)
        hh = arb(max(arb(m) - arb(a), arb(b) - arb(m)).upper())  # exact: max |ell - m| on [a, b]
        g0 = self.val(self.K0, m); g1 = self.val(self.K1, m)
        D2 = self.crude(self.Q2, a)
        err = abs(g1) * hh + D2 * hh ** 2 / 2
        lo = (g0 - err).lower()
        up = (abs(g0) + err).upper()
        return lo, up, g0

    def scan(self, l10a, l10b, step10=1 / 64, maxdepth=8, tight=0.01, log=None):
        """Scan ell in [log(10^l10a), log(10^l10b)].  Returns list of (b, negpart) (arb) and stats."""
        recs = []
        stack = []
        a0 = l10a * LN10; b0 = l10b * LN10
        nint = math.ceil((b0 - a0) / (step10 * LN10))
        h = (b0 - a0) / nint
        for i in range(nint):
            stack.append((a0 + i * h, a0 + (i + 1) * h if i < nint - 1 else b0, 0))
        stack.reverse()
        namb = 0; nneg = 0; npos = 0
        while stack:
            a, b, dep = stack.pop()
            lo, up, g0 = self.interval(a, b)
            if not (arb(lo).is_finite() and arb(up).is_finite() and g0.is_finite()):   # audit (k125b) B1: a NaN/inf enclosure
                raise SystemExit("FAILED: non-finite enclosure of g on [%r, %r]" % (a, b))   # would otherwise be recorded as neg = 0
            if lo > 0:
                npos += 1; continue
            # negative or ambiguous
            refine = False
            if dep < maxdepth:
                if g0 > 0: refine = True  # ambiguous near a zero / dip: try to prove positivity
                elif (-lo) > (1 + tight) * abs(g0).upper(): refine = True  # loose enclosure in the lobe
            if refine:
                m = (a + b) / 2
                stack.append((m, b, dep + 1)); stack.append((a, m, dep + 1))
                continue
            neg = arb(-lo) if lo < 0 else arb(0)
            if g0 > 0: namb += 1
            else: nneg += 1
            recs.append((b, neg.upper()))
        return recs, dict(npos=npos, nneg=nneg, namb=namb, nevals=self.nevals)


def sup_weighted(recs, sigma):
    """max over records of negpart * e^{2 sigma b} (arb upper bound)."""
    best = arb(0)
    for b, neg in recs:
        if neg > 0:
            v = (neg * (2 * arb(sigma) * arb(b)).exp()).upper()
            if v > best: best = arb(v)
    return best
