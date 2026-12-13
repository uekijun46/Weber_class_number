import mpmath as mp, sys
sys.path.insert(0, '/home/claude/weber_class_number/k125/kernel2')
mp.mp.dps = 30
M = 625
logs = {}; x = 1
for k in range(500): logs[x] = k; x = x*2 % M
s = mp.mpf('1.02')
H = {a: mp.zeta(s, mp.mpf(a)/M) for a in logs}
v = mp.zeta(s)
for j in range(1, 125):
    L = sum(mp.expjpi(mp.mpf(2*j*k)/125)*H[a] for a, k in logs.items())*mp.mpf(M)**(-s)
    v *= L
print('zeta_K(1.02) mpmath =', mp.nstr(v.real, 15), ' imag', mp.nstr(v.imag, 3))
from field125 import FieldK125
from flint import arb
F = FieldK125(10**5)
print('zeta_K(1.02) field125 =', F.zetaK(arb(102)/100).str(15), ' hR =', F.hR.str(15), 'Y0(Y=1e5) =', F.Y0)
