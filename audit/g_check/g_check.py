#!/usr/bin/env python3
"""A separately written rigorous computation of G_M^psi (the equation with label eq:mellin of paper/class_number_one.tex).

  python3 g_check.py M        with M one of 31 37 41 43 47 53 59 125      (run from the repository root)

Differences from kernel2/ (the program of the note): the line of integration is Re z = 1/2, where
|Gamma(1/2 + it)|^2 = pi / cosh(pi t) exactly, so that the tail of the integral is bounded by an elementary inequality
(see tail_bound); the set of prime ideals is built here from the lists of settled primes and from the definitions in the
proof of the proposition with label prop:boundfriedman.  The integral over [0, T] is enclosed by Arb (acb.integral).
No floating point number enters the result.  No assert is used."""
import sys, time
from fractions import Fraction
from flint import acb, arb, ctx, fmpz, fmpq

m = int(sys.argv[1])
p, n = {31: (31, 1), 37: (37, 1), 41: (41, 1), 43: (43, 1), 47: (47, 1), 53: (53, 1), 59: (59, 1), 125: (5, 3)}[m]
N, M = p ** n, p ** (n + 1)
eD = sum((j + 1) * (p - 1) * p ** (j - 1) for j in range(1, n + 1))          # D = p^eD
PSI = {1: [Fraction(1)],
       4: [Fraction(156567, 2500000), Fraction(398679, 100000), Fraction(-2373, 2500)],
       12: [Fraction(183881567, 1250000), Fraction(-1195938079, 500000), Fraction(853604753, 50000), Fraction(-6857090559, 100000),
            Fraction(102518291, 625), Fraction(-1113212989, 5000), Fraction(1350178311, 10000)]}
psi = PSI[1 if m <= 47 else (4 if m in (53, 59) else 12)]                      # psi = sum_k psi[k] u^(2k), u = s - 1/2
TABLE = {31: "3.4715515e31", 37: "9.8147454e39", 41: "1.4432763e46", 43: "3.3498195e50", 47: "1.6690547e57",
         53: "3.1551672e62", 59: "2.3207074e73", 125: "6.1938047e114"}       # the column "G >=" of the note

def is_prime(q): return bool(fmpz(q).is_prime())
def degree(q):                                                                # residue degree of q != p in K
    x = pow(q, p - 1, M); f = 1; y = x
    while y != 1: y = y * x % M; f += 1
    return f
def read_primes(fn): return [int(w) for line in open(fn) if not line.startswith("#") for w in line.split()]

# the set P of principal prime ideals: pairs (norm, number of prime ideals with this norm)
ideals = [(p, 1)]
if m <= 47:
    fn = {31: "first_layers/k31_1/span_primes.txt", 37: "relations/k37_1/span_primes.txt", 41: "relations/k41_1/span_primes.txt",
          43: "relations/k43_1/span_primes.txt", 47: "relations/k47_1/span_primes2.txt"}[m]
    Tp = read_primes(fn)
elif m in (53, 59): Tp = [q for q in range(2, 10 ** 6) if is_prime(q) and q != p and degree(q) == 1]
else: Tp = [q for q in range(2, 10 ** 7) if is_prime(q) and q != p and degree(q) == 1]
bad = [q for q in Tp if not is_prime(q) or q == p or degree(q) != 1]
print(f"k_{m}: N = {N}, D = {p}^{eD}; settled split primes used: {len(Tp)} (not split or not prime: {len(bad)})")
if bad or len(set(Tp)) != len(Tp): raise SystemExit("FAIL: the list of split primes is not as expected")
ideals += [(q, N) for q in Tp]
if m != 125:
    inert = [q for q in range(2, 2000) if is_prime(q) and q != p and degree(q) != 1]
    ideals += [(q ** N, 1) for q in inert]; print("prime numbers below 2000 that are not split:", len(inert))
else:
    cnt = {5: 0, 25: 0, 125: 0}
    for f, lim in ((5, 10 ** 5), (25, 10 ** 4), (125, 2000)):
        for q in range(2, lim):
            if is_prime(q) and q != p and degree(q) == f: ideals.append((q ** f, N // f)); cnt[f] += 1
    print("prime numbers of residue degree 5 below 10^5, 25 below 10^4, 125 below 2000:", cnt)

ctx.prec = 320
half = arb(1) / 2; pi = arb.pi()
logs = [(arb(nm).log(), e) for nm, e in ideals]
logA = N * pi.log() - eD * arb(p).log()                                        # log(pi^N / D)
def F(t, analytic=False):
    z = acb(half, 0) + acb(0, 1) * t
    s = -logA * z + N * z.lgamma()
    for lg, e in logs: s -= e * (1 - (-2 * z * lg).exp()).log()
    u = 2 * z - half; u2 = u * u; ps = acb(0); pw = acb(1)
    for c in psi: ps += acb(fmpq(c.numerator, c.denominator)) * pw; pw *= u2
    return (4 * z - 1) * ps * s.exp()

def tail_bound(T):
    """An upper bound for the integral of |F(t)| over t >= T (t real):
    |(pi^N/D)^(-z)| = (D/pi^N)^(1/2); |Gamma(1/2+it)|^N = (pi/cosh(pi t))^(N/2) <= (2 pi)^(N/2) exp(-N pi t/2);
    |1 - nm^(-2z)|^(-1) <= (1 - 1/nm)^(-1); |4z-1| |psi(2z)| <= P(t) = (1+4t) sum |psi_k| (1/2+2t)^(2k) <= P(T) (t/T)^d
    with d = 2 deg + 1, and (t/T)^d <= exp(d (t-T)/T), so that the integral is at most B0 P(T) exp(-aT)/(a - d/T), a = N pi/2."""
    T = arb(T); a = N * pi / 2; d = 2 * (len(psi) - 1) + 1
    K = arb(0)
    for nm, e in ideals: K -= e * (1 - 1 / arb(nm)).log()
    B0 = ((-logA) / 2 + arb(N) / 2 * (2 * pi).log() + K).exp()
    P = (1 + 4 * T) * sum(abs(arb(fmpq(c.numerator, c.denominator))) * (half + 2 * T) ** (2 * k) for k, c in enumerate(psi))
    if not (a - d / T > 0): raise SystemExit("FAIL: T is too small for the tail bound")
    return B0 * P * (-a * T).exp() / (a - d / T)

T = arb(40000 * 100 // (314 * N) + 2) / 100      # a rational number slightly above 400/(N pi); any T > 0 is allowed
t0 = time.time()
I = acb.integral(F, acb(0), acb(T), rel_tol=arb(2) ** (-110), eval_limit=10 ** 7, depth_limit=10 ** 5)
tail = tail_bound(T)
G = (I.real + arb(0, tail.upper())) / (arb(2) ** N * pi)
print(f"T = {T.str(8)}; integral over [0, T]: real part {I.real.str(30)}; tail <= {tail.str(6)}")
print(f"G = {G.str(25)}   ({time.time() - t0:.0f} s, line Re z = 1/2, {len(ideals)} different norms)")
low = arb(TABLE[m]); ok = bool(G > low)
print(f"the note states G >= {TABLE[m]}: the enclosure lies above this number: {ok}")
print("PASS" if ok and G.rad() < G.mid().abs_lower() * arb("1e-12") else "FAIL or enclosure too wide")
