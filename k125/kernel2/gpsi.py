"""Rigorous enclosures for the psi-kernel

    g^psi(x) = 2^{-n} (1/2 pi i) int_{(c)} (pi^n x)^{-z} P(z) Gamma(z)^n dz,   P(z) = (4z-1) psi(2z),

as a function of ell = log N, x = N^2 / D, Lam := log(pi^n x) = n log pi + 2 ell - log D.

psi is an even polynomial in u = s - 1/2 = 2z - 1/2 with rational coefficients a_k (psi = sum a_k u^{2k}),
so P(z) = 2u psi(u) is a polynomial in z with rational coefficients.

(1) Residue series (point values).  Moving the line to Re z = -K-1/2 crosses the poles z = -m (m = 0..K),
    each of order n.  With w = z + m:
      (pi^n x)^{-z} = e^{Lam m} e^{-Lam w},
      Gamma(z)^n = Gamma(1+w)^n / (w^n prod_{j=1}^m (w-j)^n)
                 = (-1)^{mn} (m!)^{-n} w^{-n} Gamma(1+w)^n prod_{j=1}^m (1 - w/j)^{-n},
    so Res_{z=-m} = (-1)^{mn} (m!)^{-n} e^{Lam m} [w^{n-1}] e^{-Lam w} P(w-m) A_m(w),
    A_m(w) = Gamma(1+w)^n prod_{j<=m} (1-w/j)^{-n}  (exact power series in Arb).
    Remainder on Re z = -K-1/2 (|Gamma(1/2+it)|^2 = pi/cosh(pi t) <= 2 pi e^{-pi|t|},
    |prod_{j=0}^K (z+j)| >= prod_{i=0}^K (i+1/2) = Gamma(K+3/2)/sqrt(pi)):
      |Gamma(-K-1/2+it)| <= C_K e^{-pi|t|/2},  C_K = sqrt(2) pi / Gamma(K+3/2),
      |P(-K-1/2+it)| <= sum_k |P^{(k)}(-K-1/2)/k!| |t|^k,
      |E_K| <= (1/2pi) e^{Lam(K+1/2)} C_K^n sum_k |P^{(k)}(-K-1/2)/k!| 2 k! / (n pi/2)^{k+1}.
    g^psi = 2^{-n} (sum_{m=0}^K Res_m + [-|E_K|, |E_K|]).

(2) Crude bound (any c > 0):  |d^j/d ell^j g^psi| <= 2^{-n} (1/2pi) e^{-Lam c}
        sum_k |Q_j^{(k)}(c)/k!| M_k(c),   Q_j(z) = (-2z)^j P(z),   M_k(c) = int_R |t|^k |Gamma(c+it)|^n dt,
    because d/d ell (pi^n x)^{-z} = -2z (pi^n x)^{-z} and |Q(c+it)| <= sum_k |Q^{(k)}(c)/k!| |t|^k.
    M_k(c) = 2 int_0^T t^k exp((n/2)(lgamma(c+it) + lgamma(c-it))) dt + tail, the integrand being analytic in
    |Im t| < c;  tail: |Gamma(c+it)| <= Gamma(c+k')/t^{k'}  =>  int_T^oo <= Gamma(c+k')^n T^{k+1-k'n}/(k'n-k-1).
"""
from fractions import Fraction as Fr
from flint import arb, acb, arb_series, ctx
import math


