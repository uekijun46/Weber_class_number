# Audit of paper/class_number_one.tex, row m = 59 of Table 4: the range N(a) >= N_far = 10^89.658 (the number A_2 of Proposition 5.4,
# sigma_2 = 51/100).  FLOATING POINT check with mpmath, independent of kernel2/; not a proof.
# The record (kernel2/out/R_k59_1e6_deg4.txt) bounds A_2 zeta_K(2 sigma_2) by [8.67534e+67 +/- 1.03e+61] with a crude bound for |g|.
# Here g(y^2/D) is evaluated at points y >= N_far by numerical integration of its definition, and max(0, -g) y^(2 sigma_2) zeta_K(1.02)
# is compared with that bound.  The functions psi, g_at and zetaK are the same as in check_k59_bound.py.
import sys
from mpmath import mp, mpf, mpc, log, exp, pi, loggamma, quad, zeta, dirichlet, re, linspace, findroot, digamma, power

mp.dps = 30
p = 59; N = p; M = p * p
D_log = 2 * (p - 1) * log(p)
psi_c = [mpf(156567) / 2500000, mpf(398679) / 100000, mpf(-2373) / 2500]
def psi(s):
    u2 = (s - mpf(1) / 2) ** 2
    return psi_c[0] + psi_c[1] * u2 + psi_c[2] * u2 * u2

def g_at(l10y):
    Lx = N * log(pi) + 2 * l10y * log(10) - D_log             # log(pi^N x), x = y^2/D
    c0 = findroot(lambda c: N * digamma(c) - Lx, (mpf("0.001"), mpf(100)), solver="anderson")
    f = lambda t: re(exp(-mpc(c0, t) * Lx + N * loggamma(mpc(c0, t))) * (4 * mpc(c0, t) - 1) * psi(2 * mpc(c0, t)))
    return quad(f, linspace(0, 8, 65)) / (mpf(2) ** N * pi)

def zetaK(s):
    g = next(x for x in range(2, M) if x % p and all(pow(x, (p - 1) * p // r, M) != 1 for r in (2, 29, 59)))
    dl = {}; x = 1
    for k in range((p - 1) * p): dl[x] = k; x = x * g % M
    val = zeta(s)
    for e in range(1, N):
        chi = [0] * M
        for a, k in dl.items(): chi[a] = exp(2j * pi * mpf(e * (k % p)) / p)
        val *= dirichlet(s, chi)
    return re(val)

mp.dps = 20
z2 = zetaK(mpf("1.02"))
mp.dps = 30
print("zeta_K(1.02) = %s" % mp.nstr(z2, 10))
sig2 = mpf(51) / 100; rec = mpf("8.67534e67"); worst = mpf(0); pts = []
l = mpf("89.658")
while l <= 110:
    pts.append(l); l += mpf("0.05") if l < 92 else mpf("0.5")
for l in pts:
    gv = g_at(l); wv = max(mpf(0), -gv) * power(10, 2 * sig2 * l) * z2
    worst = max(worst, wv)
    if l == pts[0] or l in (mpf("90.008"), mpf("91.008")) or l > 108:
        print("log10 y = %s: g(y^2/D) = %s, max(0, -g) y^(1.02) zeta_K(1.02) = %s" % (mp.nstr(l, 6), mp.nstr(gv, 8), mp.nstr(wv, 6)))
print("largest value at the %d points from 10^89.658 to 10^110: %s     record: A_2 zeta_K(2 sigma_2) <= 8.67534e+67" % (len(pts), mp.nstr(worst, 6)))
ok = worst <= rec
print("OK" if ok else "MISMATCH")
sys.exit(0 if ok else 1)
