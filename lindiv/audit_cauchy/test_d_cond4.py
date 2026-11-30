"""Search triples that satisfy conditions 1-3 but fail condition 4 (auditor's check), and feed them to cfg_check.check_cfg."""
import sys, time
sys.path.insert(0, "..")
import cfg_check
from aud_common import *
from propc import check_C, rows_by_enumeration
t0 = time.time(); found = []; nvalid = 0; ntri = 0; cge2 = 0
for p in (5, 7):
    for ell in (3, 5, 7, 11, 13, 17, 19, 23, 29, 31):
        if ell == p: continue
        s, f = params(p, ell); no = nold(p, ell, s)
        for n in range(2 * s, min(no + 1, 2 * s + 5)):
            pu = p ** (n + 1 - 2 * s)
            if pu > 20000: continue
            KD = kinds(p, ell, n, s)
            for rho0 in range(0, pu, max(1, pu // 400)):
                _, R0 = rows_by_enumeration(p, ell, n, s, [rho0], KD=KD)
                c = sum(len(dd[rho0]) for dd in R0)
                if c < 2 or 2 * c > ell: continue
                for d in range(-40, 41):
                    if d == 0 or not (0 <= rho0 + (2 * c - 1) * d < pu): continue
                    ntri += 1
                    r = check_C(p, ell, n, s, d, rho0, 2 * c)
                    if r is None: cge2 += 1
                    if r is not None and r.startswith("4"):
                        a = cfg_check.check_cfg(p, ell, n, s, d, rho0, 2 * c)
                        found.append((p, ell, n, d, rho0, 2 * c, a))
print(f"triples with c >= 2 tried {ntri}; valid {cge2}; satisfying 1-3 but failing 4: {len(found)}; cfg_check verdicts on those: {sorted(set(x[-1] for x in found))}; examples {found[:4]}; {time.time()-t0:.0f}s")
