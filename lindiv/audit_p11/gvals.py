"""Audit (p = 11): values of G(p,s,f) of Morisawa-Okazaki's Theorem A as transcribed in README_p7.md (corollary B7)."""
import mpmath as mp
mp.mp.dps = 40
def K(p):
    p = mp.mpf(p)
    a = p ** ((p + 1) / p ** 2)
    return mp.sqrt(mp.pi) * (p - 1) * mp.sqrt(p + 1) / (2 * mp.sqrt(6) * p ** ((p - 2) / (2 * (p - 1))) * mp.log((a + mp.sqrt(a * a + 4)) / 2))
def G(p, s, f):
    c = (p - 1) * p ** (s - 1)
    return (K(p) ** c * mp.factorial((c + 2) // 2)) ** (mp.mpf(1) / f)
print("K7", K(7), "K11", K(11))
print("G(7,1,1)", G(7,1,1), "G(7,2,6)", G(7,2,6))
for s, f in [(1,1),(1,2),(1,5),(1,10),(2,10),(2,5),(2,2),(2,1)]:
    print("G(11,%d,%d) = %s" % (s, f, mp.nstr(G(11,s,f), 10)))
# density of {s=1, f in {2,5,10}} among residues mod 121
cnt = sum(1 for a in range(1,121) if a % 11 and a % 11 != 1 and pow(a,10,121) != 1)
print("density", cnt, "/110 =", cnt/110)
