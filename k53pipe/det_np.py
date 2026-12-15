"""Step (c) of span_fast.py (= span.py) on a matrix written by span_fast2.py (SPAN_DUMP), split over auxiliary primes.

For the set b of n rows (the same sets, in the same order, as span_fast.py step (c): cand sorted by the trace form, sets
cand[b*n:(b+1)*n]), Nm(det) is an integer with |Nm(det)| <= bound (the same Hadamard-type bound as span_fast.py).  It is
found by CRT from the residues Nm(det) mod l = prod_{e=1}^{p-1} det(M_e) mod l, where l = 1 mod p is prime, w has order p
mod l, and M_e is the matrix of the entries evaluated at x = w^e (an evaluation Z[x]/(Phi_p) -> F_l).  The primes l are
those of span_fast.py's prime31: l < 2^31, l = 1 mod p, decreasing from 2^31; w = a^((l-1)/p) for the first a >= 2 with
a^((l-1)/p) != 1.

The evaluations are a float64 matrix product: entries are reduced mod l (< 2^31) and the powers of w are split into 15/16-bit
halves, so every partial sum is an integer below (p-1) * 2^31 * 2^16 < 2^53 (exact; p = 53: 52 * 2^47, p = 59: 58 * 2^47).  Determinants mod l by FLINT (nmod_mat).

  python3 det_np.py DUMP info                     -- n, the sets, the bound and the number of primes needed per set
  python3 det_np.py DUMP res b k0 k1 OUT          -- residues of set b for the primes with index k0 <= k < k1 (one line each)
  python3 det_np.py DUMP combine b RES...         -- CRT of set b from residue files; prints |Nm det| (digits) and checks
                                                     that every index 0..K-1 is present with K the number needed for 2*bound
  python3 det_np.py DUMP gcd COMBINED...          -- gcd of the combined values; PASS if it is a power of p (not 0)
No assert is used; every check raises SystemExit.
"""
import sys, math, pickle, hashlib
import numpy as np
from flint import nmod_mat, fmpz
if hasattr(sys, "set_int_max_str_digits"): sys.set_int_max_str_digits(0)

def need(c, msg):
    if not c: raise SystemExit("FAIL: " + msg)

def load(fn):
    d = pickle.load(open(fn, "rb")); p = d["p"]; cols = d["cols"]; cand = d["cand"]; rows = d["rows"]
    n = len(cols)
    need(n > 0 and len(cand) >= n, "nothing to do")
    return p, cols, cand, rows, n

def entries(p, row, n):
    """row = (column indices, coefficients): the full row as a list of n coefficient lists (empty list = 0)"""
    idx, co = row; out = [[] for _ in range(n)]
    for k, j in enumerate(idx.tolist()):
        c = [int(v) for v in (co[k].tolist() if hasattr(co, "shape") else co[k])]
        while c and c[-1] == 0: c.pop()
        out[j] = c
    return out

def block(p, cols, cand, rows, n, b):
    blk = cand[b * n:(b + 1) * n]
    need(len(blk) == n, "set %d does not exist" % b)
    ent = [entries(p, rows[i], n) for i in blk]
    ts = [sum(p * sum(v * v for v in e) - sum(e) ** 2 for e in rw) for rw in ent]
    return blk, ent, ts

