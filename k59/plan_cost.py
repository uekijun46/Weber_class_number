# Search cost for k_59 (ESTIMATE ONLY, branch weekend/k59-plan): fill R relations greedily by relations per vCPU-second,
# weight by weight; elements per weight = all canonical supports x 2^(w-1) signs x 13 values of c (a = +-1, |c| <= 6).
# Yields: measured (see docs/k59_plan.md, section 2); speeds: runner us/element (vCPU of a GitHub-hosted 4-vCPU runner).
#   python3 plan_cost.py
from math import comb
p = 59
def avail(w): return comb(p, w) // p * 2 ** (w - 1) * 13
# yields per element: (low, central, high); w <= 10 from run 47644826259 (+ the local samples for w = 10), w = 11, 12 local
Y = {7: (1.20e-6,) * 3, 8: (5.23e-7,) * 3, 9: (2.01e-7,) * 3, 10: None, 11: None, 12: None}
SPEED = {}   # runner us per element with k59s.c: (fast, central, slow)
exec(open(__file__.replace('plan_cost.py', 'plan_inputs.py')).read())   # fills Y[10..12], SPEED, RUN_VCPU_H
if __name__ == "__main__":
    for R in [0.9e6, 1.2e6, 1.5e6, 2.0e6]:
        out = []
        for k, name in [(2, "optimistic"), (1, "central"), (0, "pessimistic")]:
            # optimistic = high yield with fast speed; pessimistic = low yield with slow speed
            kk = {2: (2, 0), 1: (1, 1), 0: (0, 2)}[k]
            ws = sorted(Y, key=lambda w: -Y[w][kk[0]] / SPEED[w][kk[1]])
            need = R; h = 0.0; used = []
            for w in ws:
                if need <= 0: break
                a = avail(w); got = min(need, a * Y[w][kk[0]]); e = got / Y[w][kk[0]]; need -= got
                h += e * SPEED[w][kk[1]] * 1e-6 / 3600
                used.append("w%d %.0f%%" % (w, 100 * e / a))
            out.append("%s %.0f vCPU-h = %.1f runs (%s)%s" % (name, h, h / RUN_VCPU_H, ", ".join(used), "" if need <= 0 else " NOT REACHED"))
        print("R = %.1e:\n   " % R + "\n   ".join(out))
