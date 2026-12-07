#!/usr/bin/env python3
"""Independent reading of the job logs of lindiv_lines.yml runs (written by the audit of 2026-12-07).

usage: parse_lines.py p GENRUN SHA256SUMS BIGS  LOG:CONCL [LOG:CONCL ...]
  BIGS     output of bigs.py (lines "ell s f n1"), computed from the definitions
  LOG      output of `gh run view RUN --log [--attempt k | --job J]`
  CONCL    job conclusions: a json file of `gh run view --json jobs`, or a tsv "name<TAB>conclusion"
A job counts as a PASS for the range [a, b) of ell only if all of the following hold in its own log:
  env P = p, ELL, LA = a, LB = b; download step run-id = GENRUN; exactly one line "sha256  c{p}_x_y.txt" with the
  value of SHA256SUMS and ell in [x, y); the certificate line printed (cat out/view.txt) has s, f, n1 of BIGS;
  the h_verify line "lines checked: 1 ... layers checked: L ... FAILED layers: 0; ... conjugate zeta: 0";
  the final line "ell = .., layers [a,b): lines 1, layers L (expected W), failed ...: 0" with L = W = min(b, n1) - a;
  and the conclusion of the job is success.
Then for every ell of BIGS the passed ranges must tile [1, n1) exactly (no gap, no overlap), and the certificate
line must be the same in every job of that ell.  Jobs that did not pass are listed with the reason.
"""
import re, sys, json
from collections import defaultdict

p = int(sys.argv[1]); genrun = sys.argv[2]
recorded = {}
for ln in open(sys.argv[3]):
    h, fn = ln.split(); recorded[fn] = h
bigs = {}
for ln in open(sys.argv[4]):
    if ln.startswith("#") or not ln.strip():
        continue
    e, s, f, n1 = (int(x) for x in ln.split()); bigs[e] = (s, f, n1)
ansi = re.compile(r"\x1b\[[0-9;]*m")

