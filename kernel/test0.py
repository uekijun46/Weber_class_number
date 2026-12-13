import sys, math, time, numpy as np
sys.path.insert(0, '/home/claude/kernel'); sys.path.insert(0, '/home/claude/wcn-fl/first_layers')
from kern import *
from gfun import g_residue
from flint import arb
for p, fn, hR in [(31, '/home/claude/wcn-fl/first_layers/k31_1/span_primes.txt', 6.17365682741e34),
                  (47, '/home/claude/wcn-fl/relations/k47_1/span_primes2.txt', 9.66585379953e62)]:
    t0 = time.time()
    F = field_kp_file(p, fn, hR=hR)
    print(F.name, 'Y0', F.Y0, 'logD/ln10', F.logD / math.log(10), 'nchars', len(F.chars), 'hR(flint)', F.hR(), time.time()-t0)
    one = lambda u: np.ones_like(u)
    V, S, c = GM_vals(F, [one])
    print(' G_M', V[0] * math.exp(S), 'c', c, time.time()-t0)
    for l10 in [3, 6, 10, 15, 20, 23, 30, 40]:
        v, s = kernel_vals(F, [l10 * math.log(10)], [one])
        ref = g_residue(p, arb(2 * l10 * math.log(10) - F.logD)) if l10 < 30 else None
        print('  N=1e%d g=%.6e ref=%s' % (l10, v[0, 0] * math.exp(s[0]), ref.str(6) if ref is not None else '-'))
