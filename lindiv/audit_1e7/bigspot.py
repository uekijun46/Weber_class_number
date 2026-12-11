#!/usr/bin/env python3
"""Big lines (p = 11, s = 6; p = 13, s >= 5) as printed in the logs of lindiv_lines.yml (audit of 2026-12-07):
structure (s, f, n1 from the definitions, every R = 1 mod 2 ell p^n1 and prime by Pocklington, exceptional layers)
and the unit condition for the layers given (default 1..3), with ucheck.py's functions (own implementation).
usage: bigspot.py p FILE [n,n,...]
"""
import sys, runpy, os, time
from gmpy2 import mpz, powmod

p, fn = int(sys.argv[1]), sys.argv[2]
layers = [int(x) for x in sys.argv[3].split(",")] if len(sys.argv) > 3 else [1, 2, 3]
here = os.path.dirname(os.path.abspath(__file__))
sys.argv = ["ucheck.py", str(p), "3", "4", os.devnull]
g = runpy.run_path(os.path.join(here, "ucheck.py"))
sf, n1, pock, layer_ok, Dlog = g["sf"], g["n1"], g["pocklington"], g["layer_ok"], g["Dlog"]
bad = 0
for ln in open(fn):
    t = ln.split()
    ell, s, f, top, R = (int(x) for x in t[:5])
    exc = {int(w.split(":")[0]): int(w.split(":")[1]) for w in t[5:]}
    ok_struct = (s, f) == sf(ell) and top == n1(ell, s) and all(pock(Rr, 2 * ell * p ** top, (2, ell, p)) for Rr in [R] + list(exc.values())) \
        and all(1 <= n < top for n in exc)
    res = []
    for n in layers:
        if not (1 <= n < top):
            continue
        Rm = mpz(exc.get(n, R))
        x = 2
        while True:
            z = powmod(x, (Rm - 1) // p ** top, Rm)
            if powmod(z, p ** (top - 1), Rm) != 1:
                break
            x += 1
        t0 = time.time()
        res.append((n, layer_ok(Rm, ell, s, n, top, z, Dlog(Rm, ell, p ** min(n, s))), round(time.time() - t0)))
    bad += (not ok_struct) + sum(1 for r in res if not r[1])
    print(ell, s, f, top, "structure", "ok" if ok_struct else "NOT OK", "layers", res, flush=True)
print("RESULT", "OK" if bad == 0 else "NOT OK")