passed = defaultdict(list)     # ell -> [(a, b, source)]
certline = defaultdict(set)
notpass = []
njobs = 0
for arg in sys.argv[5:]:
    logf, conf = arg.split(":")
    concl = {}
    if conf.endswith(".json"):
        for j in json.load(open(conf))["jobs"]:
            concl[j["name"]] = j["conclusion"]
    else:
        for ln in open(conf):
            t = ln.rstrip("\n").split("\t"); concl[t[0]] = t[1]
    jobs = defaultdict(list)
    for raw in open(logf, encoding="utf-8", errors="replace"):
        t = raw.rstrip("\n").split("\t", 2)
        if len(t) < 3:
            continue
        txt = re.sub(r"^﻿?\d{4}-\d\d-\d\dT[\d:.]+Z ?", "", ansi.sub("", t[2]))
        jobs[t[0]].append(txt)
    for name, L in jobs.items():
        if not name.startswith("verify ("):
            continue
        njobs += 1
        env = defaultdict(set)
        for x in L:
            m = re.fullmatch(r"\s*(P|ELL|LA|LB|run-id): (\S+)", x)
            if m:
                env[m.group(1)].add(m.group(2))
        why = []
        try:
            ell = int(next(iter(env["ELL"]))); a = int(next(iter(env["LA"]))); b = int(next(iter(env["LB"])))
        except StopIteration:
            rl = any("rate limit" in x.lower() for x in L); se = any("Server Error" in x for x in L)
            notpass.append((logf.split("/")[-1], name, ["no-env (step with the env block not reached)"],
                            "API rate limit in log" if rl else "", "Server Error in log" if se else "")); continue
        if env["P"] != {str(p)} or len(env["ELL"]) != 1 or len(env["LA"]) != 1 or len(env["LB"]) != 1:
            why.append("env")
        if env["run-id"] != {genrun}:
            why.append(f"run-id {env['run-id']}")
        if ell not in bigs:
            why.append("ell not a big line"); notpass.append((logf.split("/")[-1], name, why, "", "")); continue
        s, f, n1 = bigs[ell]
        shas = [x.split() for x in L if re.fullmatch(rf"[0-9a-f]{{64}}  c{p}_\d+_\d+\.txt", x.strip())]
        if len(shas) != 1:
            why.append(f"file sha lines {len(shas)}")
        else:
            h, fn = shas[0]
            x0, y0 = (int(v) for v in fn[:-4].split("_")[1:])
            if recorded.get(fn) != h or not (x0 <= ell < y0):
                why.append("file sha differs or wrong file")
        cl = [x.strip() for x in L if re.fullmatch(rf"\s*{ell} \d+ \d+ \d+ \d+( \d+:\d+)*\s*", x)]
        if len(cl) != 1:
            why.append(f"certificate lines {len(cl)}")
        else:
            t = cl[0].split()
            if (int(t[1]), int(t[2]), int(t[3])) != (s, f, n1):
                why.append("s, f, n1 of the line differ from the definitions")
            certline[ell].add(cl[0])
        hv = [x for x in L if x.startswith("lines checked:")]
        want = min(b, n1) - a
        if len(hv) != 1:
            why.append(f"h_verify lines {len(hv)}")
        else:
            m = re.search(r"lines checked: (\d+) \(ell from (\d+) to (\d+)\); layers checked: (\d+);.*FAILED layers: (\d+); layers that needed a conjugate zeta: (\d+);", hv[0])
            if not m or (int(m.group(1)), int(m.group(2)), int(m.group(3)), int(m.group(4)), int(m.group(5)), int(m.group(6))) != (1, ell, ell, want, 0, 0):
                why.append("h_verify result: " + hv[0][:200])
        fin = [x for x in L if x.startswith(f"ell = {ell}, layers [")]
        exp_fin = f"ell = {ell}, layers [{a},{b}): lines 1, layers {want} (expected {want}), failed or needing another zeta: 0"
        if fin != [exp_fin]:
            why.append(f"final line {fin}")
        if concl.get(name) != "success":
            why.append(f"conclusion {concl.get(name)}")
        if not (1 <= a < b):
            why.append("range")
        if why:
            rl = any("rate limit" in x.lower() for x in L); se = any("Server Error" in x for x in L)
            notpass.append((logf.split("/")[-1], name, why, "API rate limit in log" if rl else "", "Server Error in log" if se else ""))
        else:
            passed[ell].append((a, b, logf.split("/")[-1]))

print(f"p={p}: verify jobs read {njobs}; passed {sum(len(v) for v in passed.values())}; not passed {len(notpass)}")
reasons = defaultdict(int)
for x in notpass:
    reasons[(tuple(w.split(" ")[0] for w in x[2]) if isinstance(x[2], list) else x[2], x[3], x[4])] += 1
print("jobs not passed, by reason:", dict(reasons))
ok = True
tot = 0
for ell in sorted(bigs):
    s, f, n1 = bigs[ell]
    rs = sorted(passed.get(ell, []))
    pos = 1; gaps = []
    for a, b, src in rs:
        if a != pos:
            gaps.append((pos, a))
        pos = max(pos, min(b, n1))
    if pos != n1:
        gaps.append((pos, n1))
    lay = sum(min(b, n1) - a for a, b, _ in rs)
    tot += lay
    good = not gaps and lay == n1 - 1 and len(certline[ell]) == 1
    ok &= good
    srcs = defaultdict(int)
    for _, _, src in rs:
        srcs[src] += 1
    print(f"ell={ell} s={s} f={f} n1={n1}: ranges {len(rs)} {dict(srcs)}, layers {lay} (want {n1 - 1}), "
          f"gaps/overlaps {gaps}, distinct certificate lines {len(certline[ell])} {'OK' if good else 'NOT OK'}")
print(f"total layers rechecked {tot}; RESULT {'OK' if ok else 'NOT OK'}")
