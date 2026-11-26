# Audit: Corollary B - the residue classes, the density, and the constants G(5,s,f) (formula as quoted in the task/README).
from mpmath import mp, mpf, sqrt, pi, log, factorial, iv
mp.dps = 30
def G(s, f):
    c = 4 * 5 ** (s - 1)
    x = mpf(5) ** (mpf(31) / 125)
    base = 2 * sqrt(pi) / (mpf(5) ** (mpf(3) / 8) * log((x + sqrt(x * x + 4)) / 2))
    return (base ** c * factorial((c + 2) // 2)) ** (mpf(1) / f)
for s, f in ((1, 1), (1, 2), (1, 4), (2, 1), (2, 2), (2, 4), (3, 4), (3, 1)):
    print('G(5,%d,%d) = %s' % (s, f, mp.nstr(G(s, f), 12)))
# interval version for the four used values
iv.dps = 30
def Giv(s, f):
    c = 4 * 5 ** (s - 1)
    x = iv.mpf(5) ** (iv.mpf(31) / 125)
    base = 2 * iv.sqrt(iv.pi) / (iv.mpf(5) ** (iv.mpf(3) / 8) * iv.log((x + iv.sqrt(x * x + 4)) / 2))
    return (base ** c * iv.mpf(int(factorial((c + 2) // 2)))) ** (iv.mpf(1) / f)
for s, f in ((1, 1), (1, 2), (1, 4), (2, 4)):
    g = Giv(s, f); print('interval G(5,%d,%d) in [%s, %s]  < 10^6: %s' % (s, f, g.a, g.b, g.b < 10 ** 6))
# residue classes: the condition depends only on ell mod 125; (s,f) is computed for many actual primes
from aud_common import sieve, sf
cls = [a for a in range(125) if a % 5]
good = [a for a in cls if (a % 25 not in (1, 24)) and pow(a, 4, 125) != 1]
print('classes mod 125 coprime to 5:', len(cls), 'satisfying the condition:', len(good), 'density', len(good) / len(cls))
mism = 0; cnt = 0; tot = 0
for l in sieve(10 ** 6):
    if l == 5: continue
    tot += 1
    cond = (l % 25 not in (1, 24)) and pow(l, 4, 125) != 1
    s, f = sf(l)
    st = (s == 1) or (s == 2 and f == 4)
    if cond != st: mism += 1
    cnt += cond
print('primes != 5 below 10^6:', tot, 'satisfying the condition:', cnt, '(%.4f)' % (cnt / tot), 'disagreements with [s=1 or (s,f)=(2,4)]:', mism)
