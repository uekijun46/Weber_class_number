"""Task 2c (conclusion): for lines of a cfg file with lmin <= ell < lmax, and every n in [2s, nold) with p^(n+1) <= Mmax,
compute deg gcd(Psi, Phi_M) over F_ell (Psi from the definition).  Claimed layers (n >= nc) must give 0.
usage: test_c2_gcd.py p lmin lmax Mmax file [step]"""
import sys, time
from aud_common import *
p, lmin, lmax, Mmax = (int(x) for x in sys.argv[1:5]); step = int(sys.argv[6]) if len(sys.argv) > 6 else 1
t0 = time.time(); claimed = unclaimed = 0; viol = []; zeros = []; nl = 0; maxM = 0
for k, ln in enumerate(open(sys.argv[5])):
    t = ln.split()
    ell, s, f, no, nc = (int(x) for x in t[:5])
    if not (lmin <= ell < lmax) or k % step: continue
    assert (s, f) == params(p, ell) and no == nold(p, ell, s)
    nl += 1
    for n in range(2 * s, no):
        M = p ** (n + 1)
        if M > Mmax: break
        z = count_Psi_zeros(p, ell, n, s)
        maxM = max(maxM, M)
        if n >= nc:
            claimed += 1
            if z: viol.append((ell, n, z))
        else:
            unclaimed += 1
        if z: zeros.append((ell, s, n, z, n >= nc))
print(f"p={p} ell in [{lmin},{lmax}) step {step}, M <= {Mmax}: lines {nl}; claimed layers with gcd computed {claimed}, violations {viol}; unclaimed layers (2s<=n<nc) computed {unclaimed}; layers where Psi has a zero: {zeros}; max M {maxM}; {time.time()-t0:.0f}s", flush=True)
