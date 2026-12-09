#!/usr/bin/env python3
"""Re-reads the log of run 46616280208 (workflow lindiv_lines.yml): the 12 lines with s >= 9 of p = 5, [10^7, 10^8),
recomputed by audit_p7/h_verify.py from the artifacts of the generating run 46517289087.

usage: parse_lines.py LOG JOBS_JSON WORKFLOW_YML STATS_JSON GEN5_JSON VERIFY_RECORD [CFG_DIR] > lines5.txt
  LOG            output of `gh run view 46616280208 --log`
  JOBS_JSON      output of `gh run view 46616280208 --json jobs`
  WORKFLOW_YML   .github/workflows/lindiv_lines.yml at the commit of the run (git show 187af1d:...)
  STATS_JSON     stats.json (stats.py: the primes with s >= 9, from the definitions)
  GEN5_JSON      gen5.json (parse_gen.py: artifact ids of cert-5-i of the generating run)
  VERIFY_RECORD  lindiv/out5d/verify_lines_s9.txt
  CFG_DIR        optional: a directory with the author's cfg_find.py (the search only).  If given, each full line
                 "ell s f nold nc R | configurations" is rebuilt (view from the log + nold from the definition +
                 the deterministic search) and its SHA-256 is compared with the one printed in the log; the rebuilt
                 lines are written to lines5_rebuilt.txt for the auditor's own checks (check_lines.py).
The auditor's own code (mylib.py) is used for s, f, n0, the congruence of R and the primality proof of R.
The last line is "LINES LOG: OK" only if every check holds.
"""
import sys, re, json, yaml, hashlib, datetime
import mylib as L

log_fn, jobs_fn, yml_fn, stats_fn, gen_fn, rec_fn = sys.argv[1:7]
cfg_dir = sys.argv[7] if len(sys.argv) > 7 else None
GEN_RUN = "46517289087"; COMMIT = "187af1d8837126895806dc5bf6e741401a6aedc2"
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
wf = yaml.safe_load(open(yml_fn))
want_scripts = [st["run"].rstrip("\n").split("\n") for st in wf["jobs"]["verify"]["steps"] if "run" in st]
def echoed(lines):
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
big = {}
for iv in stats["intervals"]:
    for ell, s, f, n0 in iv["big"]:
        big[ell] = (s, f, n0, iv["a"], iv["b"])
gen_art = set(json.load(open(gen_fn))["artifacts"])
record = {}
for ln in open(rec_fn):
    m = re.match(r"ell = (\d+): lines (\d+), layers (\d+), failed or needing another zeta: (\d+)$", ln.strip())
    if m:
        record[int(m.group(1))] = tuple(int(x) for x in m.groups()[1:])
    else:
        problems.append("unreadable line in the record: " + ln.strip())

need(set(meta) == {"plan"} | {f"verify ({e})" for e in big}, f"jobs {sorted(meta)} do not match the 12 primes with s >= 9")
for name, j in meta.items():
    need(j["status"] == "completed" and j["conclusion"] == "success", f"job {name}: {j['conclusion']}")
    for st in j["steps"]:
        need(st["conclusion"] == "success", f"job {name}, step {st['name']}: {st['conclusion']}")

if cfg_dir:
    sys.path.insert(0, cfg_dir)
    import cfg_find                                  # the author's search (not trusted; its output is checked later)
    if hasattr(cfg_find, "SEARCH"):
        cfg_find.SEARCH = 1
