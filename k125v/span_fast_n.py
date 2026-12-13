#!/usr/bin/env python3
# Rigorous verifier for the layer K = k_{p^n} (p odd, n >= 1): faster version of relations/span_n.py (same mathematics, same
# certificate format, same choices: the same T, pivots, remaining matrix, sets of rows and |Nm det| values on the same
# certificate).  span_n.py (copied unchanged to ref/, sha256 in ref/SHA256SUMS) is the reference; its header lists the facts
# (0)-(4) used here.  Only exact integer arithmetic; float64 only where every value is an integer < 2^53 (argued below).
#
#   python3 span_fast_n.py CERT [--core n] [--rows a,b] [--sets s] [--primes OUT] [--dump FILE.npz] [--mode elem|norm|both]
#                               [--grh] [--timing]
#     --core, --rows: as span_n.py (default 120 and 4,400; for n > 1 docs/grh.md recommends --rows 1000000,0)
#     --sets: at most this many sets of rows in step (c) (span_n.py: 6)
#     --rows-protect m: the row cap of --rows never drops a row that is one of the last m rows of some column (not in
#             span_n.py; without it the cap can empty a column, and then every set has det 0)
#     --stop-density f: also stop step (b) once the remaining rows are denser than f (fraction of nonzero entries); not in
#             span_n.py (with it, the remaining matrix differs from span_n.py's); for large certificates
#     --dump: stop after step (b) and the choice of the sets; write the remaining matrix, T and the sets to FILE.npz
#             (step (c) then by det_np_n.py, possibly split over many jobs)
#     --mode: how |Nm det| is computed in step (c) in this process (det_np_n.py): elem (default), norm, or both (must agree)
#     --grh: also print span_n.py's bound of the class number UNDER GRH (ref/bound_grh.py)
#     --blocks consecutive: choose the sets as span.py / span_fast.py (n = 1) do, cand[b n:(b+1) n] (for comparisons);
#             default greedy (span_n.py's rule).  Any choice of sets is valid; only the gcd reached may differ.
#     --record FILE: write T, pivots, the matrix after (b), the sets and the values as JSON (test instrumentation)
#
# What differs from span_n.py (each change keeps the result; the argument is given at the place in the code):
#  1. Norms: |N(alpha)| = prod r^e is checked modulo primes l = 1 mod M (M = p^(n+1)), l < 2^31, all relations at once with
#     numpy, instead of verify.K.norm's CRT in Python (same predicate; relations outside the fast-path bounds use K.norm).
#  2. The prime ideals containing alpha: the N values c + sum a_i R_(i+j) mod q with numpy int64 (bounded below 2^63).
#     periods(F, q) is span_n.periods itself (the same prime above q, computed once per q for the whole run).
#  3. Step (b): span_n.py's pivot rule with heaps (as k53pipe/span_fast.py) and a cache of the unit test per entry.
#  4. Step (c): the sets are chosen by span_n.py's greedy rule (rows independent modulo a prime above l0), done with numpy;
#     |Nm det| by det_np_n.py (auxiliary primes l < 2^47; elem mode: d = det C in A by interpolation and CRT, then
#     |Nm d| = |Res(Phi_N, d)|; norm mode: span_n.py's product of the phi(N) determinants).  Only the printed numbers of
#     auxiliary primes differ from span_n.py.
import sys, os, math, time, heapq, hashlib, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "ref")); sys.path.insert(0, HERE)
if hasattr(sys, "set_int_max_str_digits"): sys.set_int_max_str_digits(0)
import numpy as np
from flint import fmpz, fmpz_poly
from verify import K, need, is_prime, parse_coef, up, down
from span_n import periods, resdeg, Ring, ring_of
from span import ppower
import det_np_n

T0 = time.time()
TIMING = False
def tlog(msg):
    if TIMING: print("   [%7.1f s] %s" % (time.time() - T0, msg), file=sys.stderr, flush=True)

