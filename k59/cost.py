# search cost model (estimate only): fill relations greedily from the highest-yield weight; elements per weight = all
# canonical supports x 2^(w-1) signs x 13 values of c; yields measured (w <= 10) or extrapolated geometrically (ratio r).
from math import comb
def avail(p, w): return comb(p, w) // p * 2 ** (w - 1) * 13
Y = {59: {7: 1.20e-6, 8: 5.23e-7, 9: 2.01e-7, 10: 1.06e-7}, 61: {7: 7.73e-8, 8: 3.31e-8, 9: 1.30e-8, 10: 5.51e-9},
     53: {8: 2.1e-6, 9: 1.15e-6, 10: 6.5e-7}}
US = 0.85e-6   # s per element on a runner vCPU (measured 0.84-0.86 at w = 8, 9; walk cost excluded)
for p, R in [(53, 1.69e6), (59, 0.9e6), (59, 1.5e6), (61, 1.0e6), (61, 1.7e6)]:
    for r in [0.5, 0.4]:
        y = dict(Y[p]); w = max(y)
        while w < 16: y[w + 1] = y[w] * r; w += 1
        need = R; el = 0; used = []
        for w in sorted(y):
            if need <= 0: break
            a = avail(p, w); got = min(need, a * y[w]); e = got / y[w]; el += e; need -= got
            used.append(f"w{w}:{e:.2e}({100*e/a:.0f}%)")
        print(f"p={p} R={R:.2e} ratio {r}: elements {el:.2e}, {el*US/3600:.0f} vCPU-h at 0.85 us;  " + " ".join(used))
