#!/usr/bin/env python3
"""B3: time per prime split by s (p = 5, 1 process).  For each selected prime: generation exactly as cert_gen.py
(cfg_find.configurations + units3.certify(top=nc) + units3.line), then cert_check.py on the one line, then
audit_p7/h_verify.py on the view.  Repository modules are used only for timing.
usage: b3_split.py CENTER QUOTAS   (QUOTAS like 1:40,2:20,3:10) -> out/split_CENTER.txt"""
import sys, os, time, subprocess
os.environ["LINDIV_PROCS"] = "1"
D = "/home/claude/Weber_class_number/lindiv"
sys.path.insert(0, D)
from flint import fmpz
from cfg_find import configurations
from units3 import certify, line

def exact_s(ell):
    x = ell ** 4 - 1; s = 0
    while x % 5 == 0:
        x //= 5; s += 1
    return s

C = int(sys.argv[1]); quotas = dict(tuple(map(int, q.split(":"))) for q in sys.argv[2].split(","))
sel = []
for s, k in sorted(quotas.items()):
    m = 5 ** s
    roots = sorted({pow(a, 5 ** (s - 1), m) for a in range(1, 5)})
    got = []
    x0 = C - C % m
    while len(got) < k:
        for r in roots:
            x = x0 + r
            if x >= C and fmpz(x).is_prime() and exact_s(x) == s and len(got) < k:
                got.append(x)
        x0 += m
    sel += [(s, x) for x in got]
out = open(f"{D}/audit_est/out/split_{C}.txt", "a")
for s, ell in sel:
    t0 = time.time()
    s1, f, nold, nc, cfgs = configurations(5, ell)
    s2, f2, top, used = certify(5, ell, top=nc)
    t = line(ell, s1, f, nc, used).split()
    L = " ".join([t[0], t[1], t[2], str(nold)] + t[3:] + ["|"] + [f"{d}:{r}:{K}" for d, r, K in cfgs])
    t1 = time.time()
    cf = f"{D}/audit_est/out/tmp_line_{C}_{ell}.txt"; vf = f"{D}/audit_est/out/tmp_view_{C}_{ell}.txt"
    open(cf, "w").write(L + "\n")
    r1 = subprocess.run(["python3", "cert_check.py", "5", str(ell), str(ell + 1), cf, "--view", vf], cwd=D, capture_output=True, text=True)
    t2 = time.time()
    r2 = subprocess.run(["python3", "h_verify.py", "5", f"lt:{ell+1}", vf], cwd=D + "/audit_p7", capture_output=True, text=True)
    t3 = time.time()
    chk = r1.stdout.strip().splitlines()[-1] if r1.stdout.strip() else "?"
    ver = "FAILED layers: 0" in r2.stdout
    open(f"{D}/audit_est/out/verify_{C}_{ell}.txt","w").write(r2.stdout + r2.stderr[-2000:])
    conj = sum(5 ** min(n, s1) for n in range(1, nc))
    out.write(f"{ell} s={s1} f={f} nold={nold} nc={nc} conj={conj} gen={t1-t0:.3f} check={t2-t1:.3f} verify={t3-t2:.3f} "
              f"check_last={chk} verify_ok={ver}\n"); out.flush()
