#!/usr/bin/env python3
"""negative control for a3_nc.py: perturbed configurations must be rejected by cfg_check.check_cfg"""
import sys
sys.path.insert(0, "/home/claude/Weber_class_number/lindiv")
import cfg_find, cfg_check
for p, ell in ((5, 853235443), (7, 135967277), (5, 202513391693)):
    s, f, nold, nc, cfgs = cfg_find.configurations(p, ell)
    rej = tot = 0
    for n, (d, rho0, K) in zip(range(nc, nold), cfgs):
        for d2, r2, K2 in ((d + 1, rho0, K), (d, rho0 + 1, K), (d, rho0, K + 1), (d, rho0, 1)):
            tot += 1
            rej += bool(cfg_check.check_cfg(p, ell, n, s, d2, r2, K2))
    print(p, ell, "perturbed:", tot, "rejected:", rej, "| sample cfgs:", cfgs[:2])
