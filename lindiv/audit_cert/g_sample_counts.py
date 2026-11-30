#!/usr/bin/env python3
"""Audit, part g: do the counts printed in out5c/h_verify_*.txt belong to the complete set of lines?
Repeats the SELECTION of audit_p7/h_verify.py (rand:58608:20261130, part i of 2; and all lines with s >= 7) on the
view written by a_lines.py from the original files, and counts lines and layers (no unit computation here)."""
import random, glob
L = []
for fn in sorted(glob.glob("tmp/view_own_*.txt")):
    for ln in open(fn):
        t = ln.split()
        L.append((int(t[0]), int(t[1]), int(t[2]), int(t[3]), int(t[4]), {int(a): int(b) for a, b in (w.split(":") for w in t[5:])}))
L.sort(key=lambda x: x[0])
K, seed = 58608, 20261130
rng = random.Random(seed)
chosen = []
for b in range(K):
    a0 = b * len(L) // K; a1 = (b + 1) * len(L) // K
    if a1 > a0:
        chosen.append(L[rng.randrange(a0, a1)])
for part in (0, 1):
    c = [x for i, x in enumerate(chosen) if i % 2 == part]
    gcd_l = sum(x[3] - 1 for x in c if x[1] >= 3 or x[0] <= 400000)
    print(f"rand:{K}:{seed} part {part}/2: lines {len(c)} (ell from {c[0][0]} to {c[-1][0]}), layers {sum(x[3] - 1 for x in c)}, "
          f"of them by the gcd method {gcd_l}, by the shift form {sum(x[3] - 1 for x in c) - gcd_l}")
from collections import Counter
print("s of the chosen lines:", sorted(Counter(x[1] for x in chosen).items()))
s7 = [x for x in L if x[1] >= 7]
for part in (0, 1):
    c = [x for i, x in enumerate(s7) if i % 2 == part]
    print(f"s >= 7, part {part}/2: lines {len(c)} (ell from {c[0][0]} to {c[-1][0]}), layers {sum(x[3] - 1 for x in c)}")
