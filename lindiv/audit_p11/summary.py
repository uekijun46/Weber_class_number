"""Audit (p = 11): union of the lines whose gcd condition was recomputed by cert11.py (out/gcd_*.txt)."""
import glob, re
from cert11 import parse
lines, _ = parse(['../out11/u_0.txt', '../out11/u_1.txt'])
ok = {}; bad = []
for fn in sorted(glob.glob('out/gcd_*.txt')):
    for ln in open(fn):
        m = re.match(r"(\d+) s=(\d) n1=(\d+) exc=(\d+) ok=(\w+)", ln)
        if m:
            ell = int(m.group(1))
            if m.group(5) != 'True':
                bad.append(ell)
            ok[ell] = True
tot_layers = sum(lines[l][2] - 1 for l in lines)
lay = sum(lines[l][2] - 1 for l in ok)
by = {}
for l in ok:
    by[lines[l][0]] = by.get(lines[l][0], 0) + 1
allby = {}
for l in lines:
    allby[lines[l][0]] = allby.get(lines[l][0], 0) + 1
exc = [l for l in lines if lines[l][4]]
print(f"distinct lines rechecked {len(ok)} of {len(lines)} ({100*len(ok)/len(lines):.2f} %), layers {lay} of {tot_layers} ({100*lay/tot_layers:.2f} %), failures {len(bad)}")
print("by s (rechecked/all):", {s: (by.get(s, 0), allby[s]) for s in sorted(allby)})
print("lines with exceptional entries rechecked:", sum(1 for l in exc if l in ok), "of", len(exc))
