#!/usr/bin/env python3
"""Audit (p = 7): adds up the outputs out/c_s*.txt of c_units7.py (lines and layers by s, failures) and compares
with the totals of the certificates (out/a_lines.txt).  The partial run for s = 8 is read from out/c_s8.err."""
import re, glob, ast

lines = {}; layers = {}; failed = 0; dis = 0; files = 0; later = 0; exc = 0
done34 = set()
for fn in sorted(glob.glob("out/c_s12_*.txt") + glob.glob("out/c_s34d_*.txt") + glob.glob("out/c_s34_*.txt") + glob.glob("out/c_s56_*.txt") + ["out/c_s7.txt"]):
    try:
        txt = open(fn).read()
    except OSError:
        continue
    k = re.search(r"c_s34d?_(c_\d+_\d+)\.txt", fn)
    if k:                      # s = 3, 4 was run by two processes (ascending and descending order of the files)
        if k.group(1) in done34 or "FAILED" not in txt:
            continue
        done34.add(k.group(1))
    m = re.search(r"lines (\d+), layers (\d+) \(of them exceptional n:R' (\d+)\), FAILED (\d+), disagreements \(between methods, or fast vs plain\) (\d+), "
                  r"lines by s (\[.*?\]), layers by s (\[.*?\]), resid: factors that needed m > 0: (\d+)", txt)
    if not m:
        print("no result in", fn); continue
    files += 1
    exc += int(m.group(3)); failed += int(m.group(4)); dis += int(m.group(5)); later += int(m.group(8))
    for s, c in ast.literal_eval(m.group(6)):
        lines[s] = lines.get(s, 0) + c
    for s, c in ast.literal_eval(m.group(7)):
        layers[s] = layers.get(s, 0) + c
tot = None
for ln in open("out/a_lines.txt"):
    if ln.startswith("per s [unit layers, configurations]:"):
        tot = dict(ast.literal_eval(ln.split(":", 1)[1].strip()))
    if ln.startswith("s distribution:"):
        sd = dict(ast.literal_eval(ln.split(":", 1)[1].strip()))
print(f"result files read: {files}; FAILED layers {failed}; disagreements {dis}; exceptional layers n:R' among the layers {exc}; "
      f"residue form: factors that needed m > 0: {later}")
print("s | lines in the certificates | unit layers | lines recomputed | layers recomputed")
a = b = c = d = 0
for s in sorted(sd):
    print(s, "|", sd[s], "|", tot[s][0], "|", lines.get(s, 0), "|", layers.get(s, 0))
    a += sd[s]; b += tot[s][0]; c += lines.get(s, 0); d += layers.get(s, 0)
print("total |", a, "|", b, "|", c, "|", d)
try:
    ns = [int(m.group(1)) for m in re.finditer(r"ell=3376853 n=(\d+) R=\d+ verdicts=\[True\]", open("out/c_s8.err").read())]
    bad = re.findall(r"ell=3376853 n=\d+ R=\d+ verdicts=\[False\]", open("out/c_s8.err").read())
    print(f"s = 8 (ell = 3376853), run stopped by the auditor: layers with verdict True: n = {min(ns)}..{max(ns)} ({len(ns)} layers), verdict False: {len(bad)}")
except (OSError, ValueError):
    pass
