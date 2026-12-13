#!/usr/bin/env python3
# Independent re-implementation (auditor) of the verdict of relations/span_n.py for a certificate of k_{p^n}.
# Written from the mathematics, not from the code under audit.  Differences on purpose:
#   * norms: N_K(alpha)^(p-1) = Res(Phi_M, A(x)) by PARI polresultant (no CRT, no auxiliary primes), then the exact (p-1)-th root
#   * prime above q: the LAST irreducible factor of Phi_M mod q in PARI's factormod (not span_n.periods' choice)
#   * step (c): d = det C in A = Z[x]/(Phi_N) modulo INERT primes l (l a primitive root mod p^2, so Phi_N irreducible mod l;
#     det over F_l[x]/(Phi_N) by PARI matdet on t_FFELT), coefficients by CRT with an auditor's bound from the complex
#     embeddings (arb balls), |Nm d| = |polresultant(Phi_N, d)| in PARI.
# No assert: every check raises SystemExit.
#   python3 indep_span.py CERT [--core 120] [--sets 1] [--json OUT]
import sys, json, math, time
if hasattr(sys, "set_int_max_str_digits"): sys.set_int_max_str_digits(0)
import cypari2
from flint import fmpz_poly, acb, arb, ctx
pari = cypari2.Pari(); pari.allocatemem(2 * 10**9)

def fail(msg): raise SystemExit("AUDIT FAILED: " + msg)
def need(c, msg):
    if not c: fail(msg)
def isprime(x): return x > 1 and bool(pari.isprime(x))

class Fld:
    def __init__(s, p, n):
        s.p, s.n = p, n; s.N = p ** n; s.M = p ** (n + 1); s.m = p ** (n - 1); s.phi = (p - 1) * s.m
        M = s.M; order = (p - 1) * s.N
        # smallest generator of (Z/M)^* (the certificate format fixes this choice: verify.K.g)
        s.g = next(x for x in range(2, M) if x % p and int(pari.znorder(pari.Mod(x, M))) == order)
        s.H = sorted(set(pow(s.g, s.N * t, M) for t in range(p - 1))); need(len(s.H) == p - 1, "H")
        s.Hset = set(s.H)
        s.exps = [[pow(s.g, i, M) * h % M for h in s.H] for i in range(s.N)]
        need(sorted(e for ex in s.exps for e in ex) == [x for x in range(M) if x % p], "cosets")
        s.PhiM = pari.polcyclo(M, 'x'); s.PhiN = pari.polcyclo(s.N, 'x')
    def split(s, q): return q != s.p and (q % s.M) in s.Hset
    def resdeg(s, r):
        f = 1; y = r % s.M
        while y not in s.Hset: y = y * r % s.M; f += 1
        return f
    def apoly(s, c, coef, shift=0):          # tau^shift(alpha) as a polynomial in zeta_M (exponents < M)
        co = [0] * s.M; co[0] = c
        for i, a in coef:
            for e in s.exps[(i + shift) % s.N]: co[e] += a
        return co

def iroot(x, k):
    r = int(pari.sqrtnint(x, k)) if x > 0 else 0
    return r if r ** k == x else None

def norm_K(F, c, coef):
    A = pari.Pol(list(reversed(F.apoly(c, coef))), 'x')
    R = abs(int(pari.polresultant(F.PhiM, A)))
    r = iroot(R, F.p - 1); need(r is not None, "resultant is not a (p-1)-th power")
    return r

def periods_q(F, q):                          # eta_i modulo the prime (q, g(zeta)) with g = last factor of Phi_M mod q
    fa = pari.factormod(F.PhiM, q)
    gq = fa[0][len(fa[0]) - 1]
    f = int(pari.poldegree(gq))
    need(all(int(pari.poldegree(fa[0][k])) == f for k in range(len(fa[0]))) and len(fa[0]) * f == F.p ** F.n * (F.p - 1), "factorization")
    R = []
    xm = pari.Mod(pari.Mod(1, q) * pari('x'), gq)
    pw = [pari.Mod(pari.Mod(1, q), gq)]
    for e in range(1, F.M): pw.append(pw[-1] * xm)
    for ex in F.exps:
        s = pw[ex[0]]
        for e in ex[1:]: s = s + pw[e]
        v = pari.lift(pari.lift(s))
        need(v == 0 or int(pari.poldegree(v)) <= 0, "period not in F_q")
        R.append(int(pari.polcoef(v, 0)) % q)
    return R

