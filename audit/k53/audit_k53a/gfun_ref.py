"""Friedman's weight g_n(x) for totally real fields of degree n.

g_n(x) = 2^{-n} (1/2 pi i) int_{(c)} (pi^n x)^{-z} (4z-1) Gamma(z)^n dz,  c > 0.

Method R (residue): shift the line to Re z = -1/2.  Then
  2^n g_n(x) = Res_{z=0} [e^{Lz} (4z-1) Gamma(z)^n] + E,   L = -log(pi^n x),
with |E| <= (1/2pi) (pi^n x)^{1/2} int |4z-1| |Gamma(z)|^n dt  on z = -1/2 + it, and
|Gamma(-1/2+it)|^2 = pi / (cosh(pi t) (1/4 + t^2)).
The residue is the coefficient of z^{n-1} in e^{Lz}(4z-1)Gamma(1+z)^n (exact power series in Arb).

Method C (contour): rigorous Arb integration on Re z = c, |t| <= T, plus a tail bound.
"""
from flint import arb, acb, arb_series, ctx


def g_residue(n, logx):
    """Return an arb enclosure of g_n(x), x = exp(logx). Valid for any x > 0."""
    old = ctx.cap
    ctx.cap = n + 1
    try:
        L = -(n * arb.pi().log() + logx)
        z = arb_series([0, 1])
        s = (L * z).exp() * (4 * z - 1) * arb_series.gamma(1 + z) ** n
        res = s.coeffs()[n - 1] if len(s.coeffs()) >= n else arb(0)
    finally:
        ctx.cap = old
    # Remainder bound on Re z = -1/2.
    # |4z-1| = sqrt(9+16t^2) <= 3 + 4|t|;  |Gamma|^n <= (4 pi)^{n/2} * min(1, 2^{n/2} e^{-n pi |t|/2})
    # int_R (3+4|t|) * 2^{n/2} e^{-n pi |t|/2} dt = 2^{n/2} * (2*3*2/(n pi) + 2*4*(2/(n pi))^2)
    npi = n * arb.pi()
    integral = (4 * arb.pi()) ** (arb(n) / 2) * arb(2) ** (arb(n) / 2) * (12 / npi + 8 * (2 / npi) ** 2)
    E = (n * arb.pi().log() + logx).exp().sqrt() / (2 * arb.pi()) * integral
    val = (res + arb(0, E.mid() + E.rad())) / arb(2) ** n
    return val


def g_contour(n, logx, c, T=12):
    """Rigorous contour integration on Re z = c, 0 <= t <= T, plus tail bound for t >= T (needs c >= 1/4, T >= 8)."""
    lpx = n * arb.pi().log() + logx  # log(pi^n x)

    def f(t, analytic):
        z = acb(c) + acb(0, 1) * t
        if analytic and not (z.real > 0):
            return acb("nan")
        return (-z * lpx).exp() * (4 * z - 1) * z.gamma() ** n

    I = acb.integral(f, 0, T)
    k = 8
    # |Gamma(c+it)| <= Gamma(c+k)/t^k, |4z-1| <= (4c+3)t for t>=1, c>=1/4.
    cc = arb(c)
    tail = (-cc * lpx).exp() * (cc + k).gamma() ** n * (4 * cc + 3) / (arb(T) ** (k * n - 2) * (k * n - 2))
    re = I.real + arb(0, tail.mid() + tail.rad())
    return re / (arb(2) ** n * arb.pi())