# ------------------------------------------------------------------ certificate
def read_cert(F, fn):
    """Same checks as span_n.read_cert, except the norm equality, which is checked by check_norms (all lines at once).
    Returns a list of (c, coef, prod, out) with out = [(q, k)] for the split primes q."""
    p = F.p; first = True; rels = []
    for line in open(fn):
        line = line.strip()
        if first:
            need(line.split()[:2] == ["#", "field"] and [int(v) for v in line.split()[2:4]] == [F.p, F.n], "field line"); first = False
        if not line or line.startswith("#"): continue
        parts = line.split("|"); need(len(parts) == 3, "line format: " + line)
        cs_, coefs, facs = parts; c = int(cs_); coef = parse_coef(coefs)
        fac = [(int(t.split("^")[0]), int(t.split("^")[1])) for t in facs.split()]
        need(all(0 <= i < F.N and a != 0 for i, a in coef) and len(set(i for i, a in coef)) == len(coef), "coefficients: " + line)
        prod = 1; out = []
        for r, e in fac:
            need(e >= 1 and is_prime(r), "factor %d: " % r + line); prod *= r ** e
            if r == p: continue
            if F.split(r): out.append((r, e))
            else: need(F.n > 1 and e % resdeg(F, r) == 0, "non-split factor %d with an exponent that is not a multiple of its residue degree: " % r + line)
        need(len(set(r for r, e in fac)) == len(fac), "norm: " + line)
        rels.append((c, coef, prod, out))
    need(not first, "empty certificate")
    return rels

