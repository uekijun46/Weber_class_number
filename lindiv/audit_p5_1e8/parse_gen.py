#!/usr/bin/env python3
"""Re-reads the log of the generating run 46517289087 (workflow lindiv.yml, p = 5, [10^7, 10^8), 45 jobs).

usage: parse_gen.py LOG JOBS_JSON WORKFLOW_YML STATS_JSON SHA256_FILE > gen5.txt
  LOG           output of `gh run view 46517289087 --log`
  JOBS_JSON     output of `gh run view 46517289087 --json jobs`
  WORKFLOW_YML  .github/workflows/lindiv.yml at the commit of the run (git show 72506db:...)
  STATS_JSON    stats.json (auditor's counts from the definitions, stats.py)
  SHA256_FILE   lindiv/out5d/sha256.txt
Everything is taken from the text of the log; nothing of the repository is imported.
The last line is "GEN LOG: OK" only if every check below holds.
"""
import sys, re, json, yaml

log_fn, jobs_fn, yml_fn, stats_fn, sha_fn = sys.argv[1:6]
RUN = "46517289087"; COMMIT = "72506dbc021eb6c0c66feeca2d541593c81c5468"
P, LO, HI, BLOCK, DMAX = 5, 10 ** 7, 10 ** 8, 2 * 10 ** 6, 400000
CLAIM = dict(primes=5096876, layers_old=123487386, layers_units=50299544, configurations=73187842, exceptional=18,
             max_nc=31, max_bits=102, thm1prime=1596, verifier_lines=5096864, verifier_layers=50299206, unverified=12)

problems = []
def need(cond, msg):
    if not cond:
        problems.append(msg)

jobs = {}
for ln in open(log_fn, encoding="utf-8", errors="replace"):
    t = ln.rstrip("\n").split("\t", 2)
    if len(t) < 3:
        continue
    text = t[2].lstrip("﻿")
    m = re.match(r"\d{4}-\d\d-\d\dT[\d:.]+Z ?(.*)$", text)
    jobs.setdefault(t[0], []).append(m.group(1) if m else text)

meta = {j["name"]: j for j in json.load(open(jobs_fn))["jobs"]}
need(len(meta) == 47, f"jobs in the JSON: {len(meta)} (expected 47)")
for name, j in meta.items():
    need(j["status"] == "completed" and j["conclusion"] == "success", f"job {name}: {j['status']}/{j['conclusion']}")
    for st in j["steps"]:
        need(st["conclusion"] == "success", f"job {name}, step {st['name']}: {st['conclusion']}")

# the scripts of the workflow at the commit, to compare with the scripts echoed in the log
wf = yaml.safe_load(open(yml_fn))
def scripts(jobname):
    out = []
    for st in wf["jobs"][jobname]["steps"]:
        if "run" in st:
            out.append([x for x in st["run"].rstrip("\n").split("\n")])
    return out
def echoed(lines):
    """the scripts as echoed by the runner: groups '##[group]Run <first line>' followed by cyan lines"""
    out = []; cur = None
    for x in lines:
        m = re.match(r"\x1b\[36;1m(.*)\x1b\[0m$", x)
        if x.startswith("##[group]Run "):
            cur = []; out.append(cur)
        elif m and cur is not None:
            cur.append(m.group(1))
        elif cur is not None and not m:
            cur = None
    return [c for c in out if c]

stats = json.load(open(stats_fn))
ivs = {iv["a"]: iv for iv in stats["intervals"]}
recorded = {}
for ln in open(sha_fn):
    h, fn = ln.split()
    recorded[fn] = h
need(len(recorded) == 45, "sha256.txt does not have 45 lines")

