import sys, time
from sympy import primerange
from lindiv import layer_test
p = int(sys.argv[1]); N = int(sys.argv[2]); lo = int(sys.argv[3]); hi = int(sys.argv[4])
t0 = time.time(); cnt = 0; bad = []; byS = {}
for ell in primerange(lo, hi):
    if ell == p or ell == 2:
        continue
    cnt += 1
    for n in range(1, N + 1):
        f, s, res = layer_test(p, n, ell)
        for i, ok, R in res:
            if not ok:
                bad.append((ell, n, i, f, s))
    byS[(s, f)] = byS.get((s, f), 0) + 1
print(f"p={p}: odd primes ell in [{lo},{hi}), n=1..{N}: {cnt} primes, uncertified={bad}, "
      f"time={time.time()-t0:.1f}s")
print("count by (s,f):", sorted(byS.items()))
