"""Task 2c (structure used in the proof of Prop. C, and an attempt to break it), small cases.
For (p, ell, n): q_e = coefficients of Q from the definition (section 2).  For many triples (d, rho0, K=2c) that
satisfy conditions 1-4 (auditor's check_C):
 (i)  for every t < K and every power m:  q_{rho_t + p^u m}  ==  sum over columns gamma with m_gamma = m and
      ell !| b0+p^s(i_gamma + t d_eta)  of  sign / (b0 + p^s (i_gamma + t d_eta))        [the step "by 2, row rho_t ..."]
 (ii) for every irreducible factor h of Phi_{p^s} mod ell: the number of t < K, t not a pole, whose row polynomial
      sum_m q_{rho_t+p^u m} Y^m vanishes mod h is <= c' - 1 (c' = number of y with residue != 0 mod h); in particular
      not all rows vanish.                                                              [the conclusion of the proof]
Also reports, for triples REJECTED only by condition 4 or 3 (but with 1, 2 holding), whether all K rows vanish mod some h
(that would show the conditions are doing real work), and counts of valid triples.
usage: test_c3_rows.py p ell n [maxd] [nrho] [seed]"""
import sys, random, time
from flint import nmod_poly
from aud_common import *
from propc import check_C, rows_by_enumeration, centered
p, ell, n = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
maxd = int(sys.argv[4]) if len(sys.argv) > 4 else 12
nrho = int(sys.argv[5]) if len(sys.argv) > 5 else 150
rng = random.Random(int(sys.argv[6]) if len(sys.argv) > 6 else 5)
t0 = time.time()
s, f = params(p, ell); N = n + 1 - s; u = N - s; pN = p ** N; pu = p ** u; ps = p ** s
assert u >= 1
q = Q_coeffs(p, ell, n, s)
hs = [h for h, _ in cyclo_pk(p, s, ell).factor()[1]]
zero = nmod_poly([0], ell)
def rowpoly(rho):
    return nmod_poly([q[rho + pu * m] for m in range(ps)], ell)
# all rows vanish mod some h  <=>  Q has a zero at a primitive p^N-th root
allrows_vanish = [h for h in hs if all(rowpoly(r) % h == zero for r in range(pu))] if pu <= 20000 else None
KD = kinds(p, ell, n, s)
rhos = list(range(pu)) if pu <= nrho else rng.sample(range(pu), nrho)
ds = [d for d in range(-maxd, maxd + 1) if d and abs(d) < pu]
nvalid = ntri = 0; bad_i = []; bad_ii = []; maxc = 0; rows_tested = 0; vanish_events = 0; chist = {}
rej = {}; rej_allvanish = 0
for rho0 in rhos:
    _, R0 = rows_by_enumeration(p, ell, n, s, [rho0], KD=KD)
    c = sum(len(dd[rho0]) for dd in R0)
    if c == 0 or 2 * c > ell:
        continue
    K = 2 * c
    for d in ds:
        if not (0 <= rho0 + (K - 1) * d < pu):
            continue
        ntri += 1
        r = check_C(p, ell, n, s, d, rho0, K, want_detail=True)
        if isinstance(r, str):
            rej[r[:1]] = rej.get(r[:1], 0) + 1
            if r[:1] in "34":
                if any(all(rowpoly(rho0 + t * d) % h == zero for t in range(K)) for h in hs):
                    rej_allvanish += 1
            continue
        nvalid += 1; cols = r; maxc = max(maxc, c); chist[c] = chist.get(c, 0) + 1
        ys = {x[-1] for x in cols}
        for t in range(K):
            pred = [0] * ps
            for (eta, A, sg, b0, i, m, d_eta, y) in cols:
                den = b0 + ps * (i + t * d_eta)
                assert (den % ell == 0) == (t % ell == y)
                if den % ell:
                    pred[m] = (pred[m] + sg * pow(den, -1, ell)) % ell
            rows_tested += 1
            if pred != [q[rho0 + t * d + pu * m] for m in range(ps)]:
                bad_i.append((d, rho0, K, t))
        for h in hs:
            res = {}
            for (eta, A, sg, b0, i, m, d_eta, y) in cols:
                term = nmod_poly([0] * m + [sg * pow(ps * d_eta, -1, ell)], ell) % h
                res[y] = (res.get(y, zero) + term) % h
            cp = sum(1 for y in res if res[y] != zero)
            assert cp >= 1
            nz = sum(1 for t in range(K) if t % ell not in ys and rowpoly(rho0 + t * d) % h == zero)
            vanish_events += nz
            if nz > cp - 1:
                bad_ii.append((d, rho0, K, nz, cp))
print(f"p={p} ell={ell} s={s} f={f} n={n} p^u={pu} p^N={pN}: Q zero at a primitive root: {allrows_vanish}; triples tried {ntri}, valid {nvalid} (by c: {sorted(chist.items())}), rejected by first failing condition {sorted(rej.items())}; rows tested (i) {rows_tested}, failures (i) {len(bad_i)} {bad_i[:3]}; vanishing non-pole rows seen {vanish_events}, failures (ii) {len(bad_ii)} {bad_ii[:3]}; rejected-by-3/4 triples whose K rows all vanish mod some h: {rej_allvanish}; {time.time()-t0:.0f}s", flush=True)
