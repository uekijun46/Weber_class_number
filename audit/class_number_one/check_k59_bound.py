# Audit of paper/class_number_one.tex, row m = 59 of Table 4 (written in the target for the first time; the audit docs/audit_k59.md
# did not recompute G_M^psi).  FLOATING POINT check with mpmath, independent of kernel2/ (no Arb, no code of the repository):
#   h R         from the cyclotomic units:  2^(p-1) h R = prod_{chi != 1} |sum_k chi(tau^k) log|tau^k(pi)||   (Lemma 6.1 and (2.1))
#   G_M^psi     by numerical integration of (5.2) on the line Re z = c, 0 <= t <= 3 (the Euler product in double precision)
#   zeta_K(2 sigma) = zeta(2 sigma) prod_chi L(2 sigma, chi)
#   g(y^2/D)    at some points y, by numerical integration of its definition (to compare with the reported largest negative part)
# This is not a proof; it tests the numbers 2.3207074e73, 1.0733e72 and 7.6823020e10 of the target.
import sys
from mpmath import mp, mpf, mpc, log, exp, pi, gamma, loggamma, quad, sqrt, fabs, zeta, dirichlet, re, linspace, findroot, digamma, power

mp.dps = 40
p = 59; N = p; M = p * p
H = [a for a in range(1, M) if a % p and pow(a, p - 1, M) == 1]
D_log = 2 * (p - 1) * log(p)                                  # log D, D = p^(2(p-1))
psi_c = [mpf(156567) / 2500000, mpf(398679) / 100000, mpf(-2373) / 2500]
def psi(s):
    u2 = (s - mpf(1) / 2) ** 2
    return psi_c[0] + psi_c[1] * u2 + psi_c[2] * u2 * u2
psi1 = psi(mpf(1))
print("psi(1) =", psi1)

# --- h R ---
def small_primes(n):
    s = bytearray([1]) * (n + 1); s[0] = s[1] = 0
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]: s[i * i::i] = bytearray(len(s[i * i::i]))
    return [i for i in range(n + 1) if s[i]]
ph = []
for k in range(N):
    b = pow(1 + p, k, M)
    ph.append(sum(log(fabs(1 - exp(2j * pi * mpf(b * a % M) / M))) for a in H))
w = exp(2j * pi / N)
prod = mpf(1)
for e in range(1, N):
    prod *= fabs(sum(w ** (e * k) * ph[k] for k in range(N)))
hR = prod / mpf(2) ** (p - 1)
print("h R (from the units)         = %s      record: [6.80156954607108e+84 +/- 9.95e+68]" % mp.nstr(hR, 16))

# --- the set P of the proof of Proposition 5.6 ---
P6 = small_primes(10 ** 6)
split = [q for q in P6 if q != p and pow(q, p - 1, M) == 1]
inert = [q for q in P6 if q < 2000 and q != p and pow(q, p - 1, M) != 1]
print("split primes below 1e6: %d, inert primes below 2000: %d" % (len(split), len(inert)))
import numpy as np
lsplit = np.log(np.array(split, dtype=np.float64)); linert = np.log(np.array(inert, dtype=np.float64)); lp = float(log(mpf(p)))
logpiN_D = N * log(pi) - D_log

def E_log(z):          # log of prod_{q in P} (1 - N(q)^(-2z))^(-1); the product is of moderate size, so double precision is enough here
    zc = complex(z)
    s = -np.log1p(-np.exp(-2 * zc * lp))
    s -= N * np.sum(np.log1p(-np.exp(-2 * zc * lsplit)))
    s -= np.sum(np.log1p(-np.exp(-2 * N * zc * linert)))
    return mpc(complex(s))

def integrand_G(t, c):
    z = mpc(c, t)
    return re(exp(-z * logpiN_D + N * loggamma(z) + E_log(z)) * (4 * z - 1) * psi(2 * z))

c = mpf("0.3720703125")
G = quad(lambda t: integrand_G(t, c), linspace(0, 3, 121)) / (mpf(2) ** N * pi)
G2 = quad(lambda t: integrand_G(t, mpf("0.42")), linspace(0, 3, 121)) / (mpf(2) ** N * pi)
tail = fabs(integrand_G(mpf(3), c)) / (mpf(2) ** N * pi)
print("G_M^psi (line c = 0.3720703125) = %s   record: [2.32070748776e+73 +/- 3.44e+61]" % mp.nstr(G, 14))
print("G_M^psi (line c = 0.42)         = %s   (the integral does not depend on c; integrand at t = 3: %s)" % (mp.nstr(G2, 14), mp.nstr(tail, 3)))

