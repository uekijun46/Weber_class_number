"""Like test_c3_rows.py (i),(ii) but for configurations taken from cfg lines with K >= Kmin (many columns),
Q computed in full from the definition with numpy.   usage: test_c3b_filecfg.py p Kmin maxPN maxcfg file"""
import sys, time
import numpy as np
from flint import nmod_poly
from aud_common import *
from propc import check_C
p, Kmin, maxPN, maxcfg = (int(x) for x in sys.argv[1:5])
t0 = time.time(); done = 0; bad_i = []; bad_ii = []; rows = 0; van = 0; Ks = []; ells = []; allvan = 0
for ln in open(sys.argv[5]):
    t = ln.split(); ell, s, f, no, nc = (int(x) for x in t[:5])
    for n, cfg in zip(range(nc, no), t[5:]):
        d, rho0, K = (int(x) for x in cfg.split(":"))
        N = n + 1 - s; u = N - s; pN = p ** N; pu = p ** u; ps = p ** s
        if K < Kmin or pN > maxPN or pN * ell > 2 ** 62: continue
        cols = check_C(p, ell, n, s, d, rho0, K, want_detail=True)
        assert not isinstance(cols, str), (ell, n, cols)
        inv = inv_table(ell); ii = np.arange(ell, dtype=np.int64)
        q = np.zeros(pN, dtype=np.int64)
        for eta, A, sg, b0, o in kinds(p, ell, n, s):
            b = b0 + ps * ii; m = b % ell != 0
            np.add.at(q, ((o + (eta % pN) * ii) % pN)[m], (sg * inv[b[m] % ell]) % ell)
        q %= ell
        zero = nmod_poly([0], ell)
        hs = [h for h, _ in cyclo_pk(p, s, ell).factor()[1]]
        ys = {x[-1] for x in cols}
        rp = []
        for tt in range(K):
            pred = [0] * ps
            for (eta, A, sg, b0, i, m, d_eta, y) in cols:
                den = b0 + ps * (i + tt * d_eta)
                if den % ell:
                    pred[m] = (pred[m] + sg * pow(den, -1, ell)) % ell
            act = [int(q[rho0 + tt * d + pu * m]) for m in range(ps)]
            rows += 1
            if pred != act: bad_i.append((ell, n, tt))
            rp.append(nmod_poly(act, ell))
        for h in hs:
            res = {}
            for (eta, A, sg, b0, i, m, d_eta, y) in cols:
                res[y] = (res.get(y, zero) + nmod_poly([0] * m + [sg * pow(ps * d_eta, -1, ell)], ell)) % h
            cp = sum(1 for y in res if res[y] != zero)
            nz = sum(1 for tt in range(K) if tt % ell not in ys and rp[tt] % h == zero)
            van += nz
            if nz > cp - 1: bad_ii.append((ell, n, nz, cp))
            if all(x % h == zero for x in rp): allvan += 1
        done += 1; Ks.append(K); ells.append(ell)
        if done >= maxcfg: break
    if done >= maxcfg: break
print(f"p={p}: configurations {done} (K from {min(Ks)} to {max(Ks)}, ell from {min(ells)} to {max(ells)}); rows compared (i) {rows}, failures {len(bad_i)} {bad_i[:3]}; vanishing non-pole rows {van}; failures (ii) {len(bad_ii)} {bad_ii[:3]}; all K rows vanish mod some h: {allvan}; {time.time()-t0:.0f}s")
