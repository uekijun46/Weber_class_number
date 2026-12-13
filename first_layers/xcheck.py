import numpy as np, math
from scipy.special import loggamma, gammaln
from scipy.integrate import quad
for p, fn in [(31, 'k31_1/span_primes.txt'), (37, '../relations/k37_1/span_primes.txt'),
              (41, '../relations/k41_1/span_primes.txt'), (43, '../relations/k43_1/span_primes.txt'),
              (47, '../relations/k47_1/span_primes2.txt')]:
    S = np.array([int(l) for l in open(fn) if l.strip() and not l.startswith('#')], dtype=float)
    inert = [q for q in range(2, 2000) if all(q % d for d in range(2, int(q**.5)+1)) and q != p and pow(q, p-1, p*p) != 1]
    lq, li = np.log(S), np.log(np.array(inert, float)); n = p
    lpd = n*math.log(math.pi) - 2*(p-1)*math.log(p)
    lE = lambda z: -n*np.sum(np.log1p(-np.exp(-2*z*lq))) - np.sum(np.log1p(-np.exp(-2*n*z*li))) - np.log1p(-np.exp(-2*z*math.log(p)))
    c = 0.42; SH = (-c*lpd + n*gammaln(c) + math.log(4*c-1) + lE(c)).real
    f = lambda t: np.exp(-(c+1j*t)*lpd + n*loggamma(c+1j*t) + np.log(4*(c+1j*t)-1) + lE(c+1j*t) - SH).real
    I = quad(f, 0, 40, limit=2000, epsabs=0, epsrel=1e-10)[0]
    print(p, "G_M (float, independent code) =", f"{I*math.exp(SH - n*math.log(2) - math.log(math.pi)):.10e}")