# --- zeta_K(2 sigma) ---
def zetaK(s):
    g = next(x for x in range(2, M) if x % p and all(pow(x, (p - 1) * p // r, M) != 1 for r in (2, 29, 59)))
    dl = {}; x = 1
    for k in range((p - 1) * p): dl[x] = k; x = x * g % M
    val = zeta(s)
    for e in range(1, N):
        chi = [0] * M                                         # chi(g^k) = exp(2 pi i e k / p): trivial on H = <g^p>
        for a, k in dl.items(): chi[a] = exp(2j * pi * mpf(e * (k % p)) / p)
        val *= dirichlet(s, chi)
    return re(val)
mp.dps = 20
z1 = zetaK(mpf("1.01")); z2 = zetaK(mpf("1.02"))
print("zeta_K(1.01) = %s, zeta_K(1.02) = %s" % (mp.nstr(z1, 10), mp.nstr(z2, 10)))
mp.dps = 40

# --- g at points ---
def g_at(l10y):
    Lx = N * log(pi) + 2 * l10y * log(10) - D_log             # log(pi^N x), x = y^2/D
    c0 = findroot(lambda c: N * digamma(c) - Lx, (mpf("0.001"), mpf(100)), solver="anderson")   # the saddle point on the real axis (digamma increases)
    f = lambda t: re(exp(-mpc(c0, t) * Lx + N * loggamma(mpc(c0, t))) * (4 * mpc(c0, t) - 1) * psi(2 * mpc(c0, t)))
    return quad(f, linspace(0, 8, 65)) / (mpf(2) ** N * pi)   # (1/2^N)(1/2 pi i) int = (1/(2^N pi)) Re int_0^infty

sig = mpf(101) / 200
mp.dps = 30
worst = None
print("weighted negative part max(0, -g(y^2/D)) y^(2 sigma_1), sigma_1 = 101/200, on a grid of log10 y (step 0.25) from 6 to 89.5:", flush=True)
l = mpf(6)
while l <= mpf("89.5"):
    gv = g_at(l)
    wv = max(mpf(0), -gv) * power(10, 2 * sig * l)
    if worst is None or wv > worst[0]: worst = (wv, l)
    l += mpf("0.25")
print("   largest on the grid: 10^%s at log10 y = %s      record: 10^70.446 at log10 N = 32.363" % (mp.nstr(log(worst[0], 10), 6), mp.nstr(worst[1], 5)))
gv = g_at(mpf("32.363")); wv = -gv * power(10, 2 * sig * mpf("32.363"))
print("   at log10 y = 32.363: 10^%s" % mp.nstr(log(wv, 10), 6))
neg1 = wv * z1
print("   this value times zeta_K(1.01) = %s      record: NEG (finite range) <= 1.07311e+72, target: negative terms <= 1.0733e72" % mp.nstr(neg1, 6))

NEG = mpf("1.0733e72")
hb = psi1 * hR / (4 * (G - NEG))
print("psi(1) h R / (4 (G - 1.0733e72))            = %s   (with the rounded bound of the target for the negative terms)" % mp.nstr(hb, 12))
# the record prints NEG as two balls, [1.07311e+72 +/- 2.05e+66] + [8.67534e+67 +/- 1.03e+61]; use both ends
NEGlo = mpf("1.07311e72") - mpf("2.05e66") + mpf("8.67534e67") - mpf("1.03e61")
NEGhi = mpf("1.07311e72") + mpf("2.05e66") + mpf("8.67534e67") + mpf("1.03e61")
hlo = psi1 * hR / (4 * (G - NEGlo)); hhi = psi1 * hR / (4 * (G - NEGhi))
print("psi(1) h R / (4 (G - NEG)) with NEG at the two ends of the balls of the record: from %s to %s" % (mp.nstr(hlo, 12), mp.nstr(hhi, 12)))
print("   record: h < [7.682301962e+10 +/- 2.62], target: h < 7.6823020e10")
rec = mpf("7.682301962e10")
ok = (fabs(hR / mpf("6.80156954607108e84") - 1) < mpf(10) ** -12 and fabs(G / mpf("2.32070748776e73") - 1) < mpf(10) ** -10
      and fabs(G2 / G - 1) < mpf(10) ** -10 and worst[0] * z1 < NEGhi and neg1 < NEGhi
      and hlo * (1 - mpf(10) ** -9) <= rec <= hhi * (1 + mpf(10) ** -9) and len(split) == 1317 and len(inert) == 299)
print("OK" if ok else "MISMATCH")
sys.exit(0 if ok else 1)
