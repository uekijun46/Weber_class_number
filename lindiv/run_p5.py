import sys, time
from lindiv import layer_test
p = int(sys.argv[1]); N = int(sys.argv[2]); ells = [int(x) for x in sys.argv[3].split(",")]
for ell in ells:
    t0 = time.time()
    bad = []
    for n in range(1, N + 1):
        f, s, res = layer_test(p, n, ell)
        for i, ok, R in res:
            if not ok:
                bad.append((n, i))
    print(f"p={p} ell={ell} f={f} s={s} n=1..{N}: components/layer={len(res)} "
          f"uncertified={bad} time={time.time()-t0:.1f}s", flush=True)
