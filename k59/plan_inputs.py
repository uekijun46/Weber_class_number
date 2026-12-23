# Inputs of plan_cost.py (measured on 2026-12-11, branch weekend/k59-plan; see docs/k59_plan.md, sections 3 and 4).
# Yield per element (low, central, high): Poisson +-2 sigma on the pooled counts.
#   w = 10: run 47644826259 (1,250 relations / 1.18e10 elements) + local samples (234 / 2.363e9): 1,484 / 1.416e10
#   w = 11: local, 60 random parts of 600,000: 267 / 6.315e9;  w = 12: local, 24 random parts (3,800 supports each): 67 / 2.428e9
from math import sqrt
def _y(n, e): return ((n - 2 * sqrt(n)) / e, n / e, (n + 2 * sqrt(n)) / e)
Y[7] = _y(5779, 4.81e9); Y[8] = _y(10902, 2.08e10); Y[9] = _y(5952, 2.96e10)
Y[10] = _y(1484, 1.416e10); Y[11] = _y(267, 6.315e9); Y[12] = _y(67, 2.428e9)
# runner us per element with k59s.c (fast, central, slow) = local k59s.c speed x runner/local factor 1.35 / 1.5 / 1.75
# (factor: k53s.c on runners 0.85 us (w = 9) and 1.2 us (w = 10) in run 47644826259, on this machine 0.539 and 0.844 us).
# local k59s.c: w = 7, 8 not re-measured (k53s.c runner speeds 0.75-0.8 us kept, they do not matter); w = 9 0.418,
# w = 10 0.417, w = 11 0.435, w = 12 0.452 us.
LOC = {9: 0.418, 10: 0.417, 11: 0.435, 12: 0.452}
SPEED = {w: (LOC[w] * 1.35, LOC[w] * 1.5, LOC[w] * 1.75) for w in LOC}
SPEED[7] = (0.75, 0.8, 0.9); SPEED[8] = (0.75, 0.8, 0.9)
RUN_VCPU_H = 20 * 4 * 5.5   # one Actions run: 20 jobs x 4 vCPU x ~5.5 h of search (timeout 350 min)