def bound_of(p, n, ts):
    num = math.prod(ts) ** (p - 1); den = (p - 1) ** (n * (p - 1))
    return math.isqrt(num // den + 1) + 1

def primes31(p, K):
    out = []; l = (2 ** 31 // p) * p + 1
    while len(out) < K:
        l -= p
        while not fmpz(l).is_prime(): l -= p
        w = next(pow(a, (l - 1) // p, l) for a in range(2, 200) if pow(a, (l - 1) // p, l) != 1)
        need(pow(w, p, l) == 1 and w != 1, "root of unity")
        out.append((l, w))
    return out

def nprimes_needed(p, bound):
    K = 0; mod = 1; l = (2 ** 31 // p) * p + 1
    # same count as the CRT loop "while mod <= 2*bound" with the primes of primes31 (computed exactly)
    while mod <= 2 * bound:
        l -= p
        while not fmpz(l).is_prime(): l -= p
        mod *= l; K += 1
    return K

def coeff_array(p, ent, n):
    """entries as an int64 array (n, n, p-1) if they fit, else None (then the residues are reduced in Python)"""
    mx = max((abs(v) for rw in ent for e in rw for v in e), default=0)
    if mx >= 2 ** 62: return None, mx
    A3 = np.zeros((n, n, p - 1), dtype=np.int64)
    for i, rw in enumerate(ent):
        for j, e in enumerate(rw):
            if e: A3[i, j, :len(e)] = e
    return A3, mx

def residue(p, n, A3, ent, l, w):
    need((p - 1) * (2 ** 31) * (2 ** 16) < 2 ** 53, "the float64 evaluation is exact only for p <= 65")
    if A3 is not None: R = np.mod(A3, l)
    else:
        R = np.zeros((n, n, p - 1), dtype=np.int64)
        for i, rw in enumerate(ent):
            for j, e in enumerate(rw):
                for d, v in enumerate(e): R[i, j, d] = v % l
    Rf = R.reshape(n * n, p - 1).astype(np.float64); del R
    V = np.array([[pow(w, e * d, l) for e in range(1, p)] for d in range(p - 1)], dtype=np.int64)   # V[d, e-1] = w^(e d)
    Vh = (V >> 16).astype(np.float64); Vl = (V & 0xffff).astype(np.float64)
    H = Rf @ Vh; np.mod(H, l, out=H)                  # exact: every partial sum is an integer < 2^53
    L = Rf @ Vl; np.mod(L, l, out=L); del Rf
    H *= 65536.0; np.mod(H, l, out=H); H += L; np.mod(H, l, out=H); del L   # all values exact integers < 2^48
    EV = H.astype(np.int64); del H                    # (n*n, p-1), entries in [0, l)
    v = 1
    for e in range(p - 1):
        v = v * int(nmod_mat(n, n, EV[:, e].tolist(), l).det()) % l
    return v

def main():
    fn, cmd = sys.argv[1], sys.argv[2]
    p, cols, cand, rows, n = load(fn)
    h = hashlib.sha256(open(fn, "rb").read()).hexdigest()[:16]
    if cmd == "info":
        nb = len(cand) // n
        print("dump %s: p %d, n %d primes, %d rows, %d sets" % (h, p, n, len(cand), nb))
        for b in range(min(nb, int(sys.argv[3]) if len(sys.argv) > 3 else 4)):
            blk, ent, ts = block(p, cols, cand, rows, n, b)
            if min(ts) == 0: print("set %d: a zero row (skipped, as span_fast.py)" % b); continue
            bd = bound_of(p, n, ts); A3, mx = coeff_array(p, ent, n)
            print("set %d: bound has %d digits, primes needed %d, max |coefficient| %d bits, nonzero entries %d"
                  % (b, len(str(bd)), nprimes_needed(p, bd), mx.bit_length(), sum(1 for rw in ent for e in rw if e)))
    elif cmd == "res":
        b, k0, k1, out = int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), sys.argv[6]
        blk, ent, ts = block(p, cols, cand, rows, n, b)
        need(min(ts) > 0, "zero row in this set")
        A3, mx = coeff_array(p, ent, n)
        ls = primes31(p, k1)
        with open(out, "w") as f:
            f.write("# det_np dump %s set %d indices %d..%d\n" % (h, b, k0, k1 - 1))
            for k in range(k0, k1):
                l, w = ls[k]
                f.write("%d %d %d %d\n" % (k, l, w, residue(p, n, A3, ent, l, w))); f.flush()
    elif cmd == "combine":
        # python3 det_np.py DUMP combine b [--extra E] RES...: CRT from the indices 0..K-1, then |r| <= bound and
        # agreement with E further residues computed here (indices K..K+E-1; default 4) -- audit items B1, B4
        b = int(sys.argv[3]); files = sys.argv[4:]; E = 4
        if files and files[0] == "--extra": E = int(files[1]); files = files[2:]
        blk, ent, ts = block(p, cols, cand, rows, n, b)
        need(min(ts) > 0, "zero row in this set")
        bd = bound_of(p, n, ts); K = nprimes_needed(p, bd); ls = primes31(p, K + E)
        res = {}
        for f in files:
            txt = open(f).read()
            need(txt.endswith("\n"), "residue file not terminated: " + f)
            lines = txt.splitlines()
            need(lines and lines[0].startswith("# det_np dump "), "residue file without header: " + f)
            hd = lines[0].split()
            need(hd[3] == h and int(hd[5]) == b, "residue file of another dump or set: " + f)
            for line in lines[1:]:
                k, l, w, v = map(int, line.split())
                if k >= K + E: continue
                need((l, w) == ls[k], "wrong prime/root at index %d" % k)
                need(res.get(k, v) == v, "conflicting residues at index %d" % k)
                res[k] = v
        missing = [k for k in range(K) if k not in res]
        need(not missing, "missing indices %s" % missing[:10])
        mod = 1; r = 0
        for k in range(K):
            l = ls[k][0]; r = r + mod * ((res[k] - r) * pow(mod, -1, l) % l); mod *= l
        need(mod > 2 * bd, "modulus")
        if r > mod // 2: r -= mod
        need(abs(r) <= bd, "the CRT value exceeds the bound (a wrong residue)")
        A3, mx = coeff_array(p, ent, n)
        for k in range(K, K + E):
            l, w = ls[k]
            v = res[k] if k in res else residue(p, n, A3, ent, l, w)
            need(r % l == v, "extra residue at index %d disagrees with the CRT value" % k)
        D = abs(r)
        print("set %d: |Nm det| %s (%d primes, %d extra residues agree)" % (b, "= 0" if D == 0 else "has %d digits" % len(str(D)), K, E))
        open("nmdet_%s_set%d.txt" % (h, b), "w").write("%s %d %d\n" % (h, b, D))
    elif cmd == "missing":
        # python3 det_np.py DUMP missing b RES...: the index ranges k0:k1 of set b (below K) that no residue file covers
        b = int(sys.argv[3])
        blk, ent, ts = block(p, cols, cand, rows, n, b)
        K = nprimes_needed(p, bound_of(p, n, ts)); have = set()
        for f in sys.argv[4:]:
            lines = open(f).read().splitlines()
            if not lines or not lines[0].startswith("# det_np dump ") or lines[0].split()[3] != h or int(lines[0].split()[5]) != b: continue
            for line in lines[1:]:
                parts = line.split()
                if len(parts) == 4: have.add(int(parts[0]))
        out = []; k = 0
        while k < K:
            if k in have: k += 1; continue
            a = k
            while k < K and k not in have: k += 1
            out.append("%d:%d:%d" % (b, a, k))
        print("set %d: K %d, have %d, missing ranges: %s" % (b, K, len(have & set(range(K))), " ".join(out) if out else "none"))
    elif cmd == "gcd":
        g = 0
        for f in sys.argv[3:]:
            hh, b, D = open(f).read().split(); need(hh == h, "other dump"); g = math.gcd(g, int(D))
        q = g
        while q and q % p == 0: q //= p
        print("gcd %s" % ("= %d" % g if g < 10 ** 6 else "has %d digits" % len(str(g))))
        ok = g != 0 and q == 1
        print("PASS: the gcd is a power of p" if ok else "not (yet) a power of p")
        sys.exit(0 if ok else 1)
    else:
        need(False, "unknown command")

if __name__ == "__main__":
    main()
