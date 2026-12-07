#!/usr/bin/env python3
"""Summary of fullrest{11,13}_raw.txt (audit 2026-12-07): lines whose every layer 1 <= n < n1 was recomputed."""
import ast, re, sys
for p in (11, 13):
    lst = [l.split() for l in open(f"fullrest{p}_list.txt")]
    done = {}; bad = 0
    for ln in open(f"fullrest{p}_raw.txt"):
        m = re.match(r"(\d+) (\d+) (\d+) (\d+) structure (ok|NOT OK) layers (\[.*\])", ln)
        if m:
            ell, s, f, top = (int(m.group(i)) for i in range(1, 5))
            res = ast.literal_eval(m.group(6))
            full = sorted(n for n, _, _ in res) == list(range(1, top))
            ok = m.group(5) == "ok" and all(r[1] for r in res) and full
            done[ell] = (s, top, len(res), ok)
            bad += not ok
    print(f"p={p}: partial lines {len(lst)}, fully recomputed {len(done)} "
          f"(layers {sum(v[2] for v in done.values())}), not ok {bad}; not done: {[l[0] + ' s=' + l[1] for l in lst if int(l[0]) not in done]}")
