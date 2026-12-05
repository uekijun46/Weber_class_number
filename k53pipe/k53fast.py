# Shared helpers for fexport.py and closure.py (search side; nothing here is a proof).
# Relation pickles (k53post.py / span_search_c.py format): list of (c, [(i, a), ...], |N|, lp), lp None, int or tuple.
import pickle, glob
import numpy as np

def load(files):
    """Concatenate the relation lists in the order used by span_export.py (sorted file names)."""
    rels = []
    for fn in sorted(files): rels += pickle.load(open(fn, "rb"))
    return rels

def lps(lp): return () if lp is None else ((lp,) if isinstance(lp, int) else tuple(lp))

def split_primes(p, Y):
    """Primes q < Y with q != p and q^(p-1) = 1 mod p^2 (same list as span_export.py's fb), increasing."""
    s = np.ones(Y, dtype=bool); s[:2] = False
    for i in range(2, int(Y ** .5) + 1):
        if s[i]: s[i * i::i] = False
    M = p * p
    return [int(q) for q in np.nonzero(s)[0] if q != p and pow(int(q), p - 1, M) == 1]

def lp_labels(rel, p):
    """The large primes of a relation that divide |N| (a subset of the primes span_export.py puts into the row)."""
    x = rel[2]
    return [l for l in lps(rel[3]) if l != p and x % l == 0]

def strip_p_lp(x, lp, p):
    """Same order as span_export.factor: divide out p, then each large prime (repeatedly).  Returns (rest, fac dict)."""
    fac = {}
    for r in [p] + list(lps(lp)):
        while x % r == 0: x //= r; fac[r] = fac.get(r, 0) + 1
    return x, fac

class FBDivisors:
    """Which factor-base primes divide each of many integers: residues by numpy, 32-bit limbs, Horner modulo every q < 2^20."""
    def __init__(self, fb, chunk=2048):
        self.fb = np.array(fb, dtype=np.int64); self.chunk = chunk
        if len(fb) and int(self.fb.max()) >= (1 << 31): raise ValueError("factor-base primes must be < 2^31")
    def divisors(self, ys):
        """ys: list of positive ints.  Yields, per y, the array of fb primes dividing y."""
        fb = self.fb
        for s in range(0, len(ys), self.chunk):
            part = ys[s:s + self.chunk]
            L = max(1, max((y.bit_length() + 31) // 32 for y in part))
            # limbs, most significant first
            lim = np.zeros((len(part), L), dtype=np.int64)
            for r, y in enumerate(part):
                b = y.to_bytes(4 * L, "big")
                lim[r] = np.frombuffer(b, dtype=">u4").astype(np.int64)
            res = np.zeros((len(part), len(fb)), dtype=np.int64)
            for l in range(L):
                res <<= 32; res |= lim[:, l:l + 1]; np.remainder(res, fb, out=res)
            hit = res == 0
            for r in range(len(part)): yield fb[hit[r]]

def factor_fb(ys, fbd):
    """Complete factorizations over the factor base: list of dicts, or None where y has another prime factor."""
    out = []
    for y, qs in zip(ys, fbd.divisors(ys)):
        fac = {}
        for q in qs.tolist():
            k = 0
            while y % q == 0: y //= q; k += 1
            fac[q] = k
        out.append(fac if y == 1 else None)
    return out

# ---------- removal (2-core) on a row/column incidence, numpy ----------
def _incidence(sets):
    rows = np.repeat(np.arange(len(sets), dtype=np.int64), [len(s) for s in sets])
    labs = np.fromiter((q for s in sets for q in s), dtype=np.int64, count=len(rows))
    u, cols = np.unique(labs, return_inverse=True)
    return rows, cols.astype(np.int64), u

def core_singleton(sets, alive=None):
    """Largest subset of rows in which every label occurs >= 2 times (iterated singleton removal).  Returns bool mask."""
    n = len(sets); rows, cols, u = _incidence(sets)
    alive = np.ones(n, dtype=bool) if alive is None else alive.copy()
    while True:
        m = alive[rows]; cnt = np.bincount(cols[m], minlength=len(u))
        bad = m & (cnt[cols] < 2)
        if not bad.any(): return alive
        alive[rows[bad]] = False

def core_smax(sets, alive=None):
    """span_export.py's filter: singleton removal, and removal of two rows that are the only rows of two (or more) labels;
    repeated.  The result is the largest subset S such that every label occurs >= 2 times in S and no two labels occur
    exactly in the same two rows of S (this property is closed under unions, so the iterated removal reaches it from any
    order of steps).  Returns bool mask."""
    n = len(sets); rows, cols, u = _incidence(sets)
    alive = np.ones(n, dtype=bool) if alive is None else alive.copy()
    while True:
        while True:
            m = alive[rows]; cnt = np.bincount(cols[m], minlength=len(u))
            bad = m & (cnt[cols] < 2)
            if not bad.any(): break
            alive[rows[bad]] = False
        m = alive[rows] & (cnt[cols] == 2)
        if not m.any(): return alive
        r2, c2 = rows[m], cols[m]
        o = np.lexsort((r2, c2)); r2, c2 = r2[o], c2[o]          # each label: its two rows, consecutive, smaller first
        a, b = r2[0::2], r2[1::2]
        key = a * n + b
        ku, kc = np.unique(key, return_counts=True)
        badkeys = ku[kc >= 2]
        if len(badkeys) == 0: return alive
        alive[badkeys // n] = False; alive[badkeys % n] = False
