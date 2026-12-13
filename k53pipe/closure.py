#!/usr/bin/env python3
# Closed core of real relation data (search side; nothing here is a proof).
#   python3 closure.py FILES.pkl ... [--LP x] [--NLP k] [--Y 1e6] [--cov 1e6] [--peel] [--out CORE.npy]
# 1. optional restriction to relations with <= NLP large primes, all < LP (as analyze.py);
# 2. the large-prime 2-core (rows whose large primes all occur >= 2 times among the kept rows, iterated) -- a superset of
#    the core below, so only these rows are factored over the split primes < Y (numpy residues, k53fast.FBDivisors);
# 3. the 2-core with respect to all primes != p (iterated singleton removal; span.py step (a) applied to the data), and the
#    set S of span_export.py / fexport.py (singletons and "pairs" removed; no ideal check here);
# 4. coverage of the split primes < cov, excess (rows - primes); with --peel also the analyze.py "peeling" count.
import sys, time
import numpy as np
sys.path.insert(0, __file__.rsplit("/", 1)[0] if "/" in __file__ else ".")
from k53fast import load, lps, split_primes, lp_labels, strip_p_lp, FBDivisors, factor_fb, core_singleton, core_smax

def main():
    args = sys.argv[1:]; opt = {}
    for k in ["--LP", "--NLP", "--Y", "--cov", "--p", "--out"]:
        if k in args: i = args.index(k); opt[k] = args[i + 1]; del args[i:i + 2]
    peel = "--peel" in args
    if peel: args.remove("--peel")
    p = int(opt.get("--p", 53)); Y = int(float(opt.get("--Y", 1e6))); COV = int(float(opt.get("--cov", 1e6)))
    T0 = time.time(); log = lambda s: print("[%6.1f s] %s" % (time.time() - T0, s), flush=True)
    import glob
    files = [f for a in args for f in (sorted(glob.glob(a)) or [a])]
    rels = load(files); log("read %d relations from %d files" % (len(rels), len(files)))
    if "--LP" in opt or "--NLP" in opt:
        LP = float(opt.get("--LP", "inf")); NLP = int(opt.get("--NLP", 99))
        rels = [r for r in rels if len(lps(r[3])) <= NLP and all(q < LP for q in lps(r[3]))]
        log("restricted to <= %d large primes < %s: %d relations" % (NLP, opt.get("--LP", "inf"), len(rels)))
    nlp = np.bincount([len(lps(r[3])) for r in rels], minlength=4) if rels else []
    log("by number of large primes: %s" % (list(nlp),))
    lab = [lp_labels(r, p) for r in rels]
    ndiv = sum(len(lps(r[3])) for r in rels) - sum(len(l) for l in lab)
    if ndiv: log("WARNING: %d large primes do not divide |N| (ignored as labels)" % ndiv)
    a = core_singleton(lab); idx = np.nonzero(a)[0]
    nl = len(set(q for i in idx for q in lab[i]))
    log("large-prime 2-core: %d rows, %d large primes" % (len(idx), nl))
    fb = split_primes(p, Y); fbd = FBDivisors(fb); ncov = sum(1 for q in fb if q < COV)
    stripped = [strip_p_lp(rels[i][2], rels[i][3], p) for i in idx]
    facs = factor_fb([y for y, f in stripped], fbd)
    keep = [t for t, f in enumerate(facs) if f is not None]
    if len(keep) < len(idx): log("WARNING: %d rows do not factor over p, the large primes and the split primes < %d" % (len(idx) - len(keep), Y))
    sets = [sorted(set(q for q in list(stripped[t][1]) + list(facs[t]) if q != p)) for t in keep]
    log("factored %d rows" % len(sets))
    def report(name, mask):
        cols = set(q for s, m in zip(sets, mask) if m for q in s)
        nr = int(mask.sum()); nc = len(cols)
        cov = sum(1 for q in cols if q < COV)
        log("%s: rows %d, primes %d (excess %d), large primes %d, split primes < %g covered %d of %d%s"
            % (name, nr, nc, nr - nc, sum(1 for q in cols if q >= Y), COV, cov, ncov, "  ALL" if cov == ncov else ""))
        return cols
    c1 = report("2-core (all primes)", core_singleton(sets))
    S = core_smax(sets); cS = report("S (singletons and pairs removed, as span_export)", S)
    if "--out" in opt:
        np.save(opt["--out"], np.array([idx[keep[t]] for t in np.nonzero(S)[0]], dtype=np.int64))
        log("indices (into the loaded relation list) of S written to %s" % opt["--out"])
    if peel:
        # analyze.py's peeling, on all factored rows: a row with exactly one prime outside the set adds that prime
        allsets = sets; T = set(cS); ch = True
        while ch:
            ch = False
            for s in allsets:
                out = [q for q in s if q not in T]
                if len(out) == 1: T.add(out[0]); ch = True
        log("with peeling (rows of the large-prime 2-core only): split primes < %g covered %d of %d" % (COV, sum(1 for q in T if q < COV), ncov))

if __name__ == "__main__": main()
