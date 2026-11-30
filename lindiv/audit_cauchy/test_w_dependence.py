"""Does the validity of a triple depend on the choice of w (element of order p-1) in E = {1, w, ..., w^(r-1)}?
README section 0 does not fix w; cfg_check.py uses the Teichmueller lift of g = 2 (p=5), 3 (p=7)."""
import sys
from aud_common import E_reps
from propc import check_C
p = int(sys.argv[1]); tot = 0; res = {}
for ln in list(open(sys.argv[2]))[:int(sys.argv[3])]:
    t = ln.split(); ell, s, f, no, nc = (int(x) for x in t[:5])
    for n, c in zip(range(nc, no), t[5:]):
        d, r, K = (int(x) for x in c.split(":")); tot += 1
        for k in range(1, p - 1):
            from math import gcd
            if gcd(k, p - 1) != 1: continue
            v = check_C(p, ell, n, s, d, r, K, E=E_reps(p, n, k))
            res.setdefault(k, [0, 0])[0 if v is None else 1] += 1
print(f"p={p}: {tot} triples of the file; (valid, invalid) with w = w0^k:", {k: tuple(v) for k, v in res.items()})
