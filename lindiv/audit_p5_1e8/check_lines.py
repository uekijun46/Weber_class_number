#!/usr/bin/env python3
"""The auditor's check of a certificate file  c5_A_B.txt  (lines "ell s f nold nc R [n:R' ...] | d:rho0:K ...").
Only mylib.py (the auditor's implementation) is used.

usage: check_lines.py FILE A B MODE [part:i:m] [s:lo:hi] [maxconj:N] [lit:K] [only:ell,ell,...] [layers:a:b] [noset]
 noset (mode struct): the file is a list of single lines, not an interval; the comparison with the set of primes of
               [A, B) is replaced by: every ell is a prime of [A, B) (own sieve) and occurs once.
 MODE struct : every line: strict decimal format; the set of ell = the odd primes != 5 of [A, B) (own sieve), each once,
               increasing; (s, f) and nold = n0(ell) from the definitions; 2s <= nc <= nold; exactly nold - nc
               configurations and each satisfies conditions 1-4 of Proposition C for n = nc, ..., nold - 1;
               R and every R' = 1 mod 2 ell 5^nc and proved prime (Pocklington); exceptional layers distinct, in [1, nc).
               (part:i:m: the per-line checks only for the lines with index = i mod m; only:ell,...: the per-line
               checks only for these ell; the set comparison always.)
 MODE units  : the gcd condition of Lemma U for every layer 1 <= n < nc of the selected lines (s:lo:hi selects lo <= s <= hi),
               with the zeta of the rule of the certificates and the prime R (or R' for an exceptional layer).
               s <= 2: decided by the component form (equivalent, no discrete logarithm; mylib.unit_test_components),
                       and in addition by the literal form for every K-th selected line (lit:K, default 25);
               s >= 3: literal form (discrete logarithms, gcd in F_ell[X]).
               maxconj:N  skips layers with more than N conjugates (5^min(n,s) > N); they are counted and listed.
               layers:a:b restricts to a <= n < b (counted as skipped otherwise).
 MODE thm1p  : Theorem 1' (non-constancy of V_1(.,.;1)^(5^s) modulo every irreducible factor of Phi_{5^s}) for every
               selected line with ell - 1 <= 5^s (5^s - 1).
Prints one result line starting with RESULT and, if any, the problems.  Exit status 0 iff no problem.
"""
import sys, re, time
from gmpy2 import mpz, powmod
import mylib as L

DEC = re.compile(r"[1-9][0-9]*")

def parse(ln):
    t = ln.rstrip("\n").split(" ")
    if any(not x for x in t) or t.count("|") != 1:
        raise ValueError("format")
    k = t.index("|")
    if k < 6:
        raise ValueError("fields")
    for x in t[:6]:
        if not DEC.fullmatch(x):
            raise ValueError("number")
    ell, s, f, nold, nc, R = (int(x) for x in t[:6])
    exc = []
    for w in t[6:k]:
        m = re.fullmatch(r"([1-9][0-9]*):([1-9][0-9]*)", w)
        if not m:
            raise ValueError("exceptional entry")
        exc.append((int(m.group(1)), int(m.group(2))))
    cfgs = []
    for w in t[k + 1:]:
        m = re.fullmatch(r"([1-9][0-9]*):(0|[1-9][0-9]*):([1-9][0-9]*)", w)
        if not m:
            raise ValueError("configuration")
        cfgs.append(tuple(int(x) for x in m.groups()))
    return ell, s, f, nold, nc, R, exc, cfgs