_NP = {}
def norm_primes(F, K_):
    """K_ primes l = 1 mod M below 2^31 (decreasing) and R_i = eta_i mod a prime above l: z of order M mod l (z^M = 1,
    z^(M/p) != 1), R_i = sum_{e in exps[i]} z^e.  zeta_M -> z is a ring map Z[zeta_M] -> F_l (z is a root of Phi_M:
    x^M - 1 is separable mod l, and z is not a root of x^(M/p) - 1), so N(alpha) = prod_j tau^j(alpha) maps to
    prod_j (c + sum_i a_i R_(i+j)) (tau^j: eta_i -> eta_(i+j), as verify.K.norm)."""
    M, p = F.M, F.p
    out, l = _NP.get((p, F.n), ([], (2 ** 31 // M) * M + 1))
    while len(out) < K_:
        l -= M
        if not is_prime(l): continue
        z = next(pow(x, (l - 1) // M, l) for x in range(2, 500) if pow(pow(x, (l - 1) // M, l), M // p, l) != 1)
        need(pow(z, M, l) == 1 and pow(z, M // p, l) != 1 and l < 2 ** 31, "root of unity mod l")
        zp = [1] * M
        for t in range(1, M): zp[t] = zp[t - 1] * z % l
        out.append((l, [sum(zp[e] for e in ex) % l for ex in F.exps]))
    _NP[(p, F.n)] = (out, l)
    return out[:K_]

def check_norms(F, rels, chunk=20000):
    """|N(c + sum a_i eta_i)| == prod for every relation (the predicate of span_n.read_cert).
    |N(alpha)| <= b^N with b = |c| + (p-1) sum |a_i| (|eta_i| <= p-1 under every embedding).  If prod > b^N the relation is
    rejected.  Otherwise N(alpha) = s prod (s = 1 or -1) follows from N(alpha) = s prod mod every l of a set of primes with
    product > 2 b^N (both sides have absolute value <= b^N).  Fast path (numpy) when sum|a_i| <= 2^21 and |c| < 2^40:
    the dot products sum_i a_i R_(i+j) with R < 2^31 have partial sums < 2^21 2^31 = 2^52 (exact in float64); the values
    are then reduced mod l (< 2^31) and multiplied in int64 (products < 2^62).  Other relations: verify.K.norm."""
    N, p = F.N, F.p
    fast = []; slow = 0
    for t, (c, coef, prod, out) in enumerate(rels):
        sa = sum(abs(a) for i, a in coef); b = abs(c) + (p - 1) * sa
        need(prod <= b ** N, "norm (the claimed norm exceeds the bound b^N): %d | %s" % (c, coef))
        if sa <= 2 ** 21 and abs(c) < 2 ** 40: fast.append(t)
        else:
            need(F.norm(c, coef) == prod, "norm: %d | %s" % (c, coef)); slow += 1
    if not fast: return slow
    bmax = max(abs(rels[t][0]) + (p - 1) * sum(abs(a) for i, a in rels[t][1]) for t in fast)
    Kn = 0; mod = 1; target = 2 * bmax ** N
    while mod <= target: Kn += 1; mod *= norm_primes(F, Kn)[-1][0]
    aux = norm_primes(F, Kn)
    need(math.prod(l for l, R in aux) > target, "norm primes")
    for s0 in range(0, len(fast), chunk):
        idx = fast[s0:s0 + chunk]; m_ = len(idx)
        Dn = np.zeros((m_, N), dtype=np.float64); cvec = np.zeros(m_, dtype=np.int64)
        for r, t in enumerate(idx):
            c, coef, prod, out = rels[t]; cvec[r] = c
            for i, a in coef: Dn[r, i] = a
        okp = np.ones(m_, dtype=bool); okm = np.ones(m_, dtype=bool)
        for l, R in aux:
            Circ = np.array([[R[(i + j) % N] for j in range(N)] for i in range(N)], dtype=np.float64)   # Circ[i, j] = R_(i+j)
            G = (Dn @ Circ).astype(np.int64)                 # exact integers, |.| < 2^52
            V = np.mod(G + cvec[:, None], l)                 # |G + c| < 2^53: no overflow; floor mod in [0, l)
            acc = np.ones(m_, dtype=np.int64)
            for j in range(N): acc = acc * V[:, j] % l       # < 2^31 * 2^31 = 2^62
            P = np.array([rels[t][2] % l for t in idx], dtype=np.int64)
            okp &= acc == P; okm &= acc == np.mod(-P, l)
        bad = [idx[r] for r in range(m_) if not (okp[r] or okm[r])]
        need(not bad, "norm: %d | %s" % (rels[bad[0]][0], rels[bad[0]][1]) if bad else "")
    return slow

# ------------------------------------------------------------------ rows (fact (3) of span_n.py)
def relation_rows(F, rels):
    """span_n.relation_rows: for every split q of a relation, exactly k_q of the N values c + sum_i a_i R_(i+j) vanish mod q
    (R = periods(F, q), one prime above q per q for the whole run); row entry sum_{j in J} x^j reduced mod Phi_N.
    Fast path: q < 2^40, |c| < 2^40, sum|a_i| < 2^22: |c + sum a_i R| < 2^40 + 2^22 2^40 < 2^63 in int64."""
    N = F.N; A = ring_of(N); R = {}; Rnp = {}; rows = []; nrel = 0; tp = 0.0
    mono = [A.red(fmpz_poly([0] * j + [1])) for j in range(N)]      # x^j reduced; sum over J equals red(sum x^j) (red is linear)
    for c, coef, prod, fac in rels:
        nrel += 1; row = {}
        if not fac: continue
        for q, k in fac:
            if q not in R:
                t0 = time.time(); R[q] = periods(F, q); tp += time.time() - t0
                if q < 2 ** 40: Rnp[q] = np.array(R[q] + R[q], dtype=np.int64)
        sa = sum(abs(a) for i, a in coef)
        qs = [q for q, k in fac]
        if max(qs) < 2 ** 40 and abs(c) < 2 ** 40 and sa < 2 ** 22:
            Rs = np.stack([Rnp[q] for q in qs]); V = np.full((len(qs), N), c, dtype=np.int64)
            for i, a in coef: V += a * Rs[:, i:i + N]
            Z = np.mod(V, np.array(qs, dtype=np.int64)[:, None]) == 0
            Js = [np.nonzero(Z[t])[0].tolist() for t in range(len(qs))]
        else:
            Js = [[j for j in range(N) if (c + sum(a * R[q][(i + j) % N] for i, a in coef)) % q == 0] for q in qs]
        for (q, k), J in zip(fac, Js):
            need(len(J) == k, "the number of prime ideals above %d that contain the element is not the exponent of %d in the norm" % (q, q))
            e = mono[J[0]] if len(J) == 1 else sum((mono[j] for j in J), A.zero)
            row[q] = e
        row = {q: v for q, v in row.items() if v != A.zero}
        if row: rows.append(row)
    print("relations verified (norms and prime ideal factorizations): %d; split primes: %d" % (nrel, len(R)), flush=True)
    tlog("periods: %.1f s for %d primes" % (tp, len(R)))
    return rows

# ------------------------------------------------------------------ steps (a), (b)
class UnitTest:
    """A.unit(e) (span_n.Ring.unit: (sign, j) if e = sign x^j in A, else None), cached per (row, prime); the cache entry is
    removed whenever the entry changes.  The pivot itself is re-checked exactly (inv * r[q] == 1) before it is used."""
    def __init__(self, A): self.A = A; self.c = {}
    def get(self, i, q, e):
        key = (i, q)
        if key not in self.c: self.c[key] = self.A.unit(e)
        return self.c[key]
    def drop(self, i, q): self.c.pop((i, q), None)

def prove_ab(F, rows, core, cap=None, stop_density=None, protect=0):
    """Steps (a) and (b) of span_n.prove with span_fast.py's heaps (same order of choices: columns by (len, q), first 40
    columns or more until a unit is found, cost ((row len - 1)(col len - 1), q, i); rows dropped by (-len, i)).
    Returns T, alive rows (set), remaining columns (sorted), number of pivots."""
    A = ring_of(F.N); N = A.N
    col = {}
    for i, r in enumerate(rows):
        for q in r: col.setdefault(q, set()).add(i)
    alive = set(range(len(rows))); ch = True
    while ch:
        ch = False
        for q in sorted(q for q, s in col.items() if len(s) <= 1):
            for i in col.pop(q):
                for q2 in rows[i]:
                    if q2 != q: col[q2].discard(i)
                alive.discard(i)
            ch = True
    T = sorted(col); need(T, "no primes left"); Tset = set(T)
    need(all(set(rows[i]) <= Tset for i in alive), "a row contains a removed prime")
    print("(a) T: %d primes (smallest %d, largest %d); rows: %d" % (len(T), T[0], T[-1], len(alive)), flush=True)
    ch_ = [(len(s), q) for q, s in col.items()]; heapq.heapify(ch_)
    rh = [(-len(rows[i]), i) for i in alive]; heapq.heapify(rh)
    def colpush(q): heapq.heappush(ch_, (len(col[q]), q))
    def rowpush(i): heapq.heappush(rh, (-len(rows[i]), i))
    def drop(i):
        for q in rows[i]: col[q].discard(i); colpush(q)
        alive.discard(i)
    UT = UnitTest(A); npiv = 0; PT = PT1 = time.time()
    while len(col) > core:
        # optional stop rule (any stopping point is valid; it only moves work to step (c)): when fewer than 5000 columns
        # remain, every 10 pivots: stop if the alive rows have more than stop_density * rows * columns entries
        if stop_density is not None and len(col) < 5000 and npiv % 10 == 0 and alive and \
                sum(len(rows[k]) for k in alive) > stop_density * len(alive) * len(col):
            print("(b) stopped by --stop-density %s at %d primes" % (stop_density, len(col)), flush=True); break
        if cap is not None and len(alive) > cap[0] * len(col) + cap[1]:
            k = len(alive) - (cap[0] * len(col) + cap[1]); kept = []
            while k > 0 and rh:
                L_, i = heapq.heappop(rh)
                if i in alive and -L_ == len(rows[i]):
                    # --rows-protect m (not in span_n.py): a row that is one of the last m rows of some column is kept
                    if protect and any(len(col[q]) <= protect for q in rows[i]): kept.append((L_, i)); continue
                    drop(i); k -= 1
            for e in kept: heapq.heappush(rh, e)
        best = None; t = 0; popped = []; seen = set()
        while ch_:
            if t >= 40 and best is not None: break
            L_, q = heapq.heappop(ch_)
            if q not in col or len(col[q]) != L_ or q in seen: continue
            popped.append((L_, q)); seen.add(q)
            for i in sorted(col[q]):
                u = UT.get(i, q, rows[i][q])
                if u is not None:
                    cost = ((len(rows[i]) - 1) * (len(col[q]) - 1), q, i)
                    if best is None or cost < best[0]: best = (cost, u)
            t += 1
        for e in popped: heapq.heappush(ch_, e)
        if best is None: break
        (cost, q, i), (sg, j) = best; r = rows[i]; inv = A.mono(N - j, sg)
        need(A.red(r[q] * inv) == fmpz_poly([1]), "inverse of the pivot")
        for k in sorted(col[q]):
            if k == i: continue
            rk = rows[k]; fct = A.red(rk[q] * inv)
            for q2, x in r.items():
                if q2 == q: continue
                y = rk.get(q2, A.zero) - A.red(fct * x)
                if y != A.zero: rk[q2] = y; col[q2].add(k)
                elif q2 in rk: del rk[q2]; col[q2].discard(k)
                UT.drop(k, q2)
            del rk[q]; UT.drop(k, q)
            if not rk: alive.discard(k)
            else: rowpush(k)
        drop(i); del col[q]; npiv += 1
        if len(ch_) > 4 * len(col) + 1000: ch_ = [(len(s), q_) for q_, s in col.items()]; heapq.heapify(ch_)
        if len(rh) > 4 * len(alive) + 1000: rh = [(-len(rows[k]), k) for k in alive]; heapq.heapify(rh)
        if TIMING and (npiv % 5000 == 0 or time.time() - PT1 > 30):
            PT1 = time.time()
            ne = sum(len(rows[k]) for k in alive)
            tlog("pivots %d: %d primes, %d rows, %d entries, %.0f s" % (npiv, len(col), len(alive), ne, time.time() - PT))
    cols = sorted(col); cset = set(cols)
    need(all(set(rows[i]) <= cset for i in alive), "a row contains a removed prime")
    print("(b) pivots: %d; remaining: %d primes, %d rows" % (npiv, len(cols), len(alive)), flush=True)
    return T, alive, cols, npiv

# ------------------------------------------------------------------ step (c): choice of the sets (span_n.py's rule)
def coeffs(e): return [int(v) for v in e.coeffs()]

def choose_sets(F, rows, alive, cols, opt_sets, rule="greedy"):
    """cand = alive rows sorted by (sum of Tr(e conj e) over the row, i); then span_n.py's greedy rule: go through the unused
    rows in this order, take a row if its image modulo a prime above l0 is independent of the rows taken (the result depends
    only on this order, not on how independence is decided), until n rows are taken; the rest (in order) is used for the
    next set.  Images and elimination in int64 numpy: values < l0 < 2^20, n < 2^20; a reduction step sums <= n products
    < 2^40 each, so every value stays below 2^60 < 2^63."""
    A = ring_of(F.N); N = A.N; ph = A.phi; p = A.p; L = det_np_n.Layer(A.p, A.n); n = len(cols)
    trs = {i: sum(L.tr(coeffs(e)) for e in rows[i].values()) for i in alive}
    cand = sorted(alive, key=lambda i: (trs[i], i))
    l0 = next(v for v in range(N * 1000 + 1, 10 ** 9, N) if is_prime(v))
    w0 = next(pow(a, (l0 - 1) // N, l0) for a in range(2, l0) if pow(pow(a, (l0 - 1) // N, l0), N // p, l0) != 1)
    need(l0 < 2 ** 20 and n < 2 ** 20, "l0 / n size for the int64 bound")
    if rule == "consecutive":                         # span.py's (n = 1) rule: cand[b n : (b+1) n]; for comparisons with span_fast.py
        return cand, [cand[b * n:(b + 1) * n] for b in range(min(len(cand) // n, int(opt_sets)))], l0
    pw = np.array([pow(w0, d, l0) for d in range(ph)], dtype=np.int64); ci = {q: t for t, q in enumerate(cols)}
    def image(i):
        v = np.zeros(n, dtype=np.int64)
        for q, e in rows[i].items():
            co = np.array([c % l0 for c in coeffs(e)], dtype=np.int64)        # < l0
            v[ci[q]] = int((co * pw[:len(co)]).sum() % l0)                    # < 100 * 2^40
        return v
    unused = list(cand); blocks = []
    while len(blocks) < int(opt_sets) and len(unused) >= n:
        B = np.zeros((n, n), dtype=np.int64); piv = []; chosen = []; rest = []      # rows 0..len(piv)-1 of B are used
        for i in unused:
            if len(chosen) == n: rest.append(i); continue
            v = image(i); kb = len(piv)
            if kb: v = np.mod(v - np.mod(v[piv] @ B[:kb], l0), l0)                  # B reduced echelon: B[:kb, piv] = I
            nz = np.nonzero(v)[0]
            if len(nz) == 0: rest.append(i); continue
            pv = int(nz[0]); inv = pow(int(v[pv]), -1, l0); bn = np.mod(v * inv, l0)
            if kb: B[:kb] = np.mod(B[:kb] - np.outer(B[:kb, pv], bn), l0)           # products < 2^40
            B[kb] = bn; piv.append(pv); chosen.append(i)
        if len(chosen) < n: break
        blocks.append(chosen); unused = rest
    return cand, blocks, l0

def entry_arrays(ph, entries):
    """coefficient vectors of the given A-elements (fmpz_poly, degree < ph): an int64 array (len, ph) if every |c| < 2^62
    (filled entry by entry, so no list of all coefficients is built), else None and a list of lists of Python ints."""
    arr = np.zeros((len(entries), ph), dtype=np.int64)
    for t, e in enumerate(entries):
        c = coeffs(e)
        if c and max(abs(v) for v in c) >= 2 ** 62:
            return None, [coeffs(x) + [0] * (ph - len(coeffs(x))) for x in entries]
        arr[t, :len(c)] = c
    return arr, None

def block_mat(F, rows, cols, blk):
    L = det_np_n.Layer(F.p, F.n); ci = {q: t for t, q in enumerate(cols)}; rp, cp, ents = [], [], []
    for r, i in enumerate(blk):
        for q, e in rows[i].items(): rp.append(r); cp.append(ci[q]); ents.append(e)
    arr, big = entry_arrays(L.ph, ents)
    if arr is not None: return det_np_n.Mat(len(blk), L.ph, rp, cp, co64=arr)
    return det_np_n.Mat(len(blk), L.ph, rp, cp, cobig=big)

def write_dump(fn, F, rows, alive, cols, cand, blocks, T, meta):
    """npz without pickles: cols, T, rowid (the rows of the sets, in cand order), rptr/ecol (column positions), coef (int64,
    entries padded to phi) or coef_str (decimal strings when some |coefficient| >= 2^62), cand (all alive rows, ids only),
    blocks (row ids), meta (JSON).  Only the rows that occur in a set are stored."""
    L = det_np_n.Layer(F.p, F.n); ci = {q: t for t, q in enumerate(cols)}
    used = set(i for b in blocks for i in b); rowid = [i for i in cand if i in used]; rptr = [0]; ecol = []; ents = []
    for i in rowid:
        for q in sorted(rows[i]): ecol.append(ci[q]); ents.append(rows[i][q])
        rptr.append(len(ecol))
    arr, big = entry_arrays(L.ph, ents)
    Tarr = np.array(T, dtype=np.int64)
    mx = int(np.abs(arr).max()) if (arr is not None and arr.size) else max((abs(v) for c in (big or []) for v in c), default=0)
    meta = dict(meta, format="span_fast_n dump 1", p=F.p, n=F.n, ncols=len(cols), nrows_alive=len(alive), nrows=len(rowid),
                T_sha256=hashlib.sha256(Tarr.tobytes()).hexdigest(), max_coef_bits=mx.bit_length())
    arrs = dict(meta=np.array(json.dumps(meta, sort_keys=True)), cols=np.array(cols, dtype=np.int64), T=Tarr,
                rowid=np.array(rowid, dtype=np.int64), rptr=np.array(rptr, dtype=np.int64), ecol=np.array(ecol, dtype=np.int64),
                cand=np.array(cand, dtype=np.int64), blocks=np.array(blocks, dtype=np.int64).reshape(len(blocks), len(cols)))
    if arr is not None: arrs["coef"] = arr
    else: arrs["coef_str"] = np.array([",".join(str(v) for v in c) for c in big])
    with open(fn, "wb") as f: np.savez(f, **arrs)
    return det_np_n.sha256_file(fn)

# ------------------------------------------------------------------ main
def main():
    global TIMING
    args = sys.argv[1:]; need(args, "usage: span_fast_n.py CERT [options]"); fn = args[0]
    known = {"--core", "--rows", "--sets", "--primes", "--dump", "--mode", "--record", "--blocks", "--stop-density", "--rows-protect"}; flags = {"--grh", "--timing"}
    opt = {}; k = 1
    while k < len(args):
        if args[k] in flags: opt[args[k]] = True; k += 1
        elif args[k] in known and k + 1 < len(args): opt[args[k]] = args[k + 1]; k += 2
        else: need(False, "unknown option " + args[k])
    TIMING = "--timing" in opt
    hd = open(fn).readline().split(); need(hd[:2] == ["#", "field"], "the certificate must begin with '# field p n'")
    F = K(int(hd[2]), int(hd[3])); p, nn = F.p, F.n
    cert_sha = det_np_n.sha256_file(fn)
    rels = read_cert(F, fn); tlog("certificate read: %d lines" % len(rels))
    nslow = check_norms(F, rels); tlog("norms checked (%d by verify.K.norm)" % nslow)
    rows = relation_rows(F, rels); del rels
    core = int(opt.get("--core", 120)); cap = tuple(int(v) for v in opt.get("--rows", "4,400").split(","))
    need(len(cap) == 2, "--rows a,b")
    sd = float(opt["--stop-density"]) if "--stop-density" in opt else None
    T, alive, cols, npiv = prove_ab(F, rows, core, cap, sd, int(opt.get("--rows-protect", 0))); tlog("step (b) done")
    REC = {"values": [], "blocks": []}
    if "--record" in opt:                             # test instrumentation only (same fields as ref_instr/span_n_values.py)
        import atexit
        REC.update(T=T, npiv=npiv, cols=cols, alive=sorted(alive),
                   rows_after_b={str(i): {str(q): coeffs(e) for q, e in rows[i].items()} for i in alive})
        atexit.register(lambda: open(opt["--record"], "w").write(json.dumps(REC)))
    n = len(cols); mode = opt.get("--mode", "elem"); need(mode in ("elem", "norm", "both"), "--mode elem|norm|both")
    if "--primes" in opt:
        open(opt["--primes"], "w").write("# field %d %d: split primes of T (step (a) of span_fast_n.py %s, certificate sha256 %s); principal if step (c) passes\n"
                                        % (p, nn, fn, cert_sha) + "".join("%d\n" % q for q in T))
    g = fmpz(0); nblocks = 0
    if n > 0:
        rule = opt.get("--blocks", "greedy"); need(rule in ("greedy", "consecutive"), "--blocks greedy|consecutive")
        cand, blocks, l0 = choose_sets(F, rows, alive, cols, int(opt.get("--sets", 6)), rule)
        if rule == "greedy": print("(c) %d sets of %d rows that are independent modulo a prime above %d" % (len(blocks), n, l0), flush=True)
        else: print("(c) %d sets of %d consecutive rows (span.py's rule)" % (len(blocks), n), flush=True)
        REC["all_blocks"] = [list(b) for b in blocks]; REC["cand"] = list(cand)
        tlog("sets chosen")
        if "--dump" in opt:
            meta = dict(cert=os.path.basename(fn), cert_sha256=cert_sha, pivots=npiv, core=core, rows_opt=list(cap), l0=l0)
            sha = write_dump(opt["--dump"], F, rows, alive, cols, cand, blocks, T, meta)
            print("(c) not computed here: remaining matrix (%d primes, %d rows, %d sets) written to %s, sha256 %s"
                  % (n, len(alive), len(blocks), opt["--dump"], sha), flush=True)
            print("  T: %d primes, %d of them below 10^6" % (len(T), sum(1 for q in T if q < 10 ** 6)), flush=True)
            return
        L = det_np_n.Layer(p, nn)
        for blk in blocks:
            M = block_mat(F, rows, cols, blk)
            if mode == "both":
                D, Kp = det_np_n.nm_det(L, M, "norm", log=tlog); D2, Ke = det_np_n.nm_det(L, M, "elem", log=tlog)
                need(D == D2, "norm and elem modes disagree"); kinfo = "%d auxiliary primes in norm mode, %d in elem mode" % (Kp, Ke)
            else:
                D, Kp = det_np_n.nm_det(L, M, mode, log=tlog); kinfo = "%d auxiliary primes, %s mode" % (Kp, mode)
            if D is None: continue
            nblocks += 1; g = g.gcd(D); REC["values"].append(int(D)); REC["blocks"].append(list(blk))
            print("(c) set %d of %d rows: Nm(det) %s (%s); gcd so far %s" % (nblocks, n, "= 0" if D == 0 else "has %d digits" % len(str(D)), kinfo,
                                                                         "= %s" % g if g < 10 ** 6 else "has %d digits" % len(str(g))), flush=True)
            tlog("set %d done" % nblocks)
            if g != 0 and ppower(int(g), p): break
    else: g = fmpz(1)
    need(g != 0 and ppower(int(g), p), "(c): the greatest common divisor of the indices is not a power of p")
    if g != 1: print("(c) the greatest common divisor is %s, a power of p; the conclusion uses that p does not divide the class number (Iwasawa)" % g)
    hyp = "no hypothesis" if nn == 1 else "assuming h(k_{%d^j}) = 1 for j < %d" % (p, nn)
    print("SPAN PASS  field k_{%d^%d}: the prime ideals above the %d split primes of T are principal (%s%s)." % (p, nn, len(T), hyp, "" if g == 1 else "; Iwasawa's theorem is used"))
    print("  T: smallest %s, largest %d; %d of them below 10^6" % (T[:6], T[-1], sum(1 for q in T if q < 10 ** 6)))
    if "--grh" not in opt: return
    from bound_grh import bound_grh
    from flint import arb
    hm = F.hmin(); best = None
    for c2 in range(8, 41):
        c = arb(c2) / 2; G_up, S_low, B, hb = bound_grh(F, T, c)
        if hb is not None and (best is None or hb < best[0]): best = (hb, c2 / 2, G_up, S_low, B)
    need(best is not None, "UNDER GRH: B <= 0 for every c")
    hb, c, G_up, S_low, B = best
    print("UNDER GRH (Miller, Lemma 5.2): c=%s: G(c) <= %s, prime sum >= %s, B >= %s, h < %s; least possible class number > 1: %d" % (c, up(G_up, 10), down(S_low, 10), down(B, 7), up(hb, 4), hm))
    print("VERDICT (under GRH): PASS  (h < %s < %d)" % (up(hb, 4), hm) if hb < hm else "VERDICT (under GRH): bound not below %d" % hm)

if __name__ == "__main__": main()
