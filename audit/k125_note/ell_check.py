#!/usr/bin/env python3
"""Audit of paper/k125.tex (task B): Lemma 5.1 (= [lindiv, Lemma 2.2] with p = 5, n = 3, r = 3) applied directly, with code
independent of luf3.c and of audit/k125b/fge2_check.py, and with a different prime ideal r:
  R = the least prime = 1 mod 2 ell 625 (PARI isprime, a proof), z = g^((R-1)/625) with g = znprimroot(R) (luf3.c and
  fge2_check.py take the first x = 2, 3, ... instead), beta = g^((R-1)/ell), d_j by znlog, and the gcd with Phi_125 in F_ell[X].
  If the gcd is not 1 for this R, the next prime R is tried (the lemma holds for every R and every r).
Primes ell: (a) all primes ell != 5 with f = ord_125(ell) >= 2 and ell^f < 9.5691e9 (Proposition 5.3(2));
            (b) a random sample of primes ell = 1 mod 125 below 1e10, together with the least and the largest ones.
Run: python3 ell_check.py [SAMPLE]
"""
import sys, random
import cypari2
pari = cypari2.Pari(); pari.allocatemem(10 ** 9)
NG = 0
def check(cond, msg):
    global NG
    print(("OK  " if cond else "NG  ") + msg, flush=True)
    if not cond: NG += 1
M, N = 625, 125
H = [h for h in range(1, M) if pow(h, 4, M) == 1]
PHI = pari("polcyclo(125, X)")
def order(l, m):
    x, k = l % m, 1
    while x != 1: x = x * l % m; k += 1
    return k

def lemma_U(ell, maxR=5):
    F = 2 * ell * M; R = F + 1; used = 0
    while used < maxR:
        if pari.isprime(R):
            used += 1
            g = int(pari.znprimroot(R))
            z = pow(g, (R - 1) // M, R)
            beta = pow(g, (R - 1) // ell, R)
            e = (R - 1) // ell
            d = []
            for j in range(N):
                s = pow(6, j, M); num = den = 1
                for h in H:
                    num = num * (1 - pow(z, 6 * s * h % M, R)) % R
                    den = den * (1 - pow(z, s * h % M, R)) % R
                v = pow(num * pow(den, -1, R) % R, e, R)
                d.append(0 if v == 1 else int(pari.znlog(pari.Mod(v, R), pari.Mod(beta, R), ell)))
            P = pari("Pol(%s, X)" % str(list(reversed(d)))) * pari.Mod(1, ell)
            if int(pari.poldegree(pari.gcd(P, PHI * pari.Mod(1, ell)))) == 0:
                return used, R
        R += F
    return None, None

B = 9569100000
L2 = [l for l in range(3, 100000) if l != 5 and pari.isprime(l) and order(l, 125) >= 2 and l ** order(l, 125) < B]
check(len(L2) == 89, "Proposition 5.3(2): %d primes" % len(L2))
res = [lemma_U(l) for l in L2]
fails = [l for l, (u, R) in zip(L2, res) if u is None]
check(not fails, "Lemma U holds for all of them with an own choice of R and r (failures: %s; R used other than the first: %d)" % (fails, sum(1 for u, _ in res if u and u > 1)))

nsample = int(sys.argv[1]) if len(sys.argv) > 1 else 150
random.seed(125)
lst = []
l = 1 + 250
while len(lst) < 5:
    if pari.isprime(l): lst.append(l)
    l += 250
l = 10 ** 10 - 249                                # 1e10 - 249 = 1 mod 250
top = []
while len(top) < 5:
    if l % 250 == 1 and pari.isprime(l): top.append(l)
    l -= 250
mid = []
while len(mid) < nsample:
    k = random.randrange(1, (10 ** 10) // 250)
    l = 1 + 250 * k
    if pari.isprime(l): mid.append(l)
L1 = lst + top + mid
res = [lemma_U(l) for l in L1]
fails = [l for l, (u, R) in zip(L1, res) if u is None]
check(not fails, "Proposition 5.3(1), sample of %d primes l = 1 mod 125 (least 5, largest 5 below 1e10, %d random): Lemma U holds (failures: %s; R other than the first: %d)"
      % (len(L1), nsample, fails, sum(1 for u, _ in res if u and u > 1)))
print("    least: %s, largest: %s" % (lst, top))
print("\nNG count:", NG); sys.exit(1 if NG else 0)
