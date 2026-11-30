"""Task 2d: corrupted files given to `python3 cfg_check.py p 3 X file`; every corruption must be reported
(missing / unexpected / problems > 0, or a crash), unless the corrupted triple is still valid by the auditor's check."""
import sys, subprocess, random, re, os
from propc import check_C
p = int(sys.argv[1]); src = sys.argv[2]; nline = int(sys.argv[3]); rng = random.Random(7)
base = [ln.split() for ln in open(src)][:nline]
X = int(base[-1][0]) + 1
def run(lines, tag):
    fn = f"data/corrupt_{p}_{tag}.txt"
    open(fn, "w").write("".join(" ".join(t) + "\n" for t in lines))
    r = subprocess.run([sys.executable, "../cfg_check.py", str(p), "3", str(X), fn], capture_output=True, text=True)
    os.remove(fn)
    if r.returncode != 0:
        return "CRASH: " + r.stderr.strip().splitlines()[-1][:80], r.returncode
    m = re.search(r"missing (\d+), unexpected (\d+), problems (\d+)", r.stdout)
    det = any(int(x) for x in m.groups())
    extra = r.stdout.strip().splitlines()[-1][:110] if det else ""
    return ("detected " if det else "NOT DETECTED ") + str(m.groups()) + " " + extra, r.returncode
print("clean:", run(base, "clean"))
cand = [k for k, t in enumerate(base) if len(t) > 7 and int(t[0]) > 50]
def mod(tag, f, expect_valid=None):
    k = rng.choice(cand); L = [list(t) for t in base]; info = f(L, k)
    out, rc = run(L, tag)
    print(f"{tag:28s} line ell={base[k][0]:>6s} {str(info):38s} -> {out}  [exit {rc}]")
def cfgparts(t, j): return [int(x) for x in t[5 + j].split(":")]
def setcfg(t, j, d, r, K): t[5 + j] = f"{d}:{r}:{K}"
def still_valid(t, j, d, r, K):
    ell, s, f, no, nc = (int(x) for x in t[:5])
    return check_C(p, ell, nc + j, s, d, r, K) is None
def f_K(L, k):
    d, r, K = cfgparts(L[k], 0); setcfg(L[k], 0, d, r, K - 1); return ("K-1; auditor says valid:", still_valid(L[k], 0, d, r, K - 1))
def f_Kbig(L, k):
    d, r, K = cfgparts(L[k], 1); ell = int(L[k][0]); setcfg(L[k], 1, d, r, ell + 1); return "K=ell+1"
def f_rho(L, k):
    d, r, K = cfgparts(L[k], 0); setcfg(L[k], 0, d, r + 1, K); return ("rho0+1; auditor says valid:", still_valid(L[k], 0, d, r + 1, K))
def f_rhoneg(L, k):
    d, r, K = cfgparts(L[k], 0); setcfg(L[k], 0, d, -1, K); return "rho0=-1"
def f_d(L, k):
    d, r, K = cfgparts(L[k], 0); setcfg(L[k], 0, d + 1, r, K); return ("d+1; auditor says valid:", still_valid(L[k], 0, d + 1, r, K))
def f_dell(L, k):
    d, r, K = cfgparts(L[k], 0); ell = int(L[k][0]); setcfg(L[k], 0, ell, r, K); return ("d=ell")
def f_nc_minus(L, k):
    L[k][4] = str(int(L[k][4]) - 1); return "nc-1, triples unchanged"
def f_nc_minus_dup(L, k):
    L[k][4] = str(int(L[k][4]) - 1); L[k].insert(5, L[k][5])
    d, r, K = cfgparts(L[k], 0); t = L[k]; ell, s, f, no, nc = (int(x) for x in t[:5])
    return ("nc-1, first triple repeated; auditor says valid:", nc >= 2 * s and check_C(p, ell, nc, s, d, r, K) is None)
def f_nc_plus(L, k):
    L[k][4] = str(int(L[k][4]) + 1); return "nc+1, triples unchanged"
def f_shift(L, k):
    t = L[k]; t[5:] = t[6:] + t[5:6]; return "triples rotated"
def f_missing(L, k):
    del L[k]; return "line deleted"
def f_dup(L, k):
    L.append(list(L[k])); return "line duplicated"
def f_s(L, k):
    L[k][1] = str(int(L[k][1]) + 1); return "s+1"
def f_f(L, k):
    L[k][2] = str(int(L[k][2]) * 2); return "f*2"
def f_nold(L, k):
    L[k][3] = str(int(L[k][3]) - 1); del L[k][-1]; return "nold-1, last triple dropped"
def f_nold_plus(L, k):
    L[k][3] = str(int(L[k][3]) + 1); L[k].append(L[k][-1]); return "nold+1, last triple repeated"
def f_comp(L, k):
    q = int(L[k][0]) + 1; L[k][0] = str(q); return f"ell -> ell+1 (composite)"
def f_otherprime(L, k):
    L[k][0] = L[k + 1][0]; return "ell replaced by next prime (dup + missing)"
def f_extra(L, k):
    L.append(["1000003", "1", "1", "21", "21"]); return "extra prime outside [lo,hi), no triples"
def f_empty_claim(L, k):
    t = L[k]; t[4] = t[3]; del t[5:]; return "nc := nold, no triples (weaker claim, legitimate)"
def f_nc_below_2s(L, k):
    kk = next(i for i, t in enumerate(L) if int(t[1]) >= 2); t = L[kk]; s = int(t[1]); nc = int(t[4])
    add = nc - (2 * s - 1); t[4] = str(2 * s - 1); t[5:5] = [t[5] if len(t) > 5 else "1:0:2"] * add; return f"nc := 2s-1 (ell={t[0]})"
for rep in range(2):
    for tag, f in [("wrong K", f_K), ("K > ell", f_Kbig), ("wrong rho0", f_rho), ("rho0 negative", f_rhoneg), ("wrong d", f_d), ("d = ell", f_dell),
                   ("nc-1", f_nc_minus), ("nc-1 + triple", f_nc_minus_dup), ("nc+1", f_nc_plus), ("rotate triples", f_shift),
                   ("missing prime", f_missing), ("duplicate prime", f_dup), ("wrong s", f_s), ("wrong f", f_f), ("nold-1", f_nold), ("nold+1", f_nold_plus),
                   ("composite ell", f_comp), ("replaced prime", f_otherprime), ("extra prime", f_extra), ("nc below 2s", f_nc_below_2s), ("nc := nold", f_empty_claim)]:
        try:
            mod(tag, f)
        except Exception as e:
            print(tag, "test error", repr(e)[:100])