def main():
    fn, A, B, mode = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    part = (0, 1); srange = (1, 99); maxconj = None; lit = 25; only = None; lay = None; noset = False
    for a in sys.argv[5:]:
        k = a.split(":")
        if k[0] == "noset":
            noset = True
        elif k[0] == "part":
            part = (int(k[1]), int(k[2]))
        elif k[0] == "s":
            srange = (int(k[1]), int(k[2]))
        elif k[0] == "maxconj":
            maxconj = int(k[1])
        elif k[0] == "lit":
            lit = int(k[1])
        elif k[0] == "only":
            only = {int(x) for x in k[1].split(",")}
        elif k[0] == "layers":
            lay = (int(k[1]), int(k[2]))
        else:
            raise SystemExit("argument " + a)
    t0 = time.time()
    problems = []
    lines = []
    for num, ln in enumerate(open(fn)):
        try:
            lines.append(parse(ln))
        except Exception as e:
            problems.append(("unreadable line", num + 1, str(e)))
    if mode == "struct":
        want = [int(q) for q in L.primes_in(A, B) if q not in (2, 5)]
        got = [x[0] for x in lines]
        if noset:
            ws = set(want)
            if len(set(got)) != len(got) or any(g not in ws for g in got):
                problems.append(("an ell is not a prime of the range, or occurs twice",))
        elif got != want:
            problems.append(("the primes of the file are not the primes of the interval, in order", len(got), len(want),
                             sorted(set(want) - set(got))[:5], sorted(set(got) - set(want))[:5]))
        lold = lun = ncfg = nexc = maxnc = bits = nt1 = 0; done = 0
        for idx, (ell, s, f, nold, nc, R, exc, cfgs) in enumerate(lines):
            lold += nold - 1; lun += nc - 1; nexc += len(exc); maxnc = max(maxnc, nc)
            bits = max([bits, R.bit_length()] + [r.bit_length() for _, r in exc])
            if idx % part[1] != part[0] or (only is not None and ell not in only):
                continue
            done += 1
            if (s, f) != L.s_f(ell):
                problems.append(("s, f", ell)); continue
            if nold != L.n0(ell, s) or not 2 * s <= nc <= nold:
                problems.append(("nold or nc", ell)); continue
            nt1 += L.needs_thm1prime(ell, s)
            if len(cfgs) != nold - nc:
                problems.append(("number of configurations", ell)); continue
            for n, (d, rho0, K) in zip(range(nc, nold), cfgs):
                ncfg += 1
                r = L.check_configuration(ell, n, s, d, rho0, K)
                if r is not None:
                    problems.append(("configuration: " + r, ell, n))
            if len({n for n, _ in exc}) != len(exc) or any(not 1 <= n < nc for n, _ in exc):
                problems.append(("exceptional layers", ell))
            for Rr in {R} | {r for _, r in exc}:
                if (Rr - 1) % (2 * ell * 5 ** nc) != 0:
                    problems.append(("congruence of R", ell, Rr))
                elif not L.pocklington(Rr, ell, nc):
                    problems.append(("R not proved prime", ell, Rr))
            if done % 5000 == 0:
                print(f"  ... {done} lines, {time.time() - t0:.0f} s", file=sys.stderr, flush=True)
        print(f"RESULT struct {fn.split('/')[-1]} [{A},{B}) part {part[0]}/{part[1]}: lines {len(lines)}, primes of the interval {len(want)}, per-line checks on {done} lines, "
              f"configurations checked {ncfg}, primes that need Theorem 1' (among the checked lines) {nt1}; whole file: layers below n0 {lold}, layers below nc {lun}, "
              f"exceptional entries {nexc}, max nc {maxnc}, max bits of R {bits}; problems {len(problems)}; time {time.time() - t0:.0f} s")
    elif mode == "units":
        sel = [x for x in lines if srange[0] <= x[1] <= srange[1] and (only is None or x[0] in only)]
        sel = [x for i, x in enumerate(sel) if i % part[1] == part[0]]
        nl = 0; computed = 0; skipped = 0; failed = 0; nlit = 0; skiplist = []; per_s = {}
        for idx, (ell, s, f, nold, nc, R, exc, cfgs) in enumerate(sel):
            nl += 1
            excd = dict(exc)
            literal = s >= 3
            also_lit = (not literal) and lit > 0 and idx % lit == 0
            todo = {}
            sk = []
            for n in range(1, nc):
                if (maxconj is not None and 5 ** min(n, s) > maxconj) or (lay is not None and not lay[0] <= n < lay[1]):
                    sk.append(n); continue
                todo.setdefault(excd.get(n, R), []).append(n)
            if sk:
                skipped += len(sk); skiplist.append((ell, s, len(sk), sk[0], sk[-1]))
            c0 = computed
            for Rr, ns in sorted(todo.items()):
                if (Rr - 1) % (2 * ell * 5 ** nc) != 0:
                    problems.append(("congruence of R", ell, Rr)); failed += len(ns); continue
                z = L.zeta_base(Rr, nc)
                dl = L.Dlog(Rr, ell, sum(5 ** min(n, s) for n in ns)) if (literal or also_lit) else None
                for n in ns:
                    zeta = powmod(z, 5 ** (nc - n - 1), Rr)
                    w = L.unit_values(Rr, ell, s, n, zeta)
                    if literal:
                        ok = L.unit_test_literal(Rr, ell, s, n, w, dl)
                    else:
                        ok = L.unit_test_components(Rr, ell, s, f, n, w)
                        if also_lit:
                            ok2 = L.unit_test_literal(Rr, ell, s, n, w, dl)
                            nlit += 1
                            if ok2 != ok:
                                problems.append(("the two forms disagree", ell, n))
                    computed += 1
                    if not ok:
                        failed += 1
                        problems.append(("gcd condition fails", ell, n, Rr))
                del dl
            a = per_s.setdefault(s, [0, 0, 0])
            a[0] += 1; a[1] += computed - c0; a[2] += len(sk)
            if nl % 2000 == 0 or (s >= 6 and nl % 5 == 0) or s >= 8:
                print(f"  ... {nl}/{len(sel)} lines, {computed} layers, {time.time() - t0:.0f} s (last ell {ell}, s {s})", file=sys.stderr, flush=True)
        print(f"RESULT units {fn.split('/')[-1]} [{A},{B}) s in [{srange[0]},{srange[1]}] part {part[0]}/{part[1]}: lines {nl}, layers computed {computed}, layers skipped {skipped}, "
              f"FAILED layers {failed}, layers also decided by the literal form {nlit}; per s (lines, computed, skipped): {dict(sorted(per_s.items()))}; problems {len(problems)}; time {time.time() - t0:.0f} s")
        if skiplist:
            print("SKIPPED (ell, s, number of layers, first, last):", skiplist)
    elif mode == "thm1p":
        sel = [x for x in lines if L.needs_thm1prime(x[0], x[1]) and srange[0] <= x[1] <= srange[1] and (only is None or x[0] in only)]
        tot = len(sel)
        sel = [x for i, x in enumerate(sel) if i % part[1] == part[0]]
        nok = 0
        for (ell, s, f, nold, nc, R, exc, cfgs) in sel:
            if (s, f) != L.s_f(ell):
                problems.append(("s, f", ell)); continue
            t1 = time.time()
            ok, used = L.thm1prime(ell, s)
            print(f"{ell} s={s} f={f} {'ok' if ok else 'FAIL'} pairs_used={used} ({time.time() - t1:.0f} s)", flush=True)
            if ok:
                nok += 1
            else:
                problems.append(("Theorem 1' not confirmed", ell))
        print(f"RESULT thm1p {fn.split('/')[-1]} [{A},{B}) part {part[0]}/{part[1]}: primes with ell - 1 <= 5^s (5^s - 1) in the file {tot}, tested here {len(sel)}, ok {nok}; "
              f"problems {len(problems)}; time {time.time() - t0:.0f} s")
    else:
        raise SystemExit("mode")
    if problems:
        print("PROBLEMS:", problems[:20])
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
