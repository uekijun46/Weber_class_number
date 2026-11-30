"""Auditor's implementation of the conditions 1-4 of Proposition C (README_cauchy.md section 3).
Rows are found by FULL ENUMERATION of i in [0, ell) for every kind (no solving of congruences),
so this is a different algorithm from cfg_check.py / cauchy_p.py."""
import numpy as np
from aud_common import kinds, E_reps

def centered(x, m):
    x %= m
    return x - m if 2 * x > m else x

def mulmod_vec(a, i, m):
    """(a * i) mod m for an int a and an int64 array 0 <= i < 2^24, without overflow; python ints if m >= 2^58."""
    assert int(i.max(initial=0)) < 2 ** 24
    a %= m
    if m >= 2 ** 58:
        return np.array([(a * int(x)) % m for x in i], dtype=object)
    x = np.zeros_like(i)
    for sh in (20, 16, 12, 8, 4, 0):
        x = (x * 16 + a * ((i >> sh) & 15)) % m
    return x

def rows_by_enumeration(p, ell, n, s, rows, KD=None, E=None):
    """for each kind: dict row -> set of (i, power), for the rows asked, by enumerating all 0 <= i < ell."""
    N = n + 1 - s; u = N - s; pN = p ** N; pu = p ** u; ps = p ** s
    if KD is None:
        KD = kinds(p, ell, n, s, E)
    rows = sorted(set(rows)); rarr = np.array(rows, dtype=np.int64)
    ii = np.arange(ell, dtype=np.int64)
    out = []
    for eta, A, sg, b0, o in KD:
        r = (mulmod_vec(eta % pu, ii, pu) + (o % pu)) % pu
        hit = ii[np.isin(r, rarr)] if r.dtype != object else [i for i, x in zip(ii, r) if x in set(rows)]
        dd = {rho: set() for rho in rows}
        for i in hit:
            i = int(i)
            e = (o + eta * i) % pN
            assert e % pu in dd
            dd[e % pu].add((i, e // pu))
        out.append(dd)
    return KD, out

def check_C(p, ell, n, s, d, rho0, K, E=None, want_detail=False):
    """returns None if conditions 1-4 hold, else a string naming the failing condition."""
    N = n + 1 - s; u = N - s
    if u < 1:
        return "n < 2s"
    pN = p ** N; pu = p ** u; ps = p ** s
    # condition 1
    if not (1 <= K <= ell):
        return "1: K"
    if d % ell == 0:
        return "1: ell | d"
    rows = [rho0 + t * d for t in range(K)]
    if any(not (0 <= r < pu) for r in rows):
        return "1: row range"
    KD, R = rows_by_enumeration(p, ell, n, s, rows, E=E)
    cols = []; c = 0
    for (eta, A, sg, b0, o), dd in zip(KD, R):
        d_eta = centered(pow(eta, -1, pN) * d, pN)
        base = dd[rho0]
        # condition 2
        for t in range(1, K):
            if dd[rho0 + t * d] != {(i + t * d_eta, m) for (i, m) in base}:
                return "2: rows"
        if base and d_eta % ell == 0:
            return "2: ell | d_eta"
        c += len(base)
        for (i, m) in base:
            y = (-(b0 + ps * i) * pow(ps * d_eta, -1, ell)) % ell
            cols.append((eta, A, sg, b0, i, m, d_eta, y))
    # condition 3
    if c < 1 or K < 2 * c:
        return "3: K < 2c or c = 0"
    # condition 4
    ys = [x[-1] for x in cols]
    if not any(ys.count(y) == 1 for y in set(ys)):
        return "4: no simple pole"
    if want_detail:
        return cols
    return None