rows = []; rebuilt = []
for ell in sorted(big):
    s0, f0, n00, a, b = big[ell]
    name = f"verify ({ell})"
    Lg = jobs.get(name)
    if Lg is None:
        problems.append(f"no log for {name}"); continue
    env = {}
    for x in Lg:
        m = re.match(r"  (P|ELL): (\d+)$", x)
        if m:
            env.setdefault(m.group(1), set()).add(int(m.group(2)))
    need(env == {"P": {5}, "ELL": {ell}}, f"{name}: environment {env}")
    k = [n for n, x in enumerate(Lg) if x.endswith("git log -1 --format=%H")]
    need(len(k) == 1 and Lg[k[0] + 1].strip() == COMMIT, f"{name}: commit")
    ech = [e for e in echoed(Lg) if not e[0].startswith("pip install")]
    need(ech == [w for w in want_scripts if not w[0].startswith("pip install")], f"{name}: script differs from the workflow file at the commit")
    # the download step
    k = [n for n, x in enumerate(Lg) if x.startswith("##[group]Run actions/download-artifact")]
    need(len(k) == 1, f"{name}: download step")
    grp = Lg[k[0]:k[0] + 12] if k else []
    need(f"  run-id: {GEN_RUN}" in grp and "  pattern: cert-5-*" in grp, f"{name}: run-id / pattern of the download")
    need(f"Fetching artifact list for workflow run {GEN_RUN} in repository uekijun46/Weber_class_number" in Lg, f"{name}: artifact list of another run")
    ids = {m.group(1) for m in (re.match(r"Downloading artifact '(\d+)' from", x) for x in Lg) if m}
    need(ids == gen_art and len(ids) == 45, f"{name}: the artifacts downloaded are not the 45 cert-5-i of the generating run")
    need("Total of 45 artifact(s) downloaded" in Lg, f"{name}: number of artifacts")
    sha = [m.group(1) for m in (re.match(rf"([0-9a-f]{{64}})  out/line_{ell}\.txt$", x) for x in Lg) if m]
    view = [x for x in Lg if re.match(rf"{ell} \d+ \d+ \d+ \d+( \d+:\d+)*$", x)]
    hv = [m.groups() for m in (re.match(r"lines checked: (\d+) \(ell from (\d+) to (\d+)\); layers checked: (\d+); method counts \(layers\): \{'gcd': (\d+), 'shift': (\d+)\}; "
                                         r"FAILED layers: (\d+); layers that needed a conjugate zeta: (\d+); .*time (\d+)s$", x) for x in Lg) if m]
    fin = [m.groups() for m in (re.match(rf"ell = {ell}: lines (\d+), layers (\d+), failed or needing another zeta: (\d+)$", x) for x in Lg) if m]
    sel = [x for x in Lg if x == f"p=5 select=lt:{ell + 1} part=None files=['../../out/view.txt']"]
    if not (len(sha) == len(view) == len(hv) == len(fin) == len(sel) == 1):
        problems.append(f"{name}: expected lines not found exactly once ({len(sha)},{len(view)},{len(hv)},{len(fin)},{len(sel)})"); continue
    need(not any(("first failures" in x or "conjugates needed" in x or "does not occur exactly once" in x) and not x.startswith("\x1b[36;1m") for x in Lg), f"{name}: failure text in the log")
    t = view[0].split()
    e2, s, f, nc = (int(x) for x in t[:4]); R = int(t[4])
    exc = [tuple(int(z) for z in w.split(":")) for w in t[5:]]
    need((s, f) == L.s_f(ell) == (s0, f0), f"{name}: s, f")
    nold = L.n0(ell, s)
    need(nold == n00 and 2 * s <= nc <= nold, f"{name}: n0 / nc")
    need(L.needs_thm1prime(ell, s), f"{name}: expected to need Theorem 1'")
    for Rr in [R] + [z[1] for z in exc]:
        need((Rr - 1) % (2 * ell * 5 ** nc) == 0, f"{name}: congruence of R")
        need(L.pocklington(Rr, ell, nc), f"{name}: R not proved prime")
    need(all(1 <= z[0] < nc for z in exc) and len({z[0] for z in exc}) == len(exc), f"{name}: exceptional layers")
    nl, e_lo, e_hi, lay, mg, ms, fl, cj, secs = (int(x) for x in hv[0])
    need(nl == 1 and e_lo == e_hi == ell and lay == nc - 1 and mg == nc - 1 and ms == 0 and fl == 0 and cj == 0, f"{name}: h_verify {hv[0]}")
    need(tuple(int(x) for x in fin[0]) == (1, nc - 1, 0), f"{name}: final line {fin[0]}")
    need(record.get(ell) == (1, nc - 1, 0), f"{name}: out5d/verify_lines_s9.txt has {record.get(ell)}")
    sha_ok = None
    if cfg_dir:
        s2, f2, nold2, nc2, cfgs = cfg_find.configurations(5, ell)
        full = " ".join([str(ell), str(s), str(f), str(nold), str(nc), str(R)] + [f"{x}:{y}" for x, y in exc] + ["|"] + [f"{d}:{r}:{K}" for d, r, K in cfgs])
        sha_ok = hashlib.sha256((full + "\n").encode()).hexdigest() == sha[0]
        need((s2, f2, nold2, nc2) == (s, f, nold, nc), f"{name}: the search gives other parameters {(s2, f2, nold2, nc2)}")
        need(sha_ok, f"{name}: SHA-256 of the rebuilt line differs from the log")
        rebuilt.append(full)
    j = meta[name]
    fm = lambda z: datetime.datetime.strptime(z, "%Y-%m-%dT%H:%M:%SZ")
    rows.append((ell, s, f, nold, nc, R.bit_length(), len(exc), lay, fl + cj, secs, (fm(j["completedAt"]) - fm(j["startedAt"])).total_seconds() / 60, sha[0], sha_ok, a, b))
need(len(rows) == 12, f"{len(rows)} of 12 lines")
print(f"run 46616280208, commit {COMMIT[:7]}; artifacts of run {GEN_RUN} (the 45 ids of cert-5-i in the log of that run)")
print("      ell  s f n0 nc bits(R) exc layers(=nc-1) failed h_verify_s job_min sha256(line, first 12)  rebuilt_line_sha_equal  interval")
for r in rows:
    print(f"{r[0]:9d} {r[1]:2d} {r[2]} {r[3]} {r[4]} {r[5]:5d} {r[6]:3d} {r[7]:6d} {r[8]:6d} {r[9]:8d} {r[10]:7.1f} {r[11][:12]} {r[12]} [{r[13]},{r[14]})")
print(f"sum of the layers: {sum(r[7] for r in rows)}; sum of nc - 1: {sum(r[4] - 1 for r in rows)}; record file lines: {len(record)}")
need(sum(r[7] for r in rows) == 338, "sum of the layers is not 338")
if cfg_dir:
    open("lines5_rebuilt.txt", "w").write("".join(x + "\n" for x in rebuilt))
if problems:
    print("PROBLEMS:")
    for x in problems:
        print("  ", x)
print("LINES LOG: OK" if not problems else "LINES LOG: NOT OK")