# ------------------------------------------------------------------ polynomials with Fraction coefficients
def pmul(a, b):
    r = [Fr(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i + j] += x * y
    return r


def padd(a, b):
    r = [Fr(0)] * max(len(a), len(b))
    for i, x in enumerate(a): r[i] += x
    for i, x in enumerate(b): r[i] += x
    return r


def P_from_psi(acoef):
    """psi = sum a_k u^{2k} (a_k Fractions), u = 2z - 1/2.  Returns P(z) = 2u psi(u) as coefficient list in z."""
    u = [Fr(-1, 2), Fr(2)]
    u2 = pmul(u, u)
    psi = [Fr(0)]; pw = [Fr(1)]
    for a in acoef:
        psi = padd(psi, [a * c for c in pw]); pw = pmul(pw, u2)
    return pmul([2 * c for c in u], psi)


def psi_at1(acoef):
    return sum(Fr(a) * Fr(1, 4) ** k for k, a in enumerate(acoef))


def ptaylor(P, z0):
    """Taylor coefficients of P at z0 (arb or Fraction): P(z0 + h) = sum b_k h^k."""
    n = len(P); b = []
    for k in range(n):
        s = 0
        for i in range(k, n):
            s += P[i] * math.comb(i, k) * z0 ** (i - k)
        b.append(s)
    return b


def peval(P, z):
    r = 0
    for c in reversed(P): r = r * z + c
    return r


def to_arb(P):
    return [arb(c.numerator) / c.denominator if isinstance(c, Fr) else arb(c) for c in P]


def zmul(P, j):
    """(-2z)^j P(z)"""
    r = list(P)
    for _ in range(j): r = pmul([Fr(0), Fr(-2)], r)
    return r


# ------------------------------------------------------------------ residue series
class Kernel:
    def __init__(self, n, D, P, prec=320, Kmax=40):
        """D: the discriminant (int).  P: list of Fractions (coefficients in z)."""
        self.n, self.P, self.prec, self.Kmax = n, P, prec, Kmax
        old = ctx.prec; ctx.prec = prec
        self.logD = arb(D).log()
        self.npilog = n * arb.pi().log()
        self.Pa = to_arb(P)
        self._B = {}
        self._E = {}
        ctx.prec = old

    def B(self, m):
        """coefficients b_k (k < n) of P(w-m) A_m(w), and prefactor (-1)^{mn}/(m!)^n."""
        if m in self._B: return self._B[m]
        n = self.n
        oldcap = ctx.cap; ctx.cap = n
        try:
            w = arb_series([0, 1])
            A = arb_series.gamma(1 + w) ** n
            for j in range(1, m + 1):
                A = A * (1 - w / j) ** (-n)
            Pw = arb_series([0])
            Pm = ptaylor(self.Pa, arb(-m))
            Pw = arb_series(Pm)
            S = (A * Pw).coeffs()
            S = S + [arb(0)] * (n - len(S))
        finally:
            ctx.cap = oldcap
        pre = (arb(-1) ** (m * n)) / arb.fac_ui(m) ** n
        self._B[m] = (S, pre)
        return self._B[m]

    def Ebound(self, K):
        """|E_K| <= e^{Lam(K+1/2)} * Ebound(K)."""
        if K in self._E: return self._E[K]
        n = self.n
        CK = arb(2).sqrt() * arb.pi() / (arb(K) + arb(3) / 2).gamma()
        q = ptaylor(self.Pa, arb(-K) - arb(1) / 2)
        a = n * arb.pi() / 2
        s = arb(0)
        for k, qk in enumerate(q):
            s += abs(qk) * 2 * arb.fac_ui(k) / a ** (k + 1)
        e = CK ** n * s / (2 * arb.pi())
        self._E[K] = e
        return e

    def Lam(self, ell):
        return self.npilog + 2 * ell - self.logD

    def value(self, ell, reltol=2.0 ** -40):
        """Enclosure of g^psi(N^2/D), ell = log N (arb, ideally exact).  Returns (arb, K used)."""
        old = ctx.prec; ctx.prec = self.prec
        try:
            ell = arb(ell)
            Lam = self.Lam(ell)
            n = self.n
            # powers (-Lam)^k / k!
            pw = [arb(1)]
            for k in range(1, n):
                pw.append(pw[-1] * (-Lam) / k)
            tot = arb(0)
            for K in range(0, self.Kmax + 1):
                S, pre = self.B(K)
                r = arb(0)
                for k in range(n):
                    r += S[n - 1 - k] * pw[k]
                tot += pre * (Lam * K).exp() * r
                E = (Lam * (arb(K) + arb(1) / 2)).exp() * self.Ebound(K)
                if E.upper() < reltol * abs(tot).lower() or K == self.Kmax:
                    break
            val = (tot + arb(0, E.upper())) / arb(2) ** n
            return val, K
        finally:
            ctx.prec = old


# ------------------------------------------------------------------ crude bounds
class Crude:
    """M_k(c) = int_R |t|^k |Gamma(c+it)|^n dt (rigorous upper bound), cached on c."""

    def __init__(self, n, kmax, prec=128):
        self.n, self.kmax, self.prec = n, kmax, prec
        self.cache = {}

    def M(self, c):
        """c: a Fraction or float (exactly representable); returns list of arb upper bounds M_0..M_kmax."""
        key = c
        if key in self.cache: return self.cache[key]
        old = ctx.prec; ctx.prec = self.prec
        try:
            n = self.n
            ca = arb(c) if not isinstance(c, Fr) else arb(c.numerator) / c.denominator
            T = max(8, int(3 * float(c) + 8)); kp = 6
            out = []
            for k in range(self.kmax + 1):
                def f(t, analytic, k=k):
                    z1 = acb(ca) + acb(0, 1) * t; z2 = acb(ca) - acb(0, 1) * t
                    if analytic and not (z1.real > 0 and z2.real > 0): return acb('nan')
                    v = ((z1.lgamma() + z2.lgamma()) * (arb(n) / 2)).exp()
                    return v * t ** k if k else v
                I = acb.integral(f, 0, T, rel_tol=arb(2) ** -20)
                tail = (ca + kp).gamma() ** n * arb(T) ** (k + 1 - kp * n) / (kp * n - k - 1)
                out.append((2 * (I.real + tail)).upper())
            out = [arb(x) for x in out]
            self.cache[key] = out
            return out
        finally:
            ctx.prec = old

    def bound(self, Q, c, Lam, n):
        """2^{-n} (1/2pi) e^{-Lam c} sum_k |Q^{(k)}(c)/k!| M_k(c)  (upper bound of |int|)."""
        old = ctx.prec; ctx.prec = self.prec
        try:
            ca = arb(c) if not isinstance(c, Fr) else arb(c.numerator) / c.denominator
            q = ptaylor(to_arb(Q), ca)
            M = self.M(c)
            s = arb(0)
            for k, qk in enumerate(q):
                s += abs(qk) * M[k]
            return ((-Lam * ca).exp() * s / (2 * arb.pi()) / arb(2) ** n).upper()
        finally:
            ctx.prec = old
