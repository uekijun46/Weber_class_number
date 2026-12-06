#!/usr/bin/env python3
"""Step (c) of span_n.py for the layer K = k_{p^n}, at scale: |Nm det C| for square submatrices C over A = Z[x]/(Phi_N),
N = p^n, by residues modulo auxiliary primes l = 1 mod N, split over ranges of l (one file per range), then CRT.

Mathematics (span_n.py, step (c)).  Let C be an n x n matrix over A (n rows of the module after step (b)), d = det C in A.
The rows of C generate a submodule of A^n of index |Nm(d)| if d != 0 (Nm: norm of Q(zeta_N)/Q); the module L of step (b)
contains them, so [A^n : L] divides |Nm(d)| for every such C, hence divides the gcd over several C.

Evaluation.  l prime, l = 1 mod N, w of order N mod l (w = a^((l-1)/N) for the first a >= 2 with w^(N/p) != 1; checked
w^N = 1, w^(N/p) != 1).  For k in U = {1 <= k < N, p not dividing k} (ascending; |U| = phi(N)), x -> w^k is a ring map
A -> F_l (w^k is a root of x^N - 1 but not of x^(N/p) - 1, so of Phi_N).  Hence det(C(w^k)) = d(w^k) mod l, and
  prod_{k in U} d(w^k) = Nm(d) mod l,                                                                    (norm mode)
and, since the phi(N) points w^k are distinct, the coefficients of d = sum_{a<phi} c_a x^a modulo l are V^(-1) (d(w^k))_k
with the Vandermonde matrix V[k][a] = w^(k a) (invertible mod l).                                          (elem mode)
A residue file stores ALL phi(N) values det C(w^k) mod l for each l, so both modes use the same files.

Bounds (integer arithmetic only; rounding upward).
  norm mode (span_n.py's bound, same formula): t_i = sum_j Tr(e_ij conj e_ij), Tr(e conj e) = N sum c_a^2 - m sum_r S_r^2,
     m = p^(n-1), S_r = sum_{a = r mod m} c_a;  |Nm d| <= isqrt(prod(t_i)^phi // phi^(n phi) + 1) + 1 =: Bn.
  elem mode: |c_a| <= isqrt((p-1) U) + 1 =: Bc,  U = prod_i sum_j L1(e_ij)^2,  L1(e) = sum_a |c_a(e)|.
     Proof: every embedding s of Q(zeta_N) has |s(e)| <= L1(e); Hadamard: |s(d)|^2 <= prod_i sum_j |s(e_ij)|^2 <= U.
     So Tr(d conj d) = sum_s |s(d)|^2 <= phi U.  On the other hand Tr(d conj d) = N sum c_a^2 - m sum_r S_r^2 (from
     Tr(zeta^t) = phi, -m, 0 for t = 0; m | t, t != 0; otherwise, |t| < phi < N), and each class r mod m contains exactly
     p-1 of the exponents a < phi = (p-1) m, so S_r^2 <= (p-1) sum_{a = r} c_a^2 (Cauchy-Schwarz) and
     Tr(d conj d) >= (N - (p-1) m) sum c_a^2 = m sum c_a^2.  Hence c_a^2 <= sum c^2 <= phi U / m = (p-1) U.
     Then |Nm d| = |Res(Phi_N, d)| (Phi_N monic) is computed exactly by FLINT (fmpz_poly.resultant).
  CRT: the first K primes with prod l > 2 * bound; the symmetric residue is the value.  Checks (audit of det_np.py, B1):
     |value| <= bound (every coefficient in elem mode), and E extra primes (indices K .. K+E-1, default 4, from the files or
     computed here) must agree with the value (elem mode: all phi(N) evaluations; norm mode: the product).

Exactness of the residues (l < 2^47).  Entries e = sum_a c_a x^a (a < phi).  W[a][k] = w^(k a) mod l < 2^47 is split into
16-bit limbs W = W0 + 2^16 W1 + 2^32 W2 (W0, W1 < 2^16, W2 < 2^15).  Two exact float64 paths (every partial sum of a dot
product of length phi is at most the sum of the absolute values of its terms, so it is an integer of absolute value < 2^53,
and float64 represents it exactly whatever the summation order or blocking of BLAS, with or without FMA):
  small path, all |c_a| < 2^SB with phi (2^SB - 1)(2^16 - 1) < 2^53 (SB = 30 for phi <= 128; computed and checked):
     G_u = c . W_u exact, then value = ((G2 mod l) 2^16 mod l + G1 mod l) 2^16 mod l + G0 mod l  (mod l).
  big path, otherwise: r = c mod l in [0, l) (numpy int64 if |c| < 2^62, else Python), split r = r0 + 2^16 r1 + 2^32 r2;
     G_tu = r_t . W_u with phi (2^16 - 1)^2 < 2^53 (checked); S_s = sum_{t+u=s} (G_tu mod l); Horner in 2^16 over s = 4..0.
  int64 bounds in the Horner steps: x < l < 2^47 so x * 2^16 < 2^63; then (x 2^16 mod l) + y < 2^49 for y < 2^48.
Determinants mod l: FLINT nmod_mat.det (exact).  Interpolation: nmod_mat inverse of V (exact).

Commands (DUMP: the .npz written by span_fast_n.py --dump; its SHA-256 ties residues to it):
  python3 det_np_n.py DUMP info [sets]               -- n, the sets, bounds and primes needed in both modes
  python3 det_np_n.py DUMP res b k0 k1 OUT           -- residues of set b for the aux primes k0 <= k < k1 (phi values each)
  python3 det_np_n.py DUMP combine b [--mode elem|norm] [--extra E] RES...   -- CRT, checks, writes nmdet_<hash>_set<b>.txt
  python3 det_np_n.py DUMP missing b [--mode elem|norm] RES...               -- index ranges not covered
  python3 det_np_n.py DUMP gcd COMBINED...           -- gcd of the |Nm det|; exit 0 iff it is 1 or a power of p (PASS)
                                                        (trusts the combined files; for the record use final)
  python3 det_np_n.py DUMP final [--cert CERT] [--mode m] [--extra E] RES...   -- combine of every set with residue files +
                                                        gcd, in one process; exit 0 iff the gcd is 1 or a power of p.  The PASS
                                                        statement is printed only with --cert; the SHA-256 of CERT must be
                                                        the one in the dump; the dump itself must be rebuilt from CERT by
                                                        span_fast_n.py --dump and compared (audit B2).
  combine and final recompute FRESH = 2 residues from the matrix at indices not in the files (audit B1).
No assert is used; every check raises SystemExit("FAILED: ...") (exit status 1).
"""
import sys, os, math, json, hashlib, time
import numpy as np
from flint import fmpz, fmpz_poly, nmod_mat
if hasattr(sys, "set_int_max_str_digits"): sys.set_int_max_str_digits(0)