class Ring:
    def __init__(s, F):
        s.F = F; s.phi = F.phi; s.N = F.N
        s.Phi = fmpz_poly([1 if k % F.m == 0 else 0 for k in range(F.N - F.m + 1)])
        need(s.Phi.degree() == s.phi, "Phi")
        s.mono = [fmpz_poly([0] * j + [1]) % s.Phi for j in range(F.N)]
        s.units = {}
        for j in range(F.N):
            for sg in (1, -1):
                s.units[tuple(int(v) for v in (sg * s.mono[j]).coeffs())] = (sg, j)
    def unit(s, e): return s.units.get(tuple(int(v) for v in e.coeffs()))
    def tr(s, e):                             # Tr(e conj e) by the definition sum over embeddings, exact via the formula
        co = [int(v) for v in e.coeffs()]; m = s.F.m; S = [0] * m
        for a, v in enumerate(co): S[a % m] += v
        return s.N * sum(v * v for v in co) - m * sum(v * v for v in S)

def read_cert(F, fn):
    rels = []; first = True
    for line in open(fn):
        line = line.rstrip("\n").strip()
        if first:
            hd = line.split(); need(hd[:2] == ["#", "field"] and [int(hd[2]), int(hd[3])] == [F.p, F.n], "field line"); first = False; continue
        if not line or line.startswith("#"): continue
        parts = line.split("|"); need(len(parts) == 3, "format")
        c = int(parts[0]); coef = []
        for t in parts[1].split():
            u = t.split(":"); need(len(u) == 2, "coef format"); coef.append((int(u[0]), int(u[1])))
        need(all(0 <= i < F.N and a != 0 for i, a in coef) and len(set(i for i, a in coef)) == len(coef), "coefficients")
        fac = []
        for t in parts[2].split():
            u = t.split("^"); need(len(u) == 2, "factor format"); fac.append((int(u[0]), int(u[1])))
        need(len(set(r for r, e in fac)) == len(fac), "repeated factor")
        prod = 1; spl = []
        for r, e in fac:
            need(e >= 1 and isprime(r), "factor not prime"); prod *= r ** e
            if r == F.p: continue
            if F.split(r): spl.append((r, e))
            else: need(F.n > 1 and e % F.resdeg(r) == 0, "non-split exponent")
        rels.append((c, coef, prod, spl))
    return rels

