import sys, time, math
sys.path.insert(0, '/home/claude/kernel2')
from field import *
from scan import *
from gpsi import *
F = FieldKp(47, read_primes('/home/claude/weber_class_number/relations/k47_1/span_primes2.txt'))
print(F.Y0)
P = P_from_psi([Fr(1)])
sc = Scanner(F, P)
for (a, b) in [(math.log10(F.Y0)-1e-7, 8), (22.5, 23.5), (40, 41), (69, 70)]:
    t = time.time()
    recs, st = sc.scan(a, b)
    print(a, b, st, f"{time.time()-t:.1f}s", len(sc.cr.cache))
    if recs:
        print('  sup sigma=0.55:', sup_weighted(recs, arb(0.55)).str(5), 'zeta', F.zetaK(arb(1.1)).str(5))
