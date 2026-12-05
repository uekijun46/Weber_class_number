#!/usr/bin/env python3
# Unit test: k53fast.core_smax / core_singleton against span_export.py's loops (copied verbatim below) on random hypergraphs.
import sys, random
import numpy as np
sys.path.insert(0, __file__.rsplit("/", 1)[0] if "/" in __file__ else ".")
from k53fast import core_smax, core_singleton
p = 53
def original(rows):                       # rows: list of (c, coef, fac); span_export.py lines 41-71
    alive=set(range(len(rows))); ch=True
    while ch:
        occ={}
        for i in alive:
            for q in rows[i][2]:
                if q!=p: occ[q]=occ.get(q,0)+1
        bad={i for i in alive if any(q!=p and occ[q]<2 for q in rows[i][2])}; ch=bool(bad); alive-=bad
    ch=True
    while ch:
        sup={}
        for i in alive:
            for q in rows[i][2]:
                if q!=p: sup.setdefault(q,[]).append(i)
        grp={}
        for q,s in sup.items():
            if len(s)==2: grp.setdefault(tuple(s),[]).append(q)
        bad={i for s,qs in grp.items() if len(qs)>=2 for i in s}; alive-=bad; ch=bool(bad)
        while True:
            occ={}
            for i in alive:
                for q in rows[i][2]:
                    if q!=p: occ[q]=occ.get(q,0)+1
            bad={i for i in alive if any(q!=p and occ[q]<2 for q in rows[i][2])}
            if not bad: break
            alive-=bad; ch=True
    return alive
def singleton_only(rows):
    alive=set(range(len(rows))); ch=True
    while ch:
        occ={}
        for i in alive:
            for q in rows[i][2]:
                if q!=p: occ[q]=occ.get(q,0)+1
        bad={i for i in alive if any(q!=p and occ[q]<2 for q in rows[i][2])}; ch=bool(bad); alive-=bad
    return alive
rnd = random.Random(7); ntest = 0; nonempty = 0
for trial in range(400):
    n = rnd.randrange(1, 400); nlab = rnd.randrange(2, 300); w = rnd.randrange(1, 6)
    rows = []
    for _ in range(n):
        s = set(rnd.randrange(nlab) for _ in range(rnd.randrange(1, w + 1)))
        if rnd.random() < 0.2: s.add(p)
        rows.append((0, [], {q: 1 for q in s}))
    if rnd.random() < 0.3 and n > 2:          # plant pairs: two rows sharing two private labels
        a, b = rnd.sample(range(n), 2)
        for q in (1000 + trial * 2, 1001 + trial * 2): rows[a][2][q] = 1; rows[b][2][q] = 1
    sets = [[q for q in f if q != p] for c, coef, f in rows]
    A = original(rows); B = set(np.nonzero(core_smax(sets))[0].tolist())
    A1 = singleton_only(rows); B1 = set(np.nonzero(core_singleton(sets))[0].tolist())
    if A != B or A1 != B1: print("MISMATCH in trial", trial, len(A), len(B), len(A1), len(B1)); sys.exit(1)
    ntest += 1; nonempty += bool(A)
print("core_smax and core_singleton agree with span_export.py's loops on %d random cases (%d with a nonempty result)" % (ntest, nonempty))
