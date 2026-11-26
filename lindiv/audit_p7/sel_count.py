#!/usr/bin/env python3
"""Counts distinct lines / layers covered by the h_verify.py runs (replicates the selection rules of h_verify.py).
usage: sel_count.py p SELECT[,SELECT...] file..."""
import sys, random
import cert
p = int(sys.argv[1]); sels = sys.argv[2].split(","); files = sys.argv[3:]
lines = []
for fn in files:
    for ln in open(fn):
        if ln.strip() and not ln.startswith("FAIL"):
            lines.append(cert.parse(ln))
lines.sort()
seen = {}
for sel in sels:
    kind = sel.split(":")
    if kind[0] == "file":          # file:PATH = the lines of a certificate file listed in PATH
        want = set(cert.parse(ln)[0] for ln in open(kind[1]) if ln.strip())
        chosen = [L for L in lines if L[0] in want]
    elif kind[0] == "lt":
        chosen = [L for L in lines if L[0] < int(kind[1])]
    elif kind[0] == "s3":
        chosen = [L for L in lines if L[1] >= 3 and (int(kind[2]) if len(kind) > 2 else 0) <= L[0] < int(kind[1])]
    else:
        K, seed = int(kind[1]), int(kind[2])
        lo = int(kind[3]) if len(kind) > 3 else 0
        exb = int(kind[4]) if len(kind) > 4 else 0
        pool = [L for L in lines if L[0] >= lo and not (L[1] >= 3 and L[0] < exb)]
        rng = random.Random(seed)
        chosen = []
        for b in range(K):
            a0 = b * len(pool) // K; a1 = (b + 1) * len(pool) // K
            if a1 > a0:
                chosen.append(pool[rng.randrange(a0, a1)])
    new = 0
    for L in chosen:
        if L[0] not in seen:
            seen[L[0]] = L[3] - 1
            new += 1
    print(f"{sel}: {len(chosen)} lines ({len(set(L[0] for L in chosen))} distinct), {sum(L[3]-1 for L in chosen)} layers, new distinct lines: {new}")
print(f"TOTAL distinct lines: {len(seen)} of {len(lines)}; distinct layers: {sum(seen.values())} of {sum(L[3]-1 for L in lines)}")
