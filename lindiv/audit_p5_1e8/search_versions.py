#!/usr/bin/env python3
"""How many lines of a certificate file made with "--search 1" would differ with the default search (version 2) of
the current cfg_find.py?  (Uses the author's cfg_find.py from DIR; a remark on the instructions for regenerating,
not a check of the certificates.)
usage: search_versions.py FILE DIR"""
import sys
sys.path.insert(0, sys.argv[2])
import cfg_find
n = 0; diff = []; mism1 = 0
for ln in open(sys.argv[1]):
    t = ln.split(); k = t.index("|")
    ell = int(t[0]); nc = int(t[4]); cf = t[k + 1:]
    cfg_find.SEARCH = 1
    r1 = cfg_find.configurations(5, ell)
    cfg_find.SEARCH = 2
    r2 = cfg_find.configurations(5, ell)
    n += 1
    if [f"{d}:{r}:{K}" for d, r, K in r1[4]] != cf or r1[3] != nc:
        mism1 += 1
    if r1 != r2:
        diff.append((ell, r1[0], r1[3], r2[3]))
print(f"{sys.argv[1].split('/')[-1]}: lines {n}; lines whose configurations differ from the search of version 1: {mism1}; "
      f"lines where version 2 gives another result: {len(diff)} (ell, s, nc version 1, nc version 2): {diff[:20]}")
