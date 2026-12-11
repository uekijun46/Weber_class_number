#!/usr/bin/env python3
"""Collects the RESULT lines of out/ for the three regenerated intervals and compares the counts with the log of the
generating run (gen5.json).   usage: summary.py > summary.txt
(check_lines.py exits with status 0 exactly when its RESULT line says "problems 0"; the line "exit N" at the end of
an output file is written by run_interval.sh.  It is missing in out/u4_56000000.txt because that driver was stopped
while the step was running, in order to run the remaining steps in parallel; the step itself ran to its end.)"""
import re, json, glob, os
here = os.path.dirname(os.path.abspath(__file__))
rows = {r["a"]: r for r in json.load(open(os.path.join(here, "gen5.json")))["rows"]}
allok = True
tot = dict(lines=0, cfg=0, t1=0, ulines=0, ulayers=0, uskipped=0, ufailed=0, lit=0)
for a, b in ((10 ** 7, 12 * 10 ** 6), (56 * 10 ** 6, 58 * 10 ** 6), (98 * 10 ** 6, 10 ** 8)):
    r = rows[a]
    print(f"interval [{a},{b}):")
    def rd(name):
        fn = os.path.join(here, "out", f"{name}_{a}.txt")
        return open(fn).read() if os.path.exists(fn) else ""
    st = rd("struct")
    m = re.search(r"lines (\d+), primes of the interval (\d+), per-line checks on (\d+) lines, configurations checked (\d+), primes that need Theorem 1' \(among the checked lines\) (\d+); "
                  r"whole file: layers below n0 (\d+), layers below nc (\d+), exceptional entries (\d+), max nc (\d+), max bits of R (\d+); problems (\d+)", st)
    if not m:
        print("   struct: no result"); allok = False; continue
    lines, npr, chk, ncfg, nt1, lold, lun, nexc, maxnc, bits, prob = (int(x) for x in m.groups())
    same = (lines == npr == chk == r["primes"] and ncfg == r["configurations"] and nt1 == r["thm1prime"] and lold == r["layers_old"] and lun == r["layers_units"]
            and nexc == r["exceptional"] and maxnc == r["max_nc"] and bits == r["max_bits"])
    ok = same and prob == 0 and "PROBLEMS:" not in st
    print(f"   struct: lines {lines}, configurations {ncfg}, Theorem 1' {nt1}, layers below n0 {lold}, below nc {lun}, exceptional {nexc}, max nc {maxnc}, bits {bits}; "
          f"problems {prob}; equal to the counts of cert_check.py in the log: {same}")
    allok &= ok
    tp = rd("thm1p")
    m = re.search(r"in the file (\d+), tested here (\d+), ok (\d+); problems (\d+)", tp)
    if m:
        g = [int(x) for x in m.groups()]
        ok = g[0] == g[1] == g[2] == nt1 and g[3] == 0
        print(f"   Theorem 1': {g[0]} primes, tested {g[1]}, ok {g[2]}: {'all confirmed' if ok else 'NOT complete'}")
        allok &= ok
    else:
        print("   Theorem 1': no result"); allok = False
    ul = uc = us = uf = ulit = 0; per = {}
    for name in ("u12", "u3", "u4", "u5", "u6", "u7", "u8", "u9", "u10"):
        t = rd(name)
        m = re.search(r"lines (\d+), layers computed (\d+), layers skipped (\d+), FAILED layers (\d+), layers also decided by the literal form (\d+); per s \(lines, computed, skipped\): (\{.*?\}); problems (\d+)", t)
        if not m:
            if name not in ("u9", "u10"):
                print(f"   units {name}: no result yet")
            continue
        g = [int(x) for x in (m.group(1), m.group(2), m.group(3), m.group(4), m.group(5), m.group(7))]
        ul += g[0]; uc += g[1]; us += g[2]; uf += g[3] + g[5]; ulit += g[4]
        for k, v in eval(m.group(6)).items():
            per[k] = v
        if "PROBLEMS:" in t:
            uf += 1
    print("   units per s (lines, layers computed, layers skipped):", dict(sorted(per.items())))
    ok = ul == lines and uc + us == lun and uf == 0
    print(f"   units: lines {ul} of {lines}, layers computed {uc}, skipped {us}, sum {uc + us} of {lun}, failed or problems {uf}; "
          f"layers of s <= 2 also decided by the literal form {ulit}: {'complete' if ok and us == 0 else ('complete except the skipped layers' if ok else 'NOT complete')}")
    allok &= ok
    tot["lines"] += lines; tot["cfg"] += ncfg; tot["t1"] += nt1; tot["ulines"] += ul; tot["ulayers"] += uc; tot["uskipped"] += us; tot["ufailed"] += uf; tot["lit"] += ulit
print("totals:", tot)
print("SUMMARY:", "all checks complete, no failure" if allok and tot["uskipped"] == 0 else ("no failure, some layers skipped" if allok else "INCOMPLETE OR FAILED"))
