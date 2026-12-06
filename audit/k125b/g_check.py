import sys, re
sys.path.insert(0, '/home/claude/weber_class_number/k125/kernel2')
import mpmath as mp
from fractions import Fraction as Fr
from flint import arb, ctx
from gpsi import Kernel, P_from_psi
mp.mp.dps = 40
txt = open('/home/claude/weber_class_number/k125/kernel2/out/R_k125_1e7_deg12.txt').read()
ps = re.findall(r"\((-?\d+/\d+)\)u\^(\d+)", txt)
a = {int(e)//2: Fr(c) for c, e in ps}
acoef = [a[k] for k in range(len(a))]
P = P_from_psi(acoef)
def Pz(z):
    u = 2*z - mp.mpf(1)/2
    return 2*u*sum(mp.mpf(a[k].numerator)/a[k].denominator * u**(2*k) for k in a)
n = 125; D = 5**468; logD = 468*mp.log(5)
K = Kernel(n, D, P, prec=640, Kmax=80)
for l10 in (7.0, 10.0, 15.0, 17.796, 18.5, 18.7, 25.0, 60.0, 130.0):
    ell = mp.mpf(l10)*mp.log(10)
    lam = n*mp.log(mp.pi) + 2*ell - logD
    f = lambda x: n*mp.digamma(x) - lam
    cc = mp.findroot(f, (mp.mpf('0.001'), mp.mpf(100)), solver='bisect') if f(mp.mpf('0.02')) < 0 else mp.mpf('0.02')
    I = mp.quad(lambda t: (mp.exp(-mp.mpc(cc, t)*lam + n*mp.loggamma(mp.mpc(cc, t)))*Pz(mp.mpc(cc, t))).real,
                [mp.mpf(i)/(40) for i in range(0, 241)])
    gm = I/(mp.mpf(2)**n*mp.pi)
    ctx.prec = 640
    v, KK = K.value(arb(str(mp.nstr(ell, 35))))
    print(l10, 'c=%s' % mp.nstr(cc, 5), 'mpmath', mp.nstr(gm, 12), ' arb', v.str(12), 'K', KK)