rows = []
want_scripts = scripts("generate")
for i in range(45):
    name = f"generate ({i})"
    L = jobs.get(name)
    if L is None:
        problems.append(f"no log for {name}"); continue
    a = LO + i * BLOCK; b = min(a + BLOCK, HI)
    env = {}
    for x in L:
        m = re.match(r"  (P|LO|HI|BLOCK|I|A|B|DMAX): (\d+)$", x)
        if m:
            env.setdefault(m.group(1), set()).add(int(m.group(2)))
    need(env == {"P": {P}, "LO": {LO}, "HI": {HI}, "BLOCK": {BLOCK}, "I": {i}, "A": {a}, "B": {b}, "DMAX": {DMAX}}, f"{name}: environment {env}")
    k = [n for n, x in enumerate(L) if x.endswith("git log -1 --format=%H")]
    need(len(k) == 1 and L[k[0] + 1].strip() == COMMIT, f"{name}: commit")
    ech = echoed(L)
    need(ech == want_scripts, f"{name}: the scripts echoed in the log differ from the workflow file at the commit")
    need(any("Successfully set up CPython (3.12." in x for x in L), f"{name}: python version")
    inst = [x for x in L if x.startswith("Successfully installed")]
    need(len(inst) == 1 and "python-flint-0.9.0" in inst[0] and "gmpy2-2.3.2" in inst[0] and "sympy-1.14.0" in inst[0], f"{name}: packages")
    sha = [m.groups() for m in (re.match(r"([0-9a-f]{64})  ci/(c5_\d+_\d+\.txt)$", x) for x in L) if m]
    fn = f"c5_{a}_{b}.txt"
    need(len(sha) == 1 and sha[0][1] == fn, f"{name}: sha256 line {sha}")
    sha_ok = len(sha) == 1 and recorded.get(fn) == sha[0][0]
    need(sha_ok, f"{name}: sha256 differs from out5d/sha256.txt")
    t1 = [int(m.group(1)) for m in (re.match(r"Theorem 1': (\d+) primes, both implementations agree, all ok$", x) for x in L) if m]
    c1 = [m.groups() for m in (re.match(r"p=5, \[(\d+),(\d+)\): primes expected (\d+), lines (\d+), missing (\d+), unexpected (\d+), problems (\d+)$", x) for x in L) if m]
    c2 = [m.groups() for m in (re.match(r"layers below the old bound (\d+); layers with a unit certificate \(n < n_c\) (\d+); configurations checked (\d+); "
                                         r"exceptional entries (\d+); max n_c (\d+); max bits of R (\d+); primes that need Theorem 1' (\d+)( \(all confirmed in the files of --small\))?$", x) for x in L) if m]
    npass = sum(1 for x in L if x == "PASS"); nfail = sum(1 for x in L if x.strip() in ("FAIL", "RUN FAILED") or x.startswith("problems:") or x.startswith("first missing"))
    v = [m.groups() for m in (re.match(r"independent verifier: lines (\d+) of (\d+), layers (\d+), failed or needing another zeta: (\d+)$", x) for x in L) if m]
    un = [int(m.group(1)) for m in (re.match(r"lines not recomputed \(p\^s > dmax\): (\d+)$", x) for x in L) if m]
    art = [m.group(1) for m in (re.match(rf"Artifact cert-5-{i}\.zip successfully finalized\. Artifact ID (\d+)$", x) for x in L) if m]
    if not (len(t1) == len(c1) == len(c2) == len(v) == len(un) == 1 and npass == 1 and nfail == 0 and len(art) == 1):
        problems.append(f"{name}: expected lines not found exactly once ({len(t1)},{len(c1)},{len(c2)},{len(v)},{len(un)},{npass},{nfail},{len(art)})")
        continue
    ca, cb, exp, lines, missing, unexp, prob = (int(z) for z in c1[0])
    lold, lun, ncfg, nexc, maxnc, bits, nsm = (int(z) for z in c2[0][:7])
    vl, vw, vlay, vbad = (int(z) for z in v[0])
    st = ivs[a]
    need((ca, cb) == (a, b), f"{name}: interval of cert_check")
    need(exp == lines == st["primes"] and missing == unexp == prob == 0, f"{name}: primes {exp}/{lines}, auditor {st['primes']}; missing {missing}, unexpected {unexp}, problems {prob}")
    need(lold == st["layers_old"], f"{name}: layers below the old bound {lold}, auditor {st['layers_old']}")
    need(lold == lun + ncfg, f"{name}: layers_old != units + configurations")
    need(nsm == st["thm1prime"] == t1[0] and (nsm == 0 or c2[0][7] is not None), f"{name}: Theorem 1' {nsm}, {t1[0]}, auditor {st['thm1prime']}")
    need(un[0] == len(st["big"]), f"{name}: lines not recomputed {un[0]}, auditor's count of s >= 9: {len(st['big'])}")
    need(vl == vw and vl + un[0] == lines and vbad == 0, f"{name}: verifier lines {vl} of {vw}, not recomputed {un[0]}, lines {lines}, failed {vbad}")
    rows.append(dict(i=i, a=a, b=b, primes=lines, layers_old=lold, layers_units=lun, configurations=ncfg, exceptional=nexc, max_nc=maxnc, max_bits=bits,
                     thm1prime=nsm, verifier_lines=vl, verifier_layers=vlay, unverified=un[0], sha=sha[0][0], sha_ok=sha_ok, artifact=art[0],
                     minutes=None))
