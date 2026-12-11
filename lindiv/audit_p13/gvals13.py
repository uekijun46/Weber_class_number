"""Audit (p = 13): G(p,s,f) of Morisawa-Okazaki's Theorem A as transcribed in README_p7.md (same formula as
lindiv/audit_p11/gvals.py, re-typed here)."""
import mpmath as mp
mp.mp.dps = 40
def K(p):
    p = mp.mpf(p)
    a = p ** ((p + 1) / p ** 2)
    return mp.sqrt(mp.pi) * (p - 1) * mp.sqrt(p + 1) / (2 * mp.sqrt(6) * p ** ((p - 2) / (2 * (p - 1))) * mp.log((a + mp.sqrt(a * a + 4)) / 2))
def G(p, s, f):
    c = (p - 1) * p ** (s - 1)
    return (K(p) ** c * mp.factorial((c + 2) // 2)) ** (mp.mpf(1) / f)
print("K13", K(13), " check K11", K(11), "G(11,1,2)", G(11, 1, 2))
for s, f in [(1,1),(1,2),(1,3),(1,4),(1,6),(1,12),(2,12)]:
    print("G(13,%d,%d) = %s" % (s, f, mp.nstr(G(13,s,f), 10)))
