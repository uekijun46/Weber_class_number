import sys, math
sys.path.insert(0, '/home/claude/audit_k53a/kernel2_copy')
from fractions import Fraction as Fr
from flint import arb
from gpsi import Kernel, P_from_psi
p = int(sys.argv[1]); acoef = [Fr(x) for x in sys.argv[2].split(',')]
P = P_from_psi(acoef)
for prec in (320, 1280, 2560):
  K = Kernel(p, p**(2*(p-1)), P, prec=prec, Kmax=80)
  for l10 in sys.argv[3:]:
    ell = float(l10)*math.log(10)
    v, k = K.value(arb(ell))
    print(prec, l10, v.str(15), k)
