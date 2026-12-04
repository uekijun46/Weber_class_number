#!/usr/bin/env python3
"""B2/B3: model of the total core time of a decade (p = 5) from the per-s measurements (b3_split.py):
T = sum_s N_s * t_s, t_s = mean(gen) + mean(verify) - 0.09 s (start-up of h_verify) + check per prime of the window.
N_s: s <= 5 from the density 4/5 * 5^-(s-1) of pi(decade); s >= 6 exact counts (a_counts.scan).
s = 9..12 (not measured): generation extrapolated by the number of conjugates at the s = 8 rate; verification not modelled."""
import re
from collections import defaultdict
def load(fn):
    d = defaultdict(list)
    for ln in open(fn):
        m = dict(re.findall(r"(\w+)=([\w.]+)", ln))
        d[int(m["s"])].append((float(m["gen"]), float(m["verify"]), int(m["conj"])))
    return d
win = {50000000: (1097, {1: 866, 2: 178, 3: 43, 4: 9, 5: 1}, 37.7, 5.1),
       500000000: (1003, {1: 796, 2: 171, 3: 22, 4: 12, 5: 2}, 112.0, 15.3)}
dec = {50000000: (5096876, {6: 1266, 7: 262, 8: 56, 9: 11, 10: 1}),
       500000000: (45086079, {6: 11569, 7: 2332, 8: 456, 9: 86, 10: 18, 11: 4, 12: 1})}
hv = {500891693: None}    # h_verify for s = 8 at 5e8 was killed (out of memory); use the 5e7 ratio verify/gen instead
import sys
VER8 = float(sys.argv[1]) if len(sys.argv) > 1 else 379.0
res = {}
for C in (50000000, 500000000):
    d = load(f"out/split_{C}.txt")
    nw, cw, Tw, chk = win[C]; chk_pp = chk / nw
    t = {}
    print(f"== center {C}")
    for s in sorted(d):
        g = sum(x[0] for x in d[s]) / len(d[s]); v = sum(max(x[1] - 0.09, 0) for x in d[s]) / len(d[s])
        c = sum(x[2] for x in d[s]) / len(d[s])
        t[s] = [g, v, c]
        print(f"  s={s}: n={len(d[s])} gen {g*1e3:.1f} ms, verify {v*1e3:.1f} ms, conjugates {c:.0f}")
    if C == 500000000:
        # s = 7: the verify in the split run was killed (two runs at once, out of memory); solo rerun: 60.5 s, 3.8 GB
        t[7][1] = 60.5 - 0.09
        # s = 8: h_verify killed (out of memory, 6.3 GB) even alone; use the s = 7 growth 5e7 -> 5e8 (x1.65) on the
        # s = 8 value at 5e7 (229 s): 379 s; the sqrt(ell) growth of the dlog part would give 724 s
        t[8][1] = VER8
        print(f"  s=7 verify := 60.4 s (solo rerun); s=8 verify := {VER8} s (not measurable here)")
    # s <= 2: the one-line subprocess runs are dominated by start-up; use the residual of the window instead
    big = sum(cw[s] * (t[s][0] + t[s][1]) for s in cw if s >= 3)
    n12 = cw[1] + cw[2]
    c12 = (Tw - big) / n12
    print(f"  s<=2 per prime (window residual, incl. check of all lines): {c12*1e3:.1f} ms")
    N, big = dec[C]
    tot = defaultdict(float)
    for s in range(1, 6):
        Ns = N * 0.8 * 5 ** -(s - 1)
        tot["s<=2" if s <= 2 else "s=3..5"] += Ns * (c12 if s <= 2 else t[s][0] + t[s][1])
    rate8 = t[8][0] / t[8][2]
    for s, Ns in big.items():
        if s <= 8:
            tot["s=6..8"] += Ns * (t[s][0] + t[s][1])
        else:
            conj = sum(5 ** min(n, s) for n in range(1, 2 * s + 9))   # n_c about 2s+9 (A3: 37 for s=12)
            tot["s>=9 gen only"] += Ns * conj * rate8
    allt = sum(tot.values())
    print("  decade core-hours by part:", {k: round(v / 3600, 1) for k, v in tot.items()}, "total", round(allt / 3600, 1),
          f"-> mean {allt/N*1e3:.1f} ms per prime; s<=5 only: {(tot['s<=2']+tot['s=3..5'])/N*1e3:.1f} ms")
    res[C] = tot
r = sum(res[500000000].values()) / sum(res[50000000].values())
r5 = (res[500000000]["s<=2"] + res[500000000]["s=3..5"]) / (res[50000000]["s<=2"] + res[50000000]["s=3..5"])
print(f"ratio of decade totals 10^8..10^9 / 10^7..10^8: all parts {r:.1f}; s<=5 only {r5:.1f}")
