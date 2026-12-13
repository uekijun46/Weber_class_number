"""Audit of lindiv note v4 (after 27250c5, 1640048, f995cca): bounds from Horie (2007) and Horie (2005, Tohoku).

Floating-point computation (mpmath, 50 digits) of
  * [Ho07, p. 274, Proposition 1]: n0 and the bound for l,
  * [Ho07, p. 262, Theorem 1]: the bound for l,
  * [Ho07, p. 267, Lemma 6]: right-hand side for (p,n)=(5,14),(7,13) (cross-check with HH09 pp. 565, 568),
  * [Ho05b, p. 375, Theorem 1] with nu=1 (q=p, f=phi(p)=p-1): the bound M^f,
and an enumeration check that "l = q^2 mod p^2 with q a primitive root mod p^2"
is the same as the invariants (s,f)=(1,(p-1)/2).
The formulas are typed in as read from the text extracted from the PDFs.
These are floating-point values, not proved bounds.  No assert is used.
"""
from mpmath import mp, mpf, sqrt, log, pi, floor
from sympy import totient, primitive_root, n_order
mp.dps = 50

def Delta(p):
    return (sqrt(p)+1)**4/2 if p % 4 == 1 else mpf(p+1)**2/sqrt(3)

def lemma6_rhs(p, n):
    return Delta(p)/sqrt(p)*((p-1)*((n+1)*log(p)-log(pi)+pi**2/(2*mpf(p)**4))/(4*log(2)))**2

def prop1(p):
    ph = int(totient(p-1))
    good = [n for n in range(1, 400)
            if 4*(mpf(p)**(mpf(n)/ph)+1)/((p-1)*(p+3)) < lemma6_rhs(p, n)]
    n0 = max(good)
    interval = good == list(range(1, n0+1))
    return n0, interval, lemma6_rhs(p, n0)

def thm1(p, reading=2):
    # The extracted text of p. 262 is ambiguous about the fraction bar in Lambda.
    # reading 1: Lambda = (log(A) + log(p/pi) + pi^2/(2p^4)) / (2 phi(p-1))
    # reading 2: Lambda = log(A) + (log(p/pi) + pi^2/(2p^4)) / (2 phi(p-1))
    ph = int(totient(p-1))
    A = sqrt(Delta(p))*(p+3)*mpf(p-1)**1.5*ph/((4*log(2))*mpf(p)**0.25)
    if reading == 1:
        Lam = (log(A) + log(p/pi) + pi**2/(2*mpf(p)**4))/(2*ph)
    else:
        Lam = log(A) + (log(p/pi) + pi**2/(2*mpf(p)**4))/(2*ph)
    return Lam, Delta(p)*((p-1)*ph*Lam)**2/(4*log(2)**2*sqrt(p))*(1+log(Lam)/(Lam-1))**2

def ho05b_thm1(p, nu=1):
    q = p
    f = (p-1)*p**(nu-1)
    M = ((mpf(p)**(nu-1)*log(mpf(p)/2) + (6*nu+4)*log(p))*int(totient((p-1)*q))*mpf(f)**3*mpf(f-1)**(mpf(f-1)/2)
         / ((2*log(2))*mpf(p)**((nu-mpf(1)/(p-1))*(f-1)/2)))
    return M, M**f

failures = 0
print("Ho07 Proposition 1 (p. 274) and Theorem 1 (p. 262)")
for p in (5, 7, 11, 13):
    n0, interval, b = prop1(p)
    L1, t1 = thm1(p, 1)
    L2, t2 = thm1(p, 2)
    print(f"p={p}: n0={n0} (set of n is 1..n0: {interval}), Prop1 bound={mp.nstr(b,8)}; "
          f"Thm1 bound: reading1 Lambda={mp.nstr(L1,6)} -> {mp.nstr(t1,6)}, reading2 Lambda={mp.nstr(L2,6)} -> {mp.nstr(t2,6)}"
          f"; Prop1 <= Thm1(reading2): {b <= t2}")
    if not interval:
        failures += 1
print("Lemma 6 (p. 267) cross-check with HH09: p=5,n=14:", mp.nstr(lemma6_rhs(5, 14), 10),
      " p=7,n=13:", mp.nstr(lemma6_rhs(7, 13), 10))
print("Ho05b Theorem 1, nu=1 (f=p-1): M and M^f")
for p in (5, 7, 11, 13):
    M, Mf = ho05b_thm1(p)
    print(f"p={p}: M={mp.nstr(M,8)}, M^f={mp.nstr(Mf,6)} (log10 {mp.nstr(log(Mf,10),6)})")
print("Ho05b Theorem 1, nu=2: log10 M^f")
for p in (5, 7):
    M, Mf = ho05b_thm1(p, 2)
    print(f"p={p}: log10 M^f = {mp.nstr(log(Mf,10),6)}")

# l = q^2 mod p^2 (q primitive root mod p^2)  <=>  invariants (1,(p-1)/2)
for p in (5, 7, 11, 13):
    m = p*p
    g = primitive_root(m)
    from math import gcd
    sq = {pow(g, 2*j, m) for j in range(1, p*(p-1)) if gcd(j, p*(p-1)) == 1}
    inv = set()
    for a in range(1, m):
        if a % p == 0:
            continue
        f = n_order(a, p)
        s1 = pow(a, f, m) != 1
        if s1 and f == (p-1)//2:
            inv.add(a)
    ok = (sq == inv)
    print(f"p={p}: residues q^2 mod p^2 = residues with (s,f)=(1,(p-1)/2): {ok} ({len(sq)} classes)")
    if not ok:
        failures += 1
print("FAILURES", failures)
