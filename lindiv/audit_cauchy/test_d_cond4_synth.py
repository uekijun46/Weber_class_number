"""Synthetic test of the 'no simple pole' branch of cfg_check.check_cfg: duplicate every family (kind), so that
every pole has even multiplicity; a triple with c = 1 column valid for K = 4 must then be rejected with 'no simple pole'."""
import sys
sys.path.insert(0, "..")
import cfg_check
from propc import check_C
orig = cfg_check.families
def doubled(p, ell, n, s):
    fams, pN, ps = orig(p, ell, n, s)
    return fams + fams, pN, ps
res = []
for (p, ell, n, s) in [(5, 11, 5, 1), (5, 31, 6, 1), (5, 101, 7, 2), (7, 29, 5, 1), (7, 43, 5, 1), (7, 13, 5, 1)]:
    pu = p ** (n + 1 - 2 * s); got = 0
    for rho0 in range(pu):
        for d in (1, 2, -1, 3):
            if not (0 <= rho0 + 3 * d < pu): continue
            cols = check_C(p, ell, n, s, d, rho0, 4, want_detail=True)
            if isinstance(cols, str) or len(cols) != 1: continue
            a0 = cfg_check.check_cfg(p, ell, n, s, d, rho0, 4)
            cfg_check.families = doubled
            a1 = cfg_check.check_cfg(p, ell, n, s, d, rho0, 4)
            cfg_check.families = orig
            res.append((a0, a1)); got += 1
            if got >= 20: break
        if got >= 20: break
print("synthetic doubled-family test:", len(res), "triples; verdicts (original, doubled):", sorted(set(res), key=str))