def main():
    a = sys.argv[1:]; fn = a[0]; opt = {a[i]: a[i + 1] for i in range(1, len(a) - 1) if a[i].startswith("--")}
    hd = open(fn).readline().split(); F = Fld(int(hd[2]), int(hd[3])); A = Ring(F); N = F.N
    t0 = time.time()
    rels = read_cert(F, fn)
    for c, coef, prod, spl in rels:
        need(norm_K(F, c, coef) == prod, "norm %d %s" % (c, coef))
    print("norms (PARI resultants): %d lines, %.1f s" % (len(rels), time.time() - t0), flush=True)
    Rq = {}; rows = []
    for c, coef, prod, spl in rels:
        row = {}
        for q, k in spl:
            if q not in Rq: Rq[q] = periods_q(F, q)
            R = Rq[q]
            J = [j for j in range(N) if (c + sum(a_ * R[(i + j) % N] for i, a_ in coef)) % q == 0]
            need(len(J) == k, "valuation pattern at %d" % q)
            e = sum((A.mono[j] for j in J), fmpz_poly([]))
            if e != 0: row[q] = e
        if row: rows.append(row)
    print("rows: %d, split primes: %d, %.1f s" % (len(rows), len(Rq), time.time() - t0), flush=True)
    # (a)
    col = {}
    for i, r in enumerate(rows):
        for q in r: col.setdefault(q, set()).add(i)
    alive = set(range(len(rows)))
    while True:
        small = sorted(q for q, s in col.items() if len(s) <= 1)
        if not small: break
        for q in small:
            if q not in col: continue
            for i in col.pop(q):
                for q2 in rows[i]:
                    if q2 != q and q2 in col: col[q2].discard(i)
                alive.discard(i)
    T = sorted(col)
    print("(a) T %d primes, rows %d" % (len(T), len(alive)), flush=True)
    core = int(opt.get("--core", 120)); npiv = 0
    while len(col) > core:
        order = sorted(col, key=lambda q: (len(col[q]), q)); best = None
        for t, q in enumerate(order):
            if t >= 40 and best is not None: break
            for i in sorted(col[q]):
                u = A.unit(rows[i][q])
                if u is not None:
                    cost = ((len(rows[i]) - 1) * (len(col[q]) - 1), q, i)
                    if best is None or cost < best[0]: best = (cost, u)
        if best is None: break
        (cost, q, i), (sg, j) = best; r = rows[i]
        inv = (sg * A.mono[(N - j) % N]) % A.Phi
        need((r[q] * inv) % A.Phi == 1, "pivot inverse")
        for k in sorted(col[q]):
            if k == i: continue
            rk = rows[k]; f = (rk[q] * inv) % A.Phi
            for q2, x in r.items():
                if q2 == q: continue
                y = (rk.get(q2, fmpz_poly([])) - f * x) % A.Phi
                if y != 0: rk[q2] = y; col[q2].add(k)
                elif q2 in rk: del rk[q2]; col[q2].discard(k)
            del rk[q]
            if not rk: alive.discard(k)
        for q2 in r: col[q2].discard(i)
        alive.discard(i); del col[q]; npiv += 1
    cols = sorted(col); n = len(cols)
    need(all(set(rows[i]) <= set(cols) for i in alive), "rows outside columns")
    print("(b) pivots %d, remaining %d x %d" % (npiv, n, len(alive)), flush=True)
    out = {"T": T, "npiv": npiv, "cols": cols, "rows": {str(i): {str(q): [int(v) for v in rows[i][q].coeffs()] for q in rows[i]} for i in alive}}
    g = 0
    if n > 0:
        cand = sorted(alive, key=lambda i: (sum(A.tr(e) for e in rows[i].values()), i))
        l0 = next(v for v in range(N * 1000 + 1, 10 ** 9, N) if isprime(v))
        w0 = next(pow(a_, (l0 - 1) // N, l0) for a_ in range(2, l0) if pow(pow(a_, (l0 - 1) // N, l0), N // F.p, l0) != 1)
        ci = {q: t for t, q in enumerate(cols)}
        def image(i):
            v = [0] * n
            for q, e in rows[i].items(): v[ci[q]] = int(e(w0)) % l0
            return v
        # independence by an explicit rank computation in PARI (matrank over F_l0) instead of incremental echelon form
        blocks = []; unused = list(cand); nsets = int(opt.get("--sets", 1))
        while len(blocks) < nsets and len(unused) >= n:
            chosen = []; rest = []; basis = []
            for i in unused:
                if len(chosen) == n: rest.append(i); continue
                v = image(i)
                Mt = pari.matrix(len(basis) + 1, n, [x for b in basis + [v] for x in b]) * pari.Mod(1, l0)
                if int(pari.matrank(Mt)) == len(basis) + 1: basis.append(v); chosen.append(i)
                else: rest.append(i)
            if len(chosen) < n: break
            blocks.append(chosen); unused = rest
        print("(c) %d sets" % len(blocks), flush=True)
        out["blocks"] = blocks; out["values"] = []
        for blk in blocks:
            D = nm_det_indep(F, A, [[rows[i].get(q, fmpz_poly([])) for q in cols] for i in blk])
            out["values"].append(str(D)); g = math.gcd(g, D)
            print("(c) |Nm det| %s; gcd %s" % (str(D) if D < 10 ** 30 else "has %d digits" % len(str(D)), g if g < 10 ** 30 else "big"), flush=True)
            q_ = g
            while q_ and q_ % F.p == 0: q_ //= F.p
            if g and q_ == 1: break
    else: g = 1
    q_ = g
    while q_ and q_ % F.p == 0: q_ //= F.p
    out["gcd"] = str(g)
    print("AUDIT VERDICT:", "PASS" if g and q_ == 1 else "FAIL", "(T %d primes, gcd %s)" % (len(T), g if g < 10 ** 30 else "big"))
    if "--json" in opt: open(opt["--json"], "w").write(json.dumps(out))

# ---------------- step (c), independent
def coef_bound(F, mat):
    """Upper bound B with |c_a(det mat)| <= B for all a: from the complex embeddings zeta_N -> exp(2 pi i k/N), k in (Z/N)^*,
    Hadamard per embedding (arb balls), Tr(d conj d) = sum_k |s_k(d)|^2, and sum_a c_a^2 <= Tr(d conj d)/p^(n-1)."""
    ctx.prec = 128; N = F.N; tot = arb(0)
    for k in range(1, N):
        if k % F.p == 0: continue
        z = acb(arb(2 * k) / N).exp_pi_i()
        zp = [acb(1)]
        for _ in range(F.phi): zp.append(zp[-1] * z)
        pr = arb(1)
        for row in mat:
            s = arb(0)
            for e in row:
                co = [int(v) for v in e.coeffs()]
                if not co: continue
                val = acb(0)
                for a_, c in enumerate(co):
                    if c: val += c * zp[a_]
                s += abs(val) ** 2
            pr *= s
        tot += pr
    S = tot / F.m                                  # >= sum c_a^2
    up = int(S.upper().floor().unique_fmpz()) + 1 if S.upper().is_finite() else None
    need(up is not None, "bound")
    return math.isqrt(up) + 1

def inert_primes(F, start):
    l = start
    while True:
        l -= 1
        if l % F.p == 0: continue
        if int(pari.znorder(pari.Mod(l, F.p * F.p))) != F.p * (F.p - 1): continue
        if not isprime(l): continue
        yield l

def det_mod_inert(F, mat, l):
    P = pari.Mod(1, l) * F.PhiN
    need(bool(pari.polisirreducible(P)), "Phi_N not irreducible mod l")
    t = pari.ffgen(P, 'x')
    n = len(mat)
    ent = []
    for row in mat:
        for e in row:
            co = [int(v) for v in e.coeffs()]
            ent.append(pari.subst(pari.Pol(list(reversed(co)) if co else [0], 'x'), 'x', t) if co else 0 * t)
    Mt = pari.matrix(n, n, ent)
    d = pari.matdet(Mt)
    pol = pari("(a)->a.pol")(d)
    co = [int(pari.lift(pari.polcoef(pol, a_, 'x'))) % l for a_ in range(F.phi)]
    return co

def nm_det_indep(F, A, mat):
    B = coef_bound(F, mat)
    gen = inert_primes(F, 2 ** 61); mod = 1; res = [0] * F.phi; k = 0
    while mod <= 2 * B:
        l = next(gen); co = det_mod_inert(F, mat, l); k += 1
        res = [r + mod * ((c - r) * pow(mod, -1, l) % l) for r, c in zip(res, co)]; mod *= l
    res = [r - mod if r > mod // 2 else r for r in res]
    need(all(abs(r) <= B for r in res), "coefficient above own bound")
    l = next(gen); co = det_mod_inert(F, mat, l)                   # one more prime as a consistency check
    need([r % l for r in res] == co, "extra inert prime disagrees")
    d = pari.Pol(list(reversed(res)), 'x')
    D = abs(int(pari.polresultant(F.PhiN, d))) if any(res) else 0
    print("    own bound %d bits, %d inert primes (+1 check), max |c_a| %d bits" % (B.bit_length(), k, max(abs(r) for r in res).bit_length()), flush=True)
    return D

if __name__ == "__main__": main()
