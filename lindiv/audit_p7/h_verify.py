#!/usr/bin/env python3
"""Phase 2: the certificate condition, recomputed by the audit-side implementation (cert.py).

usage: h_verify.py p SELECT file... 
  SELECT = lt:B          all lines with ell < B
           s3:B[:LO]     all lines with s >= 3 and LO <= ell < B
           rand:K:SEED[:LO[:EXB]]  (lines with s >= 3 and ell < EXB are excluded from the pool)  K lines, stratified over the rank of ell among the lines with ell >= LO (one random
                         line in each of K consecutive blocks) -- "spread over the whole range"
  optional trailing arguments:  part:i:m  (process only lines whose index in the selection is i mod m)
                                both      (also run the second method on every layer and compare)
                                layers:a:b (check only the layers a <= n < b; added by the author on 2026-12-07,
                                           for splitting a line with very many conjugates into several jobs)
Method per line:
  literal gcd condition of Lemma U (discrete logs: full table if ell <= 400000, else BSGS) when s >= 3 or
  ell <= 400000;  otherwise the shift form (equivalent to the gcd condition, see cert.py).
The zeta rule of the generator is used; if a layer fails with it, the conjugates zeta^(g^a), 0 < a < p^(n-r),
are tried (finding B1 of docs/audit_lindiv.md) and the layer is reported.
"""
import sys, random, time
from gmpy2 import mpz, powmod
import cert

args = sys.argv[1:]
p = int(args[0]); sel = args[1]
rest = args[2:]
part = None; both = False; lay = None
files = []
for a in rest:
    if a.startswith("part:"):
        _, i, m = a.split(":"); part = (int(i), int(m))
    elif a == "both":
        both = True
    elif a.startswith("layers:"):
        _, a0, a1 = a.split(":"); lay = (int(a0), int(a1))
    else:
        files.append(a)
lines = []
for fn in files:
    for ln in open(fn):
        if ln.strip() and not ln.startswith("FAIL"):
            lines.append(cert.parse(ln))
lines.sort()
kind = sel.split(":")
if kind[0] == "lt":
    chosen = [L for L in lines if L[0] < int(kind[1])]
elif kind[0] == "s3":
    chosen = [L for L in lines if L[1] >= 3 and (int(kind[2]) if len(kind) > 2 else 0) <= L[0] < int(kind[1])]
else:
    K, seed = int(kind[1]), int(kind[2])
    lo = int(kind[3]) if len(kind) > 3 else 0
    exb = int(kind[4]) if len(kind) > 4 else 0      # exclude lines with s >= 3 and ell < exb (checked separately)
    pool = [L for L in lines if L[0] >= lo and not (L[1] >= 3 and L[0] < exb)]
    rng = random.Random(seed)
    chosen = []
    for b in range(K):
        a0 = b * len(pool) // K; a1 = (b + 1) * len(pool) // K
        if a1 > a0:
            chosen.append(pool[rng.randrange(a0, a1)])
if part:
    chosen = [L for i, L in enumerate(chosen) if i % part[1] == part[0]]

t0 = time.time()
nl = 0; nlay = 0; fail_layers = []; conj_needed = []; meth = {"gcd": 0, "shift": 0}; worst_k = 0; disagree = 0
kzero_fail = 0
for (ell, s, f, top, R, exc) in chosen:
    nl += 1
    use_gcd = s >= 3 or ell <= 400000
    for Rr in sorted(set([R] + list(exc.values()))):
        ns = [n for n in range(1, top) if exc.get(n, R) == Rr and (lay is None or lay[0] <= n < lay[1])]
        if not ns:
            continue
        if (Rr - 1) % (2 * ell * p ** top):
            fail_layers.append((ell, "R congruence")); continue
        z = cert.zeta_base(p, Rr, top)
        dl = cert.Dlog(Rr, ell, expected=sum(p ** min(n, s) for n in ns)) if (use_gcd or both) else None
        for n in ns:
            nlay += 1
            zeta = powmod(z, p ** (top - n - 1), Rr)
            r = min(n, s)
            ok = False
            for a in range(p ** (n - r)):
                zz = zeta if a == 0 else powmod(zeta, pow(p + 1, a, p ** (n + 1)), Rr)
                w = cert.eta_w(p, Rr, ell, s, n, zz)
                if use_gcd:
                    ok, _ = cert.test_gcd(p, Rr, ell, s, n, w, dl)
                    if both and s <= 2:
                        ok2, kk = cert.test_shift(p, Rr, ell, s, n, w)
                        disagree += (ok2 != ok)
                else:
                    ok, kk = cert.test_shift(p, Rr, ell, s, n, w)
                    if ok:
                        worst_k = max(worst_k, kk)
                        kzero_fail += (kk > 0)
                    if both:
                        ok2, _ = cert.test_gcd(p, Rr, ell, s, n, w, dl)
                        disagree += (ok2 != ok)
                if ok:
                    if a:
                        conj_needed.append((ell, n, a))
                    break
                if a >= 50:
                    break
            meth["gcd" if use_gcd else "shift"] += 1
            if not ok:
                fail_layers.append((ell, n, Rr))
    if nl % 200 == 0:
        print(f"  ... {nl}/{len(chosen)} lines, {nlay} layers, {time.time()-t0:.0f}s", file=sys.stderr, flush=True)
print(f"p={p} select={sel} part={part} files={files}")
print(f"lines checked: {nl} (ell from {chosen[0][0] if chosen else '-'} to {chosen[-1][0] if chosen else '-'}); layers checked: {nlay}; "
      f"method counts (layers): {meth}; FAILED layers: {len(fail_layers)}; layers that needed a conjugate zeta: {len(conj_needed)}; "
      f"shift form: layers where k=0 failed: {kzero_fail}, largest k: {worst_k}; "
      f"disagreements between the two methods: {disagree if both else 'n/a'}; time {time.time()-t0:.0f}s")
if fail_layers:
    print(" first failures:", fail_layers[:10])
if conj_needed:
    print(" conjugates needed:", conj_needed[:10])
