#!/usr/bin/env python3
"""Experiment (2026-11-30, not audited): room for the Cauchy-matrix argument, p = 5.
See NOTES_short_form.md, sections 3 and 5.  For (ell, n): N = n+1-s, u = N-s, rows rho mod 5^u.
Q(T1) = (1 - T1^(iota ell)) H_1(T1) + (1 - T1^ell) T1^kappa H_iota(T1^iota)  has four families of terms
  A: e = i, B: e = i + iota*ell, C: e = kappa + iota*i, D: e = kappa + ell + iota*i   (0 <= i < ell, e mod 5^N).
Rows rho_0 + t*a + k*(-b) (0 <= t < K, k = 0, 1), (a, b) the shortest vector of {(d, d'): d = iota d' mod 5^N}.
"Admissible": along these rows no family changes its number of terms, its carry or its power of theta'.
Output: the largest admissible K and the number of columns (poles); the argument needs K >= 2 * columns.
usage: cauchy5.py ell [nmax] [check]
"""
import sys
import numpy as np
from units3 import params, n0_p5

def setup(ell, n):
    s, f = params(5, ell)
    N = n + 1 - s; u = N - s
    if u < 1:
        return None
    M = 5 ** (n + 1); pN = 5 ** N; pu = 5 ** u; ps = 5 ** s
    iM = pow(2, 5 ** n, M)                       # iota mod M, = 2 mod 5
    iota = iM % pN
    b0 = pow(iM, -1, ps)
    kappa = ((iM * b0 - 1) // ps) % pN
    return s, f, N, u, pN, pu, ps, iota, b0, kappa

def short_vector(iota, pN):
    b = 1
    while True:
        a = iota * b % pN
        if a > pN // 2:
            a -= pN
        if a * a + b * b == pN:
            return a, b
        b += 1

def room(ell, n):
    st = setup(ell, n)
    if st is None:
        return None
    s, f, N, u, pN, pu, ps, iota, b0, kappa = st
    a, b = short_vector(iota, pN)
    if a % ell == 0 or b % ell == 0:
        return ("ell divides a or b",)
    lp = ell % pu; lam = iota * ell % pu
    iinv = pow(iota, -1, pu)
    cD = iinv * ell % pu
    rho = np.arange(pu, dtype=np.int64)
    iC = (iinv * (rho - kappa)) % pu
    def gaps(x, cuts):                            # distance down to the previous cut (inclusive) and up to the next cut (exclusive)
        cuts = sorted(set(c % pu for c in cuts))
        cu = np.array(cuts + [cuts[0] + pu], dtype=np.int64)
        idx = np.searchsorted(cu, x, side='right') - 1
        idx = np.where(idx < 0, len(cuts) - 1, idx)
        lo = np.where(x >= cu[0], cu[idx], cuts[-1] - pu)
        hi = np.where(x >= cu[0], cu[idx + 1], cu[0])
        return x - lo, hi - 1 - x
    dR, uR = gaps(rho, [0, lp, lam, lam + lp])
    dI, uI = gaps(iC, [0, lp, cD, cD + lp])
    # rho-extent: t*a - k*b ; i-extent: t*b + k*a
    def kmax(down, up, step, off):
        lo0 = min(0, off); hi0 = max(0, off)
        if step > 0:
            return np.where(down >= -lo0, (up - hi0) // step, -1)
        return np.where(up >= hi0, (down + lo0) // (-step), -1)
    K = np.minimum(kmax(dR, uR, a, -b), kmax(dI, uI, b, a)) + 1
    K = np.maximum(K, 0)
    cnt = lambda x: (ell - x + pu - 1) // pu       # number of i = x mod 5^u in [0, ell)
    cols = cnt(rho) + cnt((rho - lam) % pu) + cnt(iC) + cnt((iC - cD) % pu)
    cAB = cnt(rho) + cnt((rho - lam) % pu)
    score = np.where(cAB >= 1, K - 2 * cols, -10 ** 9)   # rows with at least one term of family A or B
    ok = score >= 0
    best = int(np.argmax(score))
    return s, f, u, (a, b), int(K[best]), int(cols[best]), bool(ok.any()), best

if __name__ == "__main__":
    ell = int(sys.argv[1]); s, f = params(5, ell)
    n0 = n0_p5(ell, s)
    nmax = int(sys.argv[2]) if len(sys.argv) > 2 else n0
    first = None; out = []
    for n in range(2 * s, nmax + 1):
        if n + 1 - 2 * s > 9 or (first is not None and n > first + 2):
            break
        r = room(ell, n)
        if r is None or len(r) == 1:
            continue
        s, f, u, v, K, cols, ok, best = r
        out.append((n, u, K, cols, ok))
        if ok and first is None:
            first = n
    later_ok = all(o[4] for o in out if first is not None and o[0] >= first)
    print(f"ell={ell} (s,f)=({s},{f}) n0={n0}: first n with K >= 2*columns: {first} (also for the next two n: {later_ok}); "
          + " ".join(f"[n={o[0]} u={o[1]} K={o[2]} cols={o[3]}]" for o in out if first is None or abs(o[0] - first) <= 1))
