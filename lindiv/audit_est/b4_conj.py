#!/usr/bin/env python3
"""B4: time per conjugate of units_big.conjugate_logs (1 process) for a prime ell with large s, with the
discrete-log table that certify() would build (units3.Dlog2 with ndlogs = sum_{n<n_c} p^min(n,s)).
Repository modules used for timing only.  usage: b4_conj.py p ell n"""
import sys, os, time, resource
os.environ["LINDIV_PROCS"] = "1"
sys.path.insert(0, "/home/claude/Weber_class_number/lindiv")
from gmpy2 import mpz, powmod, is_prime
import cfg_find, units3, units_big
p, ell, n = (int(x) for x in sys.argv[1:4])
s, f, nold, nc, cfgs = cfg_find.configurations(p, ell)
top = nc
step = 2 * ell * p ** top
k = 0
while True:
    k += 1
    R = mpz(1 + k * step)
    if is_prime(R):
        break
x = 2
while True:
    z = powmod(x, (R - 1) // p ** top, R)
    if powmod(z, p ** (top - 1), R) != 1:
        break
    x += 1
nd = sum(p ** min(m, s) for m in range(1, top))
t0 = time.time()
dl = units3.Dlog2(R, ell, nd)
t1 = time.time()
dv = units_big.conjugate_logs(p, R, ell, s, n, z, top, dl, procs=1)
t2 = time.time()
D = p ** min(n, s)
rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6
print(f"p={p} ell={ell} s={s} n_c={nc} R_bits={R.bit_length()} table m={dl.m} (ell/m={ell/dl.m:.1f}) build={t1-t0:.1f}s "
      f"layer n={n}: {D} conjugates in {t2-t1:.2f}s = {(t2-t1)/D*1e6:.1f} us/conjugate; total conjugates {nd:.3e} "
      f"-> {nd*(t2-t1)/D/3600:.1f} core-hours at this rate; maxrss {rss:.2f} GB", flush=True)
