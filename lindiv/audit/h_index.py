# Audit: numerical sanity check of fact (i) in the form  [E : <-1, conjugates of eta>] = 2^(d-1) h
# for the degree-d subfield K of Q(zeta_p), eta = prod_{h in H}(1-zeta^{g h})/(1-zeta^h)  (H = d-th powers, contains -1).
# d = 2: eta = eps^(+-2h).  (floating point; illustration only, not a proof.)
import cmath, math
def eta(p, d, g):
    H = sorted({pow(x, d, p) for x in range(1, p)})
    z = cmath.exp(2j * cmath.pi / p)
    num = den = 1
    for h in H:
        num *= 1 - z ** (g * h % p); den *= 1 - z ** h
    return num / den
for p, g, eps, h in ((5, 2, (1 + 5 ** .5) / 2, 1), (13, 2, (3 + 13 ** .5) / 2, 1), (17, 3, 4 + 17 ** .5, 1), (229, 6, (15 + 229 ** .5) / 2, 3)):
    e = eta(p, 2, g)
    print('Q(sqrt %d): |log eta| / log eps = %.9f   (expected 2h = %d)' % (p, abs(math.log(abs(e))) / math.log(eps), 2 * h))