def need(c, msg):
    if not c: raise SystemExit("FAILED: " + msg)

def is_prime(x): return x > 1 and bool(fmpz(x).is_prime())

FRESH = 2                      # audit B1: residues recomputed from the matrix in combine/final (not taken from files)
LBITS = 47                     # auxiliary primes l < 2^47 (see the int64 bounds in the header)
F53 = 2 ** 53

class Layer:
    """A = Z[x]/(Phi_N), N = p^n; U = units mod N ascending; auxiliary primes l = 1 mod N below 2^47."""
    def __init__(self, p, nl):
        need(is_prime(p) and p > 2 and nl >= 1, "field")
        self.p, self.nl = p, nl; self.N = N = p ** nl; self.m = p ** (nl - 1); self.ph = (p - 1) * self.m
        self.us = [k for k in range(1, N) if k % p]; need(len(self.us) == self.ph, "units mod N")
        self.Phi = fmpz_poly([1 if k % self.m == 0 else 0 for k in range(N - self.m + 1)])
        need(self.Phi == fmpz_poly.cyclotomic(N), "Phi_N")
        self._l = (2 ** LBITS // N) * N + 1; self._aux = []; self._vinv = {}
        # small path: largest SB with ph (2^SB - 1)(2^16 - 1) < 2^53
        SB = 0
        while self.ph * (2 ** (SB + 1) - 1) * (2 ** 16 - 1) < F53: SB += 1
        self.SB = SB
        need(self.ph * (2 ** 16 - 1) ** 2 < F53, "big path bound")
    def aux(self, k):                                   # the k-th auxiliary prime (l, w); l decreasing from 2^47
        N, p = self.N, self.p
        while len(self._aux) <= k:
            l = self._l
            while True:
                l -= N
                if is_prime(l): break
            self._l = l
            w = next(pow(a, (l - 1) // N, l) for a in range(2, 500) if pow(pow(a, (l - 1) // N, l), N // p, l) != 1)
            need(pow(w, N, l) == 1 and pow(w, N // p, l) != 1 and l % N == 1 and l < 2 ** LBITS, "root of unity")
            self._aux.append((l, w))
        return self._aux[k]
    def nprimes(self, bound):                           # least K with prod_{k<K} l_k > 2 bound  (loop of span_n.py)
        mod = fmpz(1); K = 0; b2 = 2 * fmpz(bound)
        while mod <= b2: mod *= self.aux(K)[0]; K += 1
        return K
    def tr(self, co):                                   # Tr(e conj e), e = sum c_a x^a (Python ints)
        S = [0] * self.m
        for a, v in enumerate(co): S[a % self.m] += v
        return self.N * sum(v * v for v in co) - self.m * sum(v * v for v in S)
    def wpow(self, l, w):
        wp = [1] * self.N
        for t in range(1, self.N): wp[t] = wp[t - 1] * w % l
        return wp
    def vinv(self, l, w):                               # V^(-1) mod l, V[i][a] = w^(us[i] a)
        if l not in self._vinv:
            wp = self.wpow(l, w); ph = self.ph
            V = nmod_mat(ph, ph, [wp[(k * a) % self.N] for k in self.us for a in range(ph)], l)
            self._vinv[l] = V.inv()
        return self._vinv[l]

class Mat:
    """An n x n matrix over A in sparse form: entries (rpos[t], cpos[t]) with coefficient vector t.
    co64: int64 array (nnz, ph) when every |c| < 2^62, else None and cobig: list of lists of Python ints."""
    def __init__(self, n, ph, rpos, cpos, co64=None, cobig=None):
        self.n, self.ph = n, ph; self.rpos = np.asarray(rpos, dtype=np.int64); self.cpos = np.asarray(cpos, dtype=np.int64)
        self.co64, self.cobig = co64, cobig
        nnz = len(self.rpos)
        need(len(self.cpos) == nnz and (co64 is None or co64.shape == (nnz, ph)) and (cobig is None or len(cobig) == nnz), "Mat shape")
        need((co64 is None) != (cobig is None), "Mat coefficients")
        need(nnz == 0 or (self.rpos.min() >= 0 and self.rpos.max() < n and self.cpos.min() >= 0 and self.cpos.max() < n), "Mat positions")
        need(len(set(zip(self.rpos.tolist(), self.cpos.tolist()))) == nnz, "Mat: repeated position")
        if co64 is not None:
            # audit C1: np.abs(-2^63) overflows, so check both ends before taking absolute values
            need(nnz == 0 or (int(co64.min()) > -2 ** 62 and int(co64.max()) < 2 ** 62), "int64 coefficients")
            self.maxabs = int(np.abs(co64).max()) if nnz else 0
        else:
            self.maxabs = max((abs(v) for c in cobig for v in c), default=0)
    def coeffs(self, t):                                # coefficient list of entry t (Python ints)
        return [int(v) for v in (self.co64[t] if self.co64 is not None else self.cobig[t])]
    def row_entries(self):                              # per row: list of entry indices
        out = [[] for _ in range(self.n)]
        for t, r in enumerate(self.rpos.tolist()): out[r].append(t)
        return out

def bounds(L, M):
    """(Bn, Bc): the norm bound of span_n.py and the coefficient bound of the elem mode (see the header); Bn = None if a
    row is zero (span_n.py skips such sets).  Exact integers (fmpz)."""
    ts = [0] * M.n; u = [0] * M.n
    for t in range(len(M.rpos)):
        co = M.coeffs(t); r = int(M.rpos[t])
        ts[r] += L.tr(co); s = sum(abs(v) for v in co); u[r] += s * s
    if min(ts) == 0: return None, None
    num = fmpz(math.prod(ts)) ** L.ph; den = fmpz(L.ph) ** (M.n * L.ph)
    Bn = (num // den + 1).isqrt() + 1                   # = math.isqrt(num//den+1)+1 of span_n.py
    Bc = (fmpz(L.p - 1) * fmpz(math.prod(u))).isqrt() + 1
    return Bn, Bc

def _limbs16(x):                                        # x: int64 array of values in [0, 2^48): three 16-bit limbs
    return (x & 0xFFFF), ((x >> 16) & 0xFFFF), (x >> 32)

def eval_entries(L, M, l, w, ks, chunk=50000):
    """values e_t(w^us[k]) mod l for every entry t and every k in ks (indices into us): int64 array (nnz, len(ks))."""
    ph, N = L.ph, L.N; wp = L.wpow(l, w)
    W = np.array([[wp[(L.us[k] * a) % N] for k in ks] for a in range(ph)], dtype=np.int64)   # (ph, g), < l < 2^47
    need(int(W.max()) < 2 ** 47 and int(W.min()) >= 0, "W range")
    W0, W1, W2 = [x.astype(np.float64) for x in _limbs16(W)]
    nnz = len(M.rpos); out = np.empty((nnz, len(ks)), dtype=np.int64)
    small = M.co64 is not None and M.maxabs < 2 ** L.SB
    for s0 in range(0, nnz, chunk):
        s1 = min(nnz, s0 + chunk)
        if small:
            # |c| < 2^SB, W_u < 2^16: every partial sum < ph 2^SB 2^16 <= 2^53 (SB chosen so): exact
            Cf = M.co64[s0:s1].astype(np.float64)
            G = [np.mod((Cf @ Wu).astype(np.int64), l) for Wu in (W0, W1, W2)]
            x = G[2]
            x = np.mod(np.mod(x << 16, l) + G[1], l)
            x = np.mod(np.mod(x << 16, l) + G[0], l)
        else:
            if M.co64 is not None: R = np.mod(M.co64[s0:s1], l)          # floor mod: in [0, l)
            else: R = np.array([[v % l for v in M.cobig[t]] for t in range(s0, s1)], dtype=np.int64)
            need(int(R.min()) >= 0 and int(R.max()) < l, "residue range")
            Rl = [x.astype(np.float64) for x in _limbs16(R)]
            S = [None] * 5
            for ti, Rt in enumerate(Rl):
                for ui, Wu in enumerate((W0, W1, W2)):
                    g = np.mod((Rt @ Wu).astype(np.int64), l)    # every partial sum < ph 2^32 < 2^53: exact
                    S[ti + ui] = g if S[ti + ui] is None else np.mod(S[ti + ui] + g, l)
            x = S[4]
            for sidx in (3, 2, 1, 0): x = np.mod(np.mod(x << 16, l) + S[sidx], l)
        out[s0:s1] = x
    return out

def residues(L, M, l, w, group=25):
    """[det C(w^k) mod l for k in us] (ph values)."""
    n = M.n; vals = [0] * L.ph
    for g0 in range(0, L.ph, group):
        ks = list(range(g0, min(L.ph, g0 + group)))
        ev = eval_entries(L, M, l, w, ks)
        D = np.zeros((len(ks), n, n), dtype=np.int64)
        D[:, M.rpos, M.cpos] = ev.T
        for j, k in enumerate(ks):
            vals[k] = int(nmod_mat(D[j].tolist(), l).det())          # nested lists: a little faster to build
        del D, ev
    return vals

def eval_poly_mod(L, co, l, w):                         # [d(w^k) mod l for k in us], d with Python coefficients co
    wp = L.wpow(l, w); cr = [c % l for c in co]
    return [sum(c * wp[(k * a) % L.N] for a, c in enumerate(cr)) % l for k in L.us]

def crt_list(pairs):
    """CRT of [(r, l)] with distinct primes l: (r mod prod, prod), balanced product tree (Python ints)."""
    if len(pairs) == 1: return pairs[0]
    h = len(pairs) // 2; r1, m1 = crt_list(pairs[:h]); r2, m2 = crt_list(pairs[h:])
    return r1 + m1 * ((r2 - r1) * pow(m1, -1, m2) % m2), m1 * m2

def crt_vec(vals_by_prime, ls):
    """componentwise CRT of vectors: vals_by_prime[k][a] mod ls[k] -> list over a of (r, prod)"""
    d = len(vals_by_prime[0]); out = []
    for a in range(d): out.append(crt_list([(vals_by_prime[k][a], ls[k]) for k in range(len(ls))]))
    return out

def fresh_indices(res, k0, cnt):                        # the first cnt indices >= k0 that are not in res
    out = []; k = k0
    while len(out) < cnt:
        if k not in res: out.append(k)
        k += 1
    return out

def combine_values(L, M, res, mode, E, Bn, Bc, log=None, fresh=0):
    """res: dict k -> (l, w, list of ph values).  Returns (D, coeffs or None, K).  Checks: all indices 0..K-1 present,
    (l, w) = aux(k), |value| <= bound, the E extra primes K..K+E-1 agree (computed here when not in res), and (audit B1)
    `fresh` further residues, computed HERE from the matrix M at the first indices >= K+E that are not in res, agree with
    the value.  The fresh check ties the value to M itself: a set of residue lines that is consistent but belongs to another
    matrix (another set, an older dump, a forged file) disagrees with M at a fresh prime unless the two values agree modulo
    that prime (for elem mode: all phi(N) evaluations must agree)."""
    need(mode in ("elem", "norm"), "mode")
    bound = Bc if mode == "elem" else Bn
    K = L.nprimes(bound)
    missing = [k for k in range(K) if k not in res]
    need(not missing, "missing indices %s" % missing[:10])
    for k in range(K + E):
        if k in res: need(res[k][:2] == L.aux(k), "wrong prime/root at index %d" % k)
    ls = [L.aux(k)[0] for k in range(K)]
    # Detection guarantee: let S be the set of wrong residue lines among the K + E used.  The difference delta between the
    # CRT result and the true value (|delta| <= 2 bound, coefficientwise in elem mode) is divisible by every correct prime,
    # whose product is >= lmin^(K + E - |S|).  If |S| <= E - 1 and lmin^(K+1) > 2 bound, then delta = 0, i.e. the CRT
    # result is the true value or a check fails.  (So up to E - 1 wrong lines can never produce a wrong value.)
    lmin = min(L.aux(k)[0] for k in range(K + E))
    need(fmpz(lmin) ** (K + 1) > 2 * fmpz(bound), "detection condition lmin^(K+1) > 2 bound")
    if mode == "norm":
        pr = []
        for k in range(K):
            l = ls[k]; v = 1
            for x in res[k][2]: v = v * x % l
            pr.append((v, l))
        r, mod = crt_list(pr)
        need(mod > 2 * bound, "modulus")
        if r > mod // 2: r -= mod
        need(abs(r) <= bound, "the CRT value exceeds the bound (a wrong residue)")
        for k in range(K, K + E):
            l, w = L.aux(k)
            vals = res[k][2] if k in res else residues(L, M, l, w)
            v = 1
            for x in vals: v = v * x % l
            need(r % l == v, "extra residue at index %d disagrees with the CRT value" % k)
        for k in fresh_indices(res, K + E, fresh):
            l, w = L.aux(k); v = 1
            for x in residues(L, M, l, w): v = v * x % l
            need(r % l == v, "fresh residue at index %d (computed from the matrix) disagrees" % k)
        return abs(fmpz(r)), None, K
    # elem mode: coefficients mod l by interpolation, CRT per coefficient
    cm = []
    for k in range(K):
        l, w = L.aux(k)
        Vi = L.vinv(l, w); vals = nmod_mat(L.ph, 1, res[k][2], l)
        cm.append([int(x) for x in (Vi * vals).entries()])
    cr = crt_vec(cm, ls); co = []
    for r, mod in cr:
        need(mod > 2 * bound, "modulus")
        if r > mod // 2: r -= mod
        need(abs(r) <= bound, "a CRT coefficient exceeds the bound (a wrong residue)")
        co.append(r)
    for k in range(K, K + E):
        l, w = L.aux(k)
        vals = res[k][2] if k in res else residues(L, M, l, w)
        need(eval_poly_mod(L, co, l, w) == [int(x) % l for x in vals], "extra residue at index %d disagrees with the CRT value" % k)
    for k in fresh_indices(res, K + E, fresh):
        l, w = L.aux(k)
        need(eval_poly_mod(L, co, l, w) == [int(x) % l for x in residues(L, M, l, w)], "fresh residue at index %d (computed from the matrix) disagrees" % k)
    d = fmpz_poly(co)
    D = abs(d.resultant(L.Phi)) if not d.is_zero() else fmpz(0)
    return fmpz(D), co, K

def nm_det(L, M, mode="elem", E=2, log=None):
    """|Nm det| of M computed in one process (all residues here).  Returns (D, K) or (None, 0) for a zero row."""
    Bn, Bc = bounds(L, M)
    if Bn is None: return None, 0
    K = L.nprimes(Bc if mode == "elem" else Bn); res = {}
    t0 = time.time()
    for k in range(K + E):
        l, w = L.aux(k); res[k] = (l, w, residues(L, M, l, w))
        if log and (k + 1) % 50 == 0: log("   [(c) %d of %d auxiliary primes, %.2f s each]" % (k + 1, K + E, (time.time() - t0) / (k + 1)))
    D, co, K2 = combine_values(L, M, res, mode, E, Bn, Bc)
    need(K2 == K, "K")
    return D, K

# ---------------------------------------------------------------- dump files
def sha256_file(fn):
    h = hashlib.sha256()
    with open(fn, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""): h.update(b)
    return h.hexdigest()

class Dump:
    def __init__(self, fn):
        self.fn = fn; self.sha = sha256_file(fn); self.h = self.sha[:16]
        z = np.load(fn, allow_pickle=False)
        self.meta = json.loads(str(z["meta"]))
        need(self.meta.get("format") == "span_fast_n dump 1", "dump format")
        self.L = Layer(self.meta["p"], self.meta["n"])
        self.cols = z["cols"]; self.rowid = z["rowid"]; self.rptr = z["rptr"]; self.ecol = z["ecol"]
        self.co64 = z["coef"] if "coef" in z.files else None
        self.costr = z["coef_str"] if "coef_str" in z.files else None
        need((self.co64 is None) != (self.costr is None), "dump coefficients")
        self.cand = z["cand"].tolist(); self.blocks = [list(b) for b in z["blocks"].tolist()] if z["blocks"].size else []
        self.T = z["T"]; self.n = len(self.cols)
        need(int(self.meta["ncols"]) == self.n and len(self.rptr) == len(self.rowid) + 1, "dump sizes")
        need(hashlib.sha256(self.T.astype(np.int64).tobytes()).hexdigest() == self.meta["T_sha256"], "T hash")
        self.pos = {int(i): t for t, i in enumerate(self.rowid.tolist())}
    def entries_of(self, i):                            # (column positions, coefficient rows) of row id i
        t = self.pos[i]; a, b = int(self.rptr[t]), int(self.rptr[t + 1])
        if self.co64 is not None: return self.ecol[a:b], self.co64[a:b], None
        return self.ecol[a:b], None, [[int(v) for v in s.split(",")] for s in self.costr[a:b].tolist()]
    def block_mat(self, b):
        need(0 <= b < len(self.blocks), "set %d does not exist (%d sets in the dump)" % (b, len(self.blocks)))
        blk = self.blocks[b]; n = self.n; ph = self.L.ph
        need(len(blk) == n and len(set(blk)) == n, "set size")
        rp, cp, c64, cbig = [], [], [], []
        for r, i in enumerate(blk):
            ec, a64, abig = self.entries_of(i)
            rp += [r] * len(ec); cp += ec.tolist()
            if a64 is not None: c64.append(a64)
            else: cbig += abig
        if self.co64 is not None:
            co = np.concatenate(c64) if c64 else np.zeros((0, ph), dtype=np.int64)
            return Mat(n, ph, rp, cp, co64=co)
        return Mat(n, ph, rp, cp, cobig=cbig)

def read_res(fns, h, b, L):
    """residue files of dump h, set b -> dict k -> (l, w, values).  Checks: one header line first, matching dump and set,
    index range, phi values per line, final newline, no conflicting duplicates."""
    res = {}
    for f in fns:
        txt = open(f).read()
        need(txt.endswith("\n"), "residue file not terminated: " + f)
        lines = txt.split("\n")[:-1]
        need(lines and lines[0].startswith("# det_np_n dump "), "residue file without header: " + f)
        hd = lines[0].split()
        need(len(hd) == 9 and hd[3] == h and hd[4] == "set" and int(hd[5]) == b and hd[6] == "indices" and hd[8] == "values%d" % L.ph,
             "residue file of another dump or set, or a bad header: " + f)
        k0, k1 = [int(v) for v in hd[7].split("..")]
        for line in lines[1:]:
            parts = line.split()
            need(len(parts) == 3 + L.ph, "bad residue line in " + f)
            k, l, w = int(parts[0]), int(parts[1]), int(parts[2]); vals = [int(v) for v in parts[3:]]
            need(0 <= k0 <= k <= k1 <= 10 ** 6 and all(0 <= v < l for v in vals), "index or value out of range in " + f)   # audit C2: bounded index
            need((l, w) == L.aux(k), "wrong prime/root at index %d in %s" % (k, f))
            need(k not in res or res[k][2] == vals, "conflicting residues at index %d" % k)
            res[k] = (l, w, vals)
    return res

def main():
    need(len(sys.argv) >= 3, "usage: det_np_n.py DUMP info|res|combine|missing|gcd ...")
    fn, cmd = sys.argv[1], sys.argv[2]
    D = Dump(fn); L = D.L; h = D.h
    args = sys.argv[3:]
    def opt(name, default):
        if name in args:
            k = args.index(name); v = args[k + 1]; del args[k:k + 2]; return v
        return default
    if cmd == "info":
        nb = len(D.blocks); show = int(args[0]) if args else nb
        print("dump %s (sha256 %s): field k_{%d^%d}, n %d primes, %d rows, %d sets; T %d primes; certificate sha256 %s"
              % (h, D.sha, L.p, L.nl, D.n, len(D.rowid), nb, len(D.T), D.meta["cert_sha256"]))
        for b in range(min(nb, show)):
            M = D.block_mat(b); Bn, Bc = bounds(L, M)
            if Bn is None: print("set %d: a zero row" % b); continue
            print("set %d: nonzero entries %d, max |coefficient| %d bits; norm mode: bound %d bits, %d primes; elem mode: bound %d bits, %d primes"
                  % (b, len(M.rpos), M.maxabs.bit_length(), Bn.bit_length(), L.nprimes(Bn), Bc.bit_length(), L.nprimes(Bc)), flush=True)
    elif cmd == "res":
        need(len(args) == 4, "res b k0 k1 OUT")
        b, k0, k1, out = int(args[0]), int(args[1]), int(args[2]), args[3]
        need(0 <= k0 < k1, "range")
        M = D.block_mat(b)
        with open(out, "w") as f:
            f.write("# det_np_n dump %s set %d indices %d..%d values%d\n" % (h, b, k0, k1 - 1, L.ph))
            for k in range(k0, k1):
                l, w = L.aux(k)
                f.write("%d %d %d %s\n" % (k, l, w, " ".join(str(v) for v in residues(L, M, l, w)))); f.flush()
    elif cmd in ("combine", "missing"):
        mode = opt("--mode", "elem"); E = int(opt("--extra", "4"))
        need(mode in ("elem", "norm") and E >= 1, "--mode elem|norm, --extra E >= 1")
        b = int(args[0]); files = args[1:]
        M = D.block_mat(b); Bn, Bc = bounds(L, M)
        need(Bn is not None, "zero row in this set")
        K = L.nprimes(Bc if mode == "elem" else Bn)
        res = read_res(files, h, b, L)
        if cmd == "missing":
            out = []; k = 0
            while k < K:
                if k in res: k += 1; continue
                a = k
                while k < K and k not in res: k += 1
                out.append("%d:%d:%d" % (b, a, k))
            print("set %d (%s mode): K %d, have %d, missing ranges: %s" % (b, mode, K, len(set(res) & set(range(K))), " ".join(out) if out else "none"))
            return
        Dv, co, K2 = combine_values(L, M, res, mode, E, Bn, Bc, fresh=FRESH)
        s = str(Dv)
        print("set %d (%s mode): |Nm det| %s (%d primes, %d extra residues agree)" % (b, mode, "= 0" if Dv == 0 else "has %d digits" % len(s), K2, E))
        outf = "nmdet_%s_set%d_%s.txt" % (h, b, mode)
        with open(outf, "w") as f:
            f.write("# det_np_n combined dump %s set %d mode %s primes %d extra %d\n%s\n" % (h, b, mode, K2, E, s))
            if co is not None: f.write(" ".join(str(c) for c in co) + "\n")
        print("written", outf)
    elif cmd == "final":
        # python3 det_np_n.py DUMP final [--mode elem|norm] [--extra E] RES...: combine every set that has residue files
        # (files are grouped by the set in their header) and the gcd, in one process (no combined files are trusted)
        mode = opt("--mode", "elem"); E = int(opt("--extra", "4")); need(mode in ("elem", "norm") and E >= 1, "--mode, --extra")
        cert = opt("--cert", None)   # audit B2: without --cert no statement about principal ideals is printed
        if cert is not None:
            need(sha256_file(cert) == D.meta["cert_sha256"], "the certificate's SHA-256 differs from the one recorded in the dump")
        byset = {}
        for f in args:
            hd = open(f).readline().split()
            need(len(hd) == 9 and hd[:3] == ["#", "det_np_n", "dump"] and hd[3] == h, "residue file of another dump or without header: " + f)
            byset.setdefault(int(hd[5]), []).append(f)
        need(byset, "no residue files")
        g = fmpz(0)
        for b in sorted(byset):
            M = D.block_mat(b); Bn, Bc = bounds(L, M); need(Bn is not None, "zero row in set %d" % b)
            Dv, co, K2 = combine_values(L, M, read_res(byset[b], h, b, L), mode, E, Bn, Bc, fresh=FRESH); g = g.gcd(Dv)
            print("set %d (%s mode): |Nm det| %s (%d primes, %d extra residues agree)" % (b, mode, "= 0" if Dv == 0 else "has %d digits" % len(str(Dv)), K2, E), flush=True)
        q = g
        while q != 0 and q % L.p == 0: q //= L.p
        ok = g != 0 and q == 1
        print("gcd over the sets %s: %s" % (sorted(byset), ("= %s" % g) if g < 10 ** 6 else "has %d digits" % len(str(g))))
        if ok and cert is None:
            print("gcd is 1 or a power of p; no --cert given, so no statement about the certificate is made")
        elif ok:
            hyp = "no hypothesis" if L.nl == 1 else "assuming h(k_{%d^j}) = 1 for j < %d" % (L.p, L.nl)
            print("PASS: the gcd is %s; with the dump %s (certificate sha256 %s, T: %d primes, T sha256 %s): the prime ideals above the primes of T are principal (%s%s)."
                  % ("1" if g == 1 else "a power of p", D.sha, D.meta["cert_sha256"], len(D.T), D.meta["T_sha256"], hyp,
                     "" if g == 1 else "; Iwasawa's theorem is used: p does not divide h(K)"))
            print("  (valid only if this dump is the one span_fast_n.py writes from the certificate: rebuild it with --dump and compare the SHA-256 %s)" % D.sha)
        else: print("not (yet) 1 or a power of p")
        sys.exit(0 if ok else 1)
    elif cmd == "gcd":
        g = fmpz(0); seen = set()
        for f in args:
            txt = open(f).read(); need(txt.endswith("\n"), "not terminated: " + f)
            lines = txt.split("\n")[:-1]; hd = lines[0].split()
            need(len(hd) == 13 and hd[:4] == ["#", "det_np_n", "combined", "dump"] and hd[4] == h and hd[5] == "set" and hd[7] == "mode"
                 and hd[8] in ("elem", "norm") and len(lines) in (2, 3), "combined file of another dump or a bad header: " + f)
            seen.add((int(hd[6]), hd[8])); g = fmpz(g).gcd(fmpz(int(lines[1])))
        q = g
        while q != 0 and q % L.p == 0: q //= L.p
        print("gcd over %d values (sets/modes %s): %s" % (len(args), sorted(seen), ("= %s" % g) if g < 10 ** 6 else "has %d digits" % len(str(g))))
        ok = g != 0 and q == 1
        # audit B2: the combined files are trusted here, so no statement about principal ideals is printed (use final)
        print("gcd is 1 or a power of p (trusting the combined files; the record is the output of final)" if ok else "not (yet) 1 or a power of p")
        sys.exit(0 if ok else 1)
    else:
        need(False, "unknown command")

if __name__ == "__main__":
    main()
