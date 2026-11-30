#!/usr/bin/env python3
"""Audit, part l: which lines had their unit condition recomputed by something other than the generator.
  own   : c_units.py (tmp/s12.txt = all lines with s <= 2, tmp/exc.txt, tmp/sel_s*.txt, tmp/s3_rest.txt, tmp/s4_rest.txt, tmp/s56_rest.txt, tmp/sel_table.txt)
  prev  : audit_p7/h_verify.py run by the author (selection rand:58608:20261130 over all lines, and all s >= 7;
          the selection is repeated here, see g_sample_counts.py)
  prev2 : audit_p7/h_verify.py run by this audit (rand:6000:31415926 over the lines with s <= 6)
Counts lines and layers (nc - 1) by s."""
import random, glob
L = {}
for fn in sorted(glob.glob("../out5c/c_*.txt")):
    for ln in open(fn):
        t = ln.split(None, 5)
        L[int(t[0])] = (int(t[1]), int(t[4]) - 1)
def ells(fn):
    return {int(ln.split(None, 1)[0]) for ln in open(fn)}
own = set()
for fn in ["tmp/s12.txt", "tmp/exc.txt", "tmp/s3_rest.txt", "tmp/s4_rest.txt", "tmp/s56_rest.txt", "tmp/sel_table.txt"] + sorted(glob.glob("tmp/sel_s*.txt")):
    own |= ells(fn)
srt = sorted(L)
def rand(pool, K, seed):
    rng = random.Random(seed); out = set()
    for b in range(K):
        a0 = b * len(pool) // K; a1 = (b + 1) * len(pool) // K
        if a1 > a0:
            out.add(pool[rng.randrange(a0, a1)])
    return out
prev = rand(srt, 58608, 20261130) | {e for e in srt if L[e][0] >= 7}
prev2 = rand([e for e in srt if L[e][0] <= 6], 6000, 31415926)
print("s : lines, layers | own implementation | h_verify (author's runs) | h_verify (this audit) | any of them | not recomputed outside the generator")
tot = [0] * 10
for s in range(1, 10):
    E = [e for e in srt if L[e][0] == s]
    def c(S):
        X = [e for e in E if e in S]
        return len(X), sum(L[e][1] for e in X)
    a = (len(E), sum(L[e][1] for e in E)); o = c(own); p1 = c(prev); p2 = c(prev2); u = c(own | prev | prev2)
    row = a + o + p1 + p2 + u
    tot = [x + y for x, y in zip(tot, row)]
    print(f"{s} : {a[0]}, {a[1]} | {o[0]}, {o[1]} | {p1[0]}, {p1[1]} | {p2[0]}, {p2[1]} | {u[0]}, {u[1]} | {a[0] - u[0]}, {a[1] - u[1]}")
print(f"all : {tot[0]}, {tot[1]} | {tot[2]}, {tot[3]} | {tot[4]}, {tot[5]} | {tot[6]}, {tot[7]} | {tot[8]}, {tot[9]} | {tot[0] - tot[8]}, {tot[1] - tot[9]}")
