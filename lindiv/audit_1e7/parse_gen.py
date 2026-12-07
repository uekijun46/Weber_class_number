#!/usr/bin/env python3
"""Independent reading of the job logs of a lindiv.yml run (p = 11, 13), written by the audit of 2026-12-07.

usage: parse_gen.py p LO HI BLOCK log.txt SHA256SUMS
log.txt is the output of `gh run view RUN --log` (lines "job<TAB>step<TAB>timestamp text").
For every job "generate (i)" it reads, from the job's own log:
  - the inputs echoed in the env block of the steps (P, LO, HI, BLOCK, I, DMAX),
  - the sha256sum line of ci/c{p}_{a}_{b}.txt (a = LO + i*BLOCK),
  - the output of check_complete3.py (expected/lines/missing/unexpected/problems, layers certified, PASS),
  - the line of the independent verifier (lines x of y, layers, failed),
  - the number of lines not recomputed,
and checks: a, b from i; check_complete3 PASS with missing = unexpected = problems = 0 and lines = expected;
the verifier saw lines == want, failed 0; want + unverified == lines; the intervals tile [LO, HI);
the SHA-256 equal the file SHA256SUMS.  Totals are printed.  Nothing is taken from the collect job here
(its totals are printed separately for comparison).
"""
import re, sys
from collections import defaultdict

p, LO, HI, BLOCK = (int(x) for x in sys.argv[1:5])
logf, sumf = sys.argv[5], sys.argv[6]
ansi = re.compile(r"\x1b\[[0-9;]*m")
jobs = defaultdict(list)
for raw in open(logf, encoding="utf-8", errors="replace"):
    t = raw.rstrip("\n").split("\t", 2)
    if len(t) < 3:
        continue
    txt = ansi.sub("", t[2])
    txt = re.sub(r"^﻿?\d{4}-\d\d-\d\dT[\d:.]+Z ?", "", txt)
    jobs[t[0]].append(txt)

recorded = {}
for ln in open(sumf):
    h, fn = ln.split()
    recorded[fn] = h

problems = []
rows = []
for name, L in jobs.items():
    m = re.fullmatch(r"generate \((\d+)\)", name)
    if not m:
        continue
    i = int(m.group(1))
    env = {}
    for x in L:
        mm = re.fullmatch(r"\s*(P|LO|HI|BLOCK|I|DMAX): (\S+)", x)
        if mm:
            env.setdefault(mm.group(1), set()).add(mm.group(2))
    a = LO + i * BLOCK; b = min(a + BLOCK, HI)
    for k, v in (("P", p), ("LO", LO), ("HI", HI), ("BLOCK", BLOCK), ("I", i)):
        if env.get(k) != {str(v)}:
            problems.append((i, "env", k, env.get(k)))
    fn = f"c{p}_{a}_{b}.txt"
    shas = [x.split()[0] for x in L if re.fullmatch(r"[0-9a-f]{64}  ci/" + re.escape(fn), x.strip())]
    chk = [x for x in L if x.startswith(f"p={p}: primes expected:")]
    lay = [x for x in L if x.startswith("layers certified:")]
    pas = [x.strip() for x in L if x.strip() in ("PASS", "FAIL")]
    ver = [x for x in L if x.startswith("independent verifier: lines")]
    unv = [x for x in L if x.startswith("lines not recomputed (p^s > dmax):")]
    ok = True
    if len(shas) != 1 or len(chk) != 1 or len(lay) != 1 or pas != ["PASS"] or len(ver) != 1 or len(unv) != 1:
        problems.append((i, "missing or repeated output", len(shas), len(chk), len(lay), pas, len(ver), len(unv)))
        continue
    c = re.match(r"p=\d+: primes expected: (\d+), lines: (\d+), missing: (\d+), unexpected: (\d+), problems: (\d+)", chk[0])
    exp, nl, miss, unexp, prob = (int(c.group(j)) for j in range(1, 6))
    ly = re.match(r"layers certified: (\d+); lines with exceptional layers: (\d+); exceptional entries: (\d+); max bound: (\d+); max digits of R: (\d+)", lay[0])
    nlay, nexcl, nexc, mb, md = (int(ly.group(j)) for j in range(1, 6))
    v = re.match(r"independent verifier: lines (\d+) of (\d+), layers (\d+), failed or needing another zeta: (\d+)", ver[0])
    vl, vw, vlay, vbad = (int(v.group(j)) for j in range(1, 5))
    u = int(unv[0].split(":")[1])
    if not (miss == unexp == prob == 0 and nl == exp):
        problems.append((i, "check_complete3", chk[0]))
    if not (vl == vw and vbad == 0 and vw + u == nl):
        problems.append((i, "verifier", ver[0], u, nl))
    if recorded.get(fn) != shas[0]:
        problems.append((i, "sha256", fn, shas[0], recorded.get(fn)))
    rows.append(dict(i=i, a=a, b=b, primes=nl, layers=nlay, exc=nexc, excl=nexcl, maxb=mb, maxdig=md,
                     vlines=vl, vlayers=vlay, unv=u, sha=shas[0], dmax=env.get("DMAX")))

rows.sort(key=lambda r: r["a"])
pos = LO
for r in rows:
    if r["a"] != pos:
        problems.append(("tiling", pos, r["a"]))
    pos = r["b"]
if pos != HI:
    problems.append(("tiling end", pos, HI))
if set(recorded) != {f"c{p}_{r['a']}_{r['b']}.txt" for r in rows}:
    problems.append(("SHA256SUMS has other files",))
print(f"p={p}: jobs read {len(rows)}; SHA256SUMS entries {len(recorded)}; DMAX values {set(map(frozenset, (r['dmax'] or set() for r in rows)))}")
print(f"primes {sum(r['primes'] for r in rows)}, layers {sum(r['layers'] for r in rows)}, exceptional entries {sum(r['exc'] for r in rows)}, "
      f"max bound {max(r['maxb'] for r in rows)}, max digits of R {max(r['maxdig'] for r in rows)}")
print(f"verifier: lines {sum(r['vlines'] for r in rows)}, layers {sum(r['vlayers'] for r in rows)}; lines not recomputed {sum(r['unv'] for r in rows)}")
print("intervals with unverified lines:", [(r["a"], r["unv"]) for r in rows if r["unv"]])
print("problems:", problems if problems else "none")
print("RESULT", "OK" if not problems and len(rows) == -(-(HI - LO) // BLOCK) else "NOT OK")
