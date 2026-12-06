# Lemma U (n = 3, r = 3, tau = sigma) directly for the odd primes ell != 5 with f = ord_125(ell) >= 2 and ell^f < 9.5691e9.
import cypari2
pari = cypari2.Pari(); pari.allocatemem(10**9)
B = 9.5691e9; NN, MM = 125, 625
def order(l):
    x = l % 125; f = 1
    while x != 1: x = x * l % 125; f += 1
    return f
mu4 = [a for a in range(1, MM) if pow(a, 4, MM) == 1]
PHI = pari('polcyclo(125, X)')
L = [l for l in range(3, 100000) if l != 5 and pari.isprime(l) and order(l) >= 2 and l ** order(l) < B]
print('number of ell:', len(L), 'f values:', sorted({order(l) for l in L}))
bad = []
for ell in L:
    F = 2 * ell * MM; R = F + 1; ok = False; tries = 0
    while not ok and tries < 20:
        if pari.isprime(R):
            tries += 1
            x = 2
            while True:
                z = pow(x, (R - 1) // MM, R)
                if pow(z, MM // 5, R) != 1: break
                x += 1
            e = (R - 1) // ell
            y = 2
            while pow(y, e, R) == 1: y += 1
            om = pow(y, e, R)
            d = []
            for j in range(NN):
                s = pow(6, j, MM); num = den = 1
                for dl in mu4:
                    num = num * (1 - pow(z, 6 * s * dl % MM, R)) % R
                    den = den * (1 - pow(z, s * dl % MM, R)) % R
                v = pow(num * pow(den, -1, R) % R, e, R)
                d.append(int(pari.znlog(pari.Mod(v, R), pari.Mod(om, R), ell)) if v != 1 else 0)
            P = pari('Pol(%s, X)' % str(list(reversed(d)))) * pari.Mod(1, ell)
            ok = int(pari.poldegree(pari.gcd(P, PHI * pari.Mod(1, ell)))) == 0
        R += F
    if not ok: bad.append(ell)
print('failed:', bad)