# tiling
pos = LO
for r in sorted(rows, key=lambda r: r["a"]):
    need(r["a"] == pos, f"gap or overlap at {pos}")
    pos = r["b"]
need(pos == HI and len(rows) == 45, f"the intervals end at {pos}; {len(rows)} intervals")

tot = {k: sum(r[k] for r in rows) for k in ("primes", "layers_old", "layers_units", "configurations", "exceptional", "thm1prime", "verifier_lines", "verifier_layers", "unverified")}
tot["max_nc"] = max(r["max_nc"] for r in rows); tot["max_bits"] = max(r["max_bits"] for r in rows)
for k, vv in CLAIM.items():
    need(tot[k] == vv, f"total {k}: log {tot[k]}, README {vv}")
need(tot["primes"] == stats["total"]["primes"] and tot["layers_old"] == stats["total"]["layers_old"] and tot["thm1prime"] == stats["total"]["thm1prime"], "totals differ from the auditor's counts")

# the collect job
C = jobs.get("collect", [])
want = (f"p=5, [{LO},{HI}): intervals 45, primes {tot['primes']}, layers below the old bound {tot['layers_old']}, layers with a unit certificate {tot['layers_units']}, "
        f"configurations {tot['configurations']}, exceptional entries {tot['exceptional']}, max n_c {tot['max_nc']}, max bits of R {tot['max_bits']}, primes that need Theorem 1' {tot['thm1prime']}")
need(want in C, "collect: the line of totals is not the sum of the jobs")
k = C.index(want) if want in C else None
tail = C[k + 1:k + 5] if k is not None else []
need(tail == ["PASS", "lines whose unit condition was not recomputed by the independent verifier: 12", "result of the jobs: success", "RUN PASSED"], f"collect: {tail}")
need(echoed(C) == scripts("collect"), "collect: script differs from the workflow file")
need("Total of 45 artifact(s) downloaded" in C, "collect: number of summaries downloaded")

# durations from the JSON
import datetime
def secs(j):
    f = lambda z: datetime.datetime.strptime(z, "%Y-%m-%dT%H:%M:%SZ")
    return (f(j["completedAt"]) - f(j["startedAt"])).total_seconds()
for r in rows:
    r["minutes"] = secs(meta[f"generate ({r['i']})"]) / 60
allsec = sum(secs(j) for j in meta.values())
first = min(j["startedAt"] for j in meta.values()); last = max(j["completedAt"] for j in meta.values())

print(f"run {RUN}, commit {COMMIT}: {len(meta)} jobs in the JSON, all success: {all(j['conclusion'] == 'success' for j in meta.values())}")
print("  i        a         b  primes layers_old layers_units  configs exc maxnc bits thm1' verifier_lines verifier_layers not_recomputed minutes sha256(first 12) = out5d")
for r in rows:
    print(f"{r['i']:3d} {r['a']:9d} {r['b']:9d} {r['primes']:7d} {r['layers_old']:9d} {r['layers_units']:9d} {r['configurations']:9d} {r['exceptional']:3d} {r['max_nc']:4d} {r['max_bits']:4d} "
          f"{r['thm1prime']:4d} {r['verifier_lines']:9d} {r['verifier_layers']:9d} {r['unverified']:3d} {r['minutes']:7.1f} {r['sha'][:12]} {r['sha_ok']}")
print("totals:", tot)
print("README :", CLAIM)
print(f"auditor's counts from the definitions (stats.py): primes {stats['total']['primes']}, layers below the old bound {stats['total']['layers_old']}, Theorem 1' {stats['total']['thm1prime']}")
print(f"time: first job started {first}, last job completed {last}; sum of the job durations {allsec/3600:.2f} h; longest job {max(r['minutes'] for r in rows):.1f} min "
      f"(interval {max(rows, key=lambda r: r['minutes'])['a']})")
print("artifact ids of cert-5-i:", " ".join(r["artifact"] for r in rows))
json.dump({"artifacts": [r["artifact"] for r in rows], "rows": rows}, open("gen5.json", "w"))
if problems:
    print("PROBLEMS:")
    for x in problems:
        print("  ", x)
print("GEN LOG: OK" if not problems else "GEN LOG: NOT OK")
