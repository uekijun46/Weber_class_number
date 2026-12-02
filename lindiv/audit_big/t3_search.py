#!/usr/bin/env python3
"""Audit: the search of version 2 (cfg_find.test_exact, cfg_find.find_sparse; author, under test), p = 7.

Referees:  my_check   conditions 1-4 of Proposition C from README_cauchy.md sections 0, 2, 3, written for this audit
           brute_np   the same with the rows found by running over ALL i in [0, ell) for the 12 kinds (numpy; no
                      congruence is solved); only when 7^N is small enough for int64
           B.check    audit_cert_p7/b_propc.py (earlier audit)
           check_cfg  cfg_check.py (the author's checker, the one cert_check.py uses)
usage: t3_search.py d1 file...       every configuration with d = 1 of the files: my_check, check_cfg, test_exact;
                                     and whether cfg_find.find with SEARCH = 1 gives it (if not: it comes from find_sparse)
       t3_search.py sparse file...   find_sparse called directly for the lines with s >= 3, every n in [2s, nold) with 7^u > ell
       t3_search.py diff file...     test_exact against the referees on candidates (d, rho0), most of them rejected
       t3_search.py brute file...    brute_np on configurations of the files and on modified ones
"""
import sys, time, random
from itertools import combinations
import numpy as np
sys.path.insert(0, ".."); sys.path.insert(0, "../audit_cert_p7")
import cfg_find                         # under test
from cfg_check import check_cfg         # author's checker
import b_propc as B                     # earlier audit

P = 7
rng = random.Random(1123581321)


