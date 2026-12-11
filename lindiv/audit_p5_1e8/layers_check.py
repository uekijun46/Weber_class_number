#!/usr/bin/env python3
"""Per interval: (layers with a unit certificate) - (layers recomputed by h_verify in the generating run) must be the
sum of nc - 1 over the lines with s >= 9 of that interval (nc from the log of the run of lindiv_lines.yml).
usage: layers_check.py gen5.json lines5.txt"""
import sys, json
rows = json.load(open(sys.argv[1]))["rows"]
big = {}
for ln in open(sys.argv[2]):
    t = ln.split()
    if len(t) > 12 and t[0].isdigit():
        big[int(t[0])] = int(t[4])           # nc
bad = 0; tot = 0
for r in rows:
    inside = [e for e in big if r["a"] <= e < r["b"]]
    diff = r["layers_units"] - r["verifier_layers"]
    want = sum(big[e] - 1 for e in inside)
    tot += diff
    if diff != want or len(inside) != r["unverified"]:
        bad += 1; print("MISMATCH", r["a"], diff, want)
    elif inside:
        print(f"[{r['a']},{r['b']}): {r['layers_units']} - {r['verifier_layers']} = {diff} = nc - 1 of {inside}")
print(f"intervals {len(rows)}, lines with s >= 9: {len(big)}, layers not recomputed in the generating run {tot}, mismatches {bad}")
