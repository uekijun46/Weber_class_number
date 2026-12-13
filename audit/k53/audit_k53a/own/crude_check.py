import sys, math
sys.path.insert(0, '/home/claude/audit_k53a/kernel2_copy'); sys.path.insert(0, '/home/claude/audit_k53a/own')
from fractions import Fraction as Fr
import mpmath as mp
from flint import arb
from gpsi import P_from_psi, zmul
from field import FieldKp
from scan import Scanner
import gker
p = 53; acoef = [Fr(5819, 100000), Fr(376724, 100000)]
P = P_from_psi(acoef)
class Fk:  # minimal stand-in for FieldKp (only n, D used by Scanner)
    n = p; D = p**(2*(p-1))
sc = Scanner(Fk, P)
def g2(ell):  # my g'' by quadrature: P -> 4 z^2 P
    mp.mp.dps = 40
    n = p; logD = 2*(p-1)*mp.log(p); Lam = n*mp.log(mp.pi) + 2*ell - logD
    _, c = gker.g(p, acoef, ell, dps=40)
    f = lambda t: mp.re(mp.exp(-(c+1j*t)*Lam + n*mp.loggamma(c+1j*t)) * 4*(c+1j*t)**2 * gker.Pz(acoef, c+1j*t))
    return mp.quad(f, [0] + [mp.mpf(k)/8 for k in range(1, 81)])/(mp.pi*2**n)
for l10 in (6, 15, 26, 40, 60, 78):
    ell = l10*math.log(10)
    b0 = sc.crude(P, ell); b2 = sc.crude(sc.Q2, ell)
    v0, _ = gker.g(p, acoef, mp.mpf(l10)*mp.log(10), dps=40); v2 = g2(mp.mpf(l10)*mp.log(10))
    print(l10, 'crude|g| =', arb(b0).str(4), ' |g| =', mp.nstr(abs(v0), 4), '| crude|g2| =', arb(b2).str(4), ' |g2| =', mp.nstr(abs(v2), 4))