def setup(ell, n, s):
    """kinds of section 2: list of (eta, b0, d-independent data, o) for the 12 pairs (eta, A)"""
    M = P ** (n + 1); N = n + 1 - s; u = N - s
    pN = P ** N; pu = P ** u; ps = P ** s
    w = pow(3, P ** n, M)
    E = [1, w, w * w % M]
    if pow(w, 6, M) != 1 or pow(w, 3, M) == 1 or pow(w, 2, M) == 1 or len({min(e, M - e) for e in E}) != 3:
        raise RuntimeError("E")
    kinds = []
    for eta in E:
        b0 = next(b for b in ([pow(eta, -1, ps)]) if 0 < b < ps and eta * b % ps == 1)
        kappa = ((eta * b0 - 1) // ps) % pN
        rest = [x for x in E if x != eta]
        for size in range(len(rest) + 1):
            for A in combinations(rest, size):
                kinds.append((eta, b0, (kappa + ell * sum(A)) % pN, len(A)))
    if len(kinds) != 12:
        raise RuntimeError("kinds")
    return pN, pu, ps, u, kinds


def centered(x, m):
    x %= m
    return x - m if 2 * x > m else x


def my_check(ell, n, s, d, rho0, K):
    """None if (d, rho0, K) satisfies conditions 1-4 of Proposition C for (ell, n), otherwise the first condition that fails"""
    if n < 2 * s:
        return "n < 2s"
    pN, pu, ps, u, kinds = setup(ell, n, s)
    # 1
    if not (1 <= K <= ell) or d % ell == 0:
        return "1"
    if min(rho0, rho0 + (K - 1) * d) < 0 or max(rho0, rho0 + (K - 1) * d) >= pu:
        return "1 rows"
    cols = []                                        # (y) of every column
    for eta, b0, o, sizeA in kinds:
        de = centered(pow(eta, -1, pN) * d, pN)
        if (eta * de - d) % pN or 2 * abs(de) > pN:
            raise RuntimeError("d_eta")
        inv_u = pow(eta, -1, pu)

        def terms(rho):
            out = set()
            i = (rho - o) * inv_u % pu
            while i < ell:
                e = (o + eta * i) % pN
                if e % pu != rho:
                    raise RuntimeError("row")
                out.add((i, (e // pu) % ps))
                i += pu
            return out
        base = terms(rho0)
        for t in range(1, K):
            if terms(rho0 + t * d) != {(i + t * de, m) for (i, m) in base}:
                return "2"
        if base:
            if de % ell == 0:
                return "2 ell | d_eta"
            inv = pow(ps * de, -1, ell)
            for i, m in base:
                cols.append((-(b0 + ps * i) * inv) % ell)
    if len(cols) < 1 or K < 2 * len(cols):
        return "3"
    if not any(cols.count(y) == 1 for y in set(cols)):
        return "4"
    return None


def ncols(ell, n, s, rho0):
    """number of terms in row rho0 (None if rho0 is outside [0, 7^u))"""
    pN, pu, ps, u, kinds = setup(ell, n, s)
    if not 0 <= rho0 < pu:
        return None
    c = 0
    for eta, b0, o, sizeA in kinds:
        i = (rho0 - o) * pow(eta, -1, pu) % pu
        if i < ell:
            c += (ell - 1 - i) // pu + 1
    return c


def brute_ok(ell, n, s):
    N = n + 1 - s
    pN = P ** N
    b = max(1, (ell.bit_length() + 1) // 2)
    return pN << b < 1 << 62 and pN * ((ell >> b) + 1) < 1 << 62


def brute_np(ell, n, s, d, rho0, K):
    """conditions 1-4 with the rows found by running over all i in [0, ell) (e = o + eta i mod 7^N for every i)"""
    pN, pu, ps, u, kinds = setup(ell, n, s)
    if not (1 <= K <= ell) or d % ell == 0:
        return "1"
    rows = [rho0 + t * d for t in range(K)]
    if min(rows) < 0 or max(rows) >= pu or len(set(rows)) != K:
        return "1 rows"
    b = max(1, (ell.bit_length() + 1) // 2); Bb = 1 << b
    rows_arr = np.array(sorted(rows), dtype=np.int64)
    cols = []
    CH = 4 * 10 ** 6                                                        # the i are handled in chunks (memory)
    for eta, b0, o, sizeA in kinds:
        de = centered(pow(eta, -1, pN) * d, pN)
        found = {r: set() for r in rows}
        for c0 in range(0, ell, CH):
            i = np.arange(c0, min(ell, c0 + CH), dtype=np.int64)
            i1 = i >> b; i0 = i & (Bb - 1)
            er = eta % pN                                                   # e depends on eta mod 7^N only
            e = (o + (er * Bb % pN) * i1 % pN + er * i0 % pN) % pN          # all products < 2^62 (brute_ok)
            row = e % pu
            hit = np.nonzero(np.isin(row, rows_arr))[0]
            for j in hit:
                ej = (o + eta * (c0 + int(j))) % pN                         # exact, python integers
                if ej != int(e[j]):
                    raise RuntimeError("int64 arithmetic")
                found[ej % pu].add((c0 + int(j), (ej // pu) % ps))
        base = found[rho0]
        for t in range(1, K):
            if found[rho0 + t * d] != {(a + t * de, m) for a, m in base}:
                return "2"
        if base:
            if de % ell == 0:
                return "2 ell | d_eta"
            for a, m in base:
                cols.append((-(b0 + ps * a) * pow(ps * de, -1, ell)) % ell)
    if len(cols) < 1 or K < 2 * len(cols):
        return "3"
    if not any(cols.count(y) == 1 for y in set(cols)):
        return "4"
    return None


def lines(files, pred=lambda s: True):
    for fn in files:
        for ln in open(fn):
            head, tail = ln.split("|")
            h = head.split()
            ell, s, f, nold, nc = (int(x) for x in h[:5])
            if pred(s):
                yield ell, s, f, nold, nc, [tuple(int(x) for x in c.split(":")) for c in tail.split()]


def exact(ell, n, s, d, rho0):
    ks, pN, ps = cfg_find.kinds(P, ell, n, s)
    return cfg_find.test_exact(ell, P ** (n + 1 - 2 * s), ps, pN, ks, d, rho0)


mode = sys.argv[1]; files = sys.argv[2:]
t0 = time.time(); bad = 0
if mode == "d1":
    n1 = 0; from_sparse = []; v1same = 0; v1other = 0; by_s = {}
    for ell, s, f, nold, nc, cf in lines(files):
        for k, (d, rho0, K) in enumerate(cf):
            if d != 1:
                continue
            n = nc + k; n1 += 1; by_s[s] = by_s.get(s, 0) + 1
            a = my_check(ell, n, s, d, rho0, K); b = check_cfg(P, ell, n, s, d, rho0, K); c = exact(ell, n, s, d, rho0)
            if a is not None or b is not None or c != K or K != 2 * ncols(ell, n, s, rho0):
                bad += 1; print("MISMATCH", ell, n, (d, rho0, K), a, b, c)
            cfg_find.SEARCH = 1
            v1 = cfg_find.find(P, ell, n, s)
            cfg_find.SEARCH = 2
            v2 = cfg_find.find(P, ell, n, s)
            if v2 != (d, rho0, K):
                bad += 1; print("MISMATCH find (version 2) does not reproduce the file", ell, n, v2, (d, rho0, K))
            if v1 is None:
                from_sparse.append((ell, s, f, n, nold, nc, (d, rho0, K)))
            elif v1 == (d, rho0, K):
                v1same += 1
            else:
                v1other += 1
    print(f"configurations with d = 1: {n1} (by s: {sorted(by_s.items())}); all satisfy 1-4 by my_check and check_cfg, test_exact returns the same K: {bad == 0}")
    print(f"given by the search of version 1 as well: {v1same}; version 1 gives another configuration: {v1other}; version 1 finds nothing (from find_sparse): {len(from_sparse)}")
    for x in from_sparse:
        print("  from find_sparse (ell, s, f, n, nold, nc, cfg):", x)
elif mode == "sparse":
    tried = found = 0; by_s = {}; Ks = {}; extra = []
    todo = [(ell, s, nold, nc) for ell, s, f, nold, nc, cf in lines(files, lambda s: s >= 3)]
    todo.append((3376853, 8, 42, 42))                       # 7^s > ell (audit_cert_p7, B3)
    for ell, s, nold, nc in todo:
        for n in range(2 * s, nold):
            pu = P ** (n + 1 - 2 * s)
            if pu <= ell:
                continue
            ks, pN, ps = cfg_find.kinds(P, ell, n, s)
            for seed in (0, 1):
                x = (P * 1000003 + ell * 1009 + n + 7919 * seed) & cfg_find.MASK
                tried += 1
                c = cfg_find.find_sparse(ell, pu, ps, pN, ks, x)
                if c is None:
                    continue
                found += 1; by_s[s] = by_s.get(s, 0) + 1; Ks[c[2]] = Ks.get(c[2], 0) + 1
                d, rho0, K = c
                r = (my_check(ell, n, s, d, rho0, K), check_cfg(P, ell, n, s, d, rho0, K), B.check(ell, n, s, d, rho0, K))
                if r != (None, None, None):
                    bad += 1; print("MISMATCH find_sparse gave a configuration that fails", ell, n, c, r)
                if n < nc and seed == 0:
                    extra.append((ell, s, n, nc))
    print(f"find_sparse: calls {tried}, configurations returned {found} (by s: {sorted(by_s.items())}; by K: {sorted(Ks.items())}), "
          f"of them failing conditions 1-4 in some referee: {bad}")
    print(f"layers n < nc of the files where find_sparse with another seed finds a configuration (no contradiction; nc could be smaller): {len(extra)}; first: {extra[:5]}")
elif mode == "diff":
    tot = acc = 0; reasons = {}
    pool = [x for x in lines(files, lambda s: s >= 2)]
    pick = [x for x in pool if x[1] >= 5] + rng.sample(pool, 400)
    pick.insert(0, (3376853, 8, 3, 42, 42, []))
    nlines = 0
    for ell, s, f, nold, nc, cf in pick:
        if time.time() - t0 > 150:                           # time limit of this test
            break
        nlines += 1
        ns = sorted({2 * s, nc - 2, nc - 1, nc, nc + 1, nold - 1, rng.randrange(2 * s, nold)})
        for n in ns:
            if not 2 * s <= n < nold:
                continue
            pN, pu, ps, u, kinds = setup(ell, n, s)
            if pu * 4 < ell:                                 # a row has about 12 ell / 7^u terms; keep the rows short
                continue
            cands = []
            if nc <= n:
                d, rho0, K = cf[n - nc]
                cands += [(d, rho0), (d, rho0 + 1), (d, rho0 - 1), (d + 1, rho0), (1, rho0), (2 * d, rho0), (d, rho0 + d), (P * d, rho0)]
            for _ in range(10):                              # rows through a term of a random kind, d small or random
                eta, b0, o, sizeA = rng.choice(kinds)
                i = rng.randrange(ell)
                rho = (o + eta * i) % pu
                cands += [(1, rho), (rng.choice([1, 2, 3, P, ell, 2 * ell]), rho), (1, rho - 1), (rng.randrange(1, max(2, min(pu, 10 ** 6))), rho)]
            cands += [(1, pu - 1), (1, 0), (1, pu), (1, -1), (ell, 0)]
            for d, rho0 in cands:
                Kx = exact(ell, n, s, d, rho0)
                c = ncols(ell, n, s, rho0)
                Kc = 2 * c if c else 0
                tot += 1
                if Kx:
                    acc += 1
                    r = (my_check(ell, n, s, d, rho0, Kx), check_cfg(P, ell, n, s, d, rho0, Kx), B.check(ell, n, s, d, rho0, Kx))
                    if r != (None, None, None) or Kx != Kc:
                        bad += 1; print("MISMATCH test_exact accepts", ell, n, s, d, rho0, Kx, Kc, r)
                else:
                    # the candidate (d, rho0, 2 * columns) must fail in the referees too
                    if Kc >= 2 and Kc <= ell:
                        r = (my_check(ell, n, s, d, rho0, Kc), check_cfg(P, ell, n, s, d, rho0, Kc), B.check(ell, n, s, d, rho0, Kc))
                        if None in r:
                            if all(x is None for x in r):
                                bad += 1; print("MISMATCH test_exact rejects a valid configuration", ell, n, s, d, rho0, Kc)
                            else:
                                bad += 1; print("MISMATCH referees disagree", ell, n, s, d, rho0, Kc, r)
                        reasons[r[0]] = reasons.get(r[0], 0) + 1
                    else:
                        reasons["no column / K > ell / row outside"] = reasons.get("no column / K > ell / row outside", 0) + 1
    print(f"lines used {nlines} (time limit 150 s); candidates {tot}: accepted by test_exact {acc} (all confirmed by my_check, check_cfg, b_propc.check), rejected {tot - acc} "
          f"(reasons by my_check: {sorted(reasons.items(), key=str)})")
elif mode == "brute":
    todo = []
    pool = [x for x in lines(files)]
    for ell, s, f, nold, nc, cf in rng.sample(pool, min(3000, len(pool))):
        for k, (d, rho0, K) in enumerate(cf):
            if brute_ok(ell, nc + k, s) and (d == 1 or K >= 4 or rng.random() < 0.02):
                todo.append((ell, nc + k, s, d, rho0, K))
    todo = rng.sample(todo, min(24, len(todo)))
    # (the first run of this mode was stopped by its time limit after 25 triples: 12 kinds times ell values of i for
    #  every triple is slow for ell near 10^8.  Without files only the configuration below is treated.)
    todo.append((10623377, 22, 7, 1, 22877058, 2))           # the configuration that comes from find_sparse
    nb = 0
    for ell, n, s, d, rho0, K in todo:
        if not brute_ok(ell, n, s):
            print("  too large for brute_np:", ell, n, s); continue
        for (dd, rr, KK) in ((d, rho0, K), (d, rho0 + 1, K), (d, rho0, K + 2), (d + 1, rho0, K)):
            a = brute_np(ell, n, s, dd, rr, KK); b = my_check(ell, n, s, dd, rr, KK); c = check_cfg(P, ell, n, s, dd, rr, KK)
            nb += 1
            if (a is None) != (b is None) or (a is None) != (c is None) or ((dd, rr, KK) == (d, rho0, K) and a is not None):
                bad += 1; print("MISMATCH brute", ell, n, s, dd, rr, KK, a, b, c)
            print(f"  ell={ell} n={n} s={s} cfg=({dd},{rr},{KK}): brute_np {a}, my_check {b}, check_cfg {c}", flush=True)
    print(f"brute_np: {nb} triples compared")
print(f"mode {mode}: MISMATCHES {bad}, time {time.time()-t0:.0f} s")
sys.exit(1 if bad else 0)
