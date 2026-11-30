"""Task 2d: targeted differential test for the rarely used branches (condition 4; ell | d_eta), small ell, random d."""
import sys, random, time
sys.path.insert(0, "..")
import cfg_check
from aud_common import params, nold
from propc import check_C
p, ntrip, seed = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
rng = random.Random(seed); t0 = time.time()
ells = [q for q in (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 41, 43, 71) if q != p]
cnt = {}; dis = []
for _ in range(ntrip):
    ell = rng.choice(ells); s, f = params(p, ell); no = nold(p, ell, s)
    n = rng.randrange(2 * s, no + 2); pu = p ** (n + 1 - 2 * s)
    d = rng.randrange(1, min(pu, 2000)) * rng.choice([1, 1, -1]); K = rng.choice([2, 2, 4, 4, 6, 8])
    lo = max(0, -(K - 1) * d); hi = min(pu, pu - (K - 1) * d)
    if hi <= lo: continue
    rho0 = rng.randrange(lo, hi)
    a = cfg_check.check_cfg(p, ell, n, s, d, rho0, K); b = check_C(p, ell, n, s, d, rho0, K)
    key = (a, b if b is None else b.split(":")[0] + (":" + b.split(":")[1] if "d_eta" in b else ""))
    cnt[key] = cnt.get(key, 0) + 1
    if (a is None) != (b is None): dis.append((ell, n, d, rho0, K, a, b))
print(f"p={p}: DISAGREE {len(dis)} {dis[:5]}; verdict pairs {sorted(cnt.items(), key=lambda x: -x[1])}; {time.time()-t0:.0f}s")
