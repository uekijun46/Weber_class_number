#!/usr/bin/env python3
"""Audit (p = 13): union of the (ell, layer) pairs whose gcd condition was recomputed by cert13.py (out/gcd_*.txt),
against the certificate files; prints counts by s.  Lines are counted as fully covered only if all layers 1..n1-1 are."""
import glob, re
import cert13 as C

L, _ = C.parse(['../out13/u_0.txt', '../out13/u_1.txt'])
done = set(); bad = []
for fn in sorted(glob.glob('out/gcd_*.txt')):
    for ln in open(fn):
        m = re.match(r'^(\d+) s=(\d+) n1=(\d+) exc=(\d+) ok=(\w+)', ln)
        if m:
            ell = int(m.group(1)); top = int(m.group(3))
            if m.group(5) != 'True':
                bad.append((fn, ln.strip()))
            for n in range(1, top):
                done.add((ell, n))
            continue
        m = re.match(r'^(\d+) layer (\d+) R=(\w+) ok=(\w+)', ln)
        if m:
            if m.group(4) != 'True':
                bad.append((fn, ln.strip()))
            done.add((int(m.group(1)), int(m.group(2))))
tot_layers = sum(v[2] - 1 for v in L.values())
by_s = {}
for ell, v in L.items():
    s = v[0]
    nl = sum(1 for n in range(1, v[2]) if (ell, n) in done)
    full = nl == v[2] - 1
    a = by_s.setdefault(s, [0, 0, 0, 0])
    a[0] += 1; a[1] += full; a[2] += v[2] - 1; a[3] += nl
exc_total = sum(len(v[4]) for v in L.values())
exc_done = sum(1 for ell, v in L.items() for n in v[4] if (ell, n) in done)
print("failures:", len(bad), bad[:5])
for s in sorted(by_s):
    a = by_s[s]
    print(f"s={s}: lines {a[0]}, fully rechecked {a[1]}, layers {a[2]}, rechecked layers {a[3]}")
lines_full = sum(a[1] for a in by_s.values())
print(f"total: lines fully rechecked {lines_full} / {len(L)} ({100 * lines_full / len(L):.1f} %), "
      f"layers {len(done)} / {tot_layers} ({100 * len(done) / tot_layers:.1f} %), exception entries {exc_done}/{exc_total}")
