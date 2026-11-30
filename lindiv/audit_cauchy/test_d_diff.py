"""Task 2d: differential test of cfg_check.check_cfg (object under test) against the auditor's propc.check_C.
Random and perturbed triples; verdicts must agree.   usage: test_d_diff.py p ntrip seed file"""
import sys, random, time
sys.path.insert(0, "..")
import cfg_check                      # object under test
from propc import check_C
p, ntrip, seed = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
rng = random.Random(seed); t0 = time.time()
lines = [ln.split() for ln in open(sys.argv[4])]
lines = [t for t in lines if int(t[0]) < 60000]
agree_valid = agree_invalid = 0; dis = []; reasons = {}
while agree_valid + agree_invalid + len(dis) < ntrip:
    t = rng.choice(lines); ell, s, f, no, nc = (int(x) for x in t[:5])
    mode = rng.randrange(10)
    if no > nc and mode < 7:
        j = rng.randrange(no - nc); n = nc + j
        d, rho0, K = (int(x) for x in t[5 + j].split(":"))
        pu = p ** (n + 1 - 2 * s)
        if mode == 0: pass
        elif mode == 1: K += rng.choice([-1, 1, 2, -2, 3])
        elif mode == 2: rho0 += rng.choice([1, -1, d, -d, 2 * d, pu, -pu])
        elif mode == 3: d = rng.choice([-d, d + 1, d - 1, 2 * d, d * ell, d + pu, 0])
        elif mode == 4: n += rng.choice([-1, 1])
        elif mode == 5: K = rng.choice([0, 1, ell, ell + 1, 2 * K, -K])
        else: rho0 = rng.randrange(pu); K = rng.choice([2, 4, K])
    else:
        n = rng.randrange(2 * s, no + 1)
        pu = p ** (n + 1 - 2 * s)
        d = rng.choice([1, 1, 2, 3, -1, 7, rng.randrange(1, max(2, min(pu, 300)))]); rho0 = rng.randrange(pu); K = rng.choice([2, 2, 4, 6])
    if n < 2 * s: n = 2 * s
    a = cfg_check.check_cfg(p, ell, n, s, d, rho0, K)
    b = check_C(p, ell, n, s, d, rho0, K)
    if (a is None) != (b is None):
        dis.append((ell, n, s, d, rho0, K, a, b))
    elif a is None: agree_valid += 1
    else:
        agree_invalid += 1; reasons[(a, b[:1])] = reasons.get((a, b[:1]), 0) + 1
print(f"p={p}: triples {ntrip}: both accept {agree_valid}, both reject {agree_invalid}, DISAGREE {len(dis)} {dis[:5]}; reject reasons (cfg_check, auditor's first failing condition): {sorted(reasons.items(), key=lambda x: -x[1])}; {time.time()-t0:.0f}s")
