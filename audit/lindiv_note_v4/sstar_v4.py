#!/usr/bin/env python3
"""Audit of paper/lindiv.tex, fourth draft: the set S* of Horie-Horie, Tohoku Math. J. 61 (2009), pp. 551-552.

Written by the auditor; does not import lindiv/ or earlier audit scripts.

Definition (HH09 p. 551-552, HH12 pp. 1072-1073), p odd, nu = s:
  F = decomposition field of ell, here the fixed field in Q(xi), xi = zeta_{p^s}, of the subgroup H of
  (Z/p^s)^x of order f (the order of ell mod p^s is f because p^s || ell^f - 1).
  S  = least subset of {0,...,phi(p^s)-1} with O_F inside sum_{m in S} Z xi^m.
  S* = least subset of {0,...,p^s-1} with (1-gamma^{p^{s-1}}) sum_{m in S} b_m gamma^m in sum_{w in S*} Z gamma^w
       for all (b_m) with sum b_m xi^m in O_F.

Method A (direct): the support of a lattice equals the support of its Q-span.  We compute a basis of the
  Q-span F (kernel of sigma_h - 1 on the power basis xi^0..xi^{phi-1}, exact over Z with FLINT), take the union of
  the supports (= S), multiply each basis vector by (1 - x^{p^{s-1}}) in Z[x]/(x^{p^s}-1) and take the union of the
  supports (= S*).
Method B (closed form, derived by the auditor; see docs/audit_lindiv_note_v4.md): since
  (1 - x^q) Phi_{p^s}(x) = 1 - x^{p^s} (q = p^{s-1}), multiplication by 1 - x^q maps the reduction of x^e to
  x^e - x^{e+q}.  F is spanned over Q by the orbit sums sum_{h in H} xi^{jh}, so S* is the set of w in Z/p^s with
  w - q not in wH, i.e.  S* = Z/p^s minus { q (1-h)^{-1} : h in H, h != 1 }, and |S*| = p^s - f + 1.
Compare A with B, with the examples of HH09 (p. 562: p=3, nu=2, S*={0,1,2,3,4,5,7,8}; p. 565: p=5, F=Q(sqrt5),
|S*|=4; pp. 568, 570: p=7, F=Q(sqrt(-7)), S*={0,1,3,4,5}), with HH12 Lemma 4 (s=1: |S*| = p+1-f), and with
lindiv/hh09_compare/sstar_out.txt (read as data only).
"""
import sys
import flint

def subgroup(p, s, f):
    P = p ** s
    # an element of order exactly f in (Z/P)^x: search
    phi = P - P // p
    for g in range(2, P):
        if g % p == 0:
            continue
        # order of g
        o = phi
        for q in set(factor(phi)):
            while o % q == 0 and pow(g, o // q, P) == 1:
                o //= q
        if o == phi:
            h = pow(g, phi // f, P)
            return sorted({pow(h, k, P) for k in range(f)})
    raise ValueError

def factor(n):
    out = []; d = 2
    while d * d <= n:
        while n % d == 0:
            out.append(d); n //= d
        d += 1
    if n > 1:
        out.append(n)
    return out

def reduce_exp(e, p, s):
    """power basis coordinates (dict) of xi^e, xi = zeta_{p^s}"""
    P = p ** s; q = P // p; phi = P - q
    e %= P
    if e < phi:
        return {e: 1}
    a = e - phi
    return {a + i * q: -1 for i in range(p - 1)}

def sstar_direct(p, s, f):
    P = p ** s; q = P // p; phi = P - q
    H = subgroup(p, s, f)
    rows = []
    for h in H:
        if h == 1:
            continue
        # matrix of sigma_h - 1, acting on column vectors of coordinates
        A = [[0] * phi for _ in range(phi)]
        for i in range(phi):
            for k, c in reduce_exp(h * i, p, s).items():
                A[k][i] += c
            A[i][i] -= 1
        rows.extend(A)
    if not rows:
        basis = [[1 if i == j else 0 for i in range(phi)] for j in range(phi)]
    else:
        M = flint.fmpz_mat(rows)
        X, nul = M.nullspace()
        basis = [[int(X[i, j]) for i in range(phi)] for j in range(nul)]
    S = sorted({i for b in basis for i in range(phi) if b[i] != 0})
    Sst = set()
    for b in basis:
        c = [0] * P
        for m in range(phi):
            if b[m]:
                c[m] += b[m]
                c[(m + q) % P] -= b[m]
        Sst |= {w for w in range(P) if c[w] != 0}
    return len(basis), S, sorted(Sst)

def sstar_formula(p, s, f):
    P = p ** s; q = P // p
    H = subgroup(p, s, f)
    removed = {q * pow((1 - h) % P, -1, P) % P for h in H if h != 1}
    return sorted(set(range(P)) - removed)

def main():
    bad = 0
    cases = [(3, 1, 1), (3, 1, 2), (3, 2, 1), (3, 2, 2), (3, 3, 2)]
    for p, smax in ((5, 3), (7, 2), (11, 2), (13, 2)):
        for s in range(1, smax + 1):
            for f in range(1, p):
                if (p - 1) % f == 0:
                    cases.append((p, s, f))
    cases += [(5, 4, 1), (5, 4, 2), (5, 4, 4)]
    res = {}
    for p, s, f in cases:
        rank, S, A = sstar_direct(p, s, f)
        B = sstar_formula(p, s, f)
        P = p ** s
        ok_rank = (rank == (P - P // p) // f)
        ok = (A == B) and ok_rank
        bad += not ok
        res[(p, s, f)] = (len(S), len(A))
        print("p=%d s=%d f=%d  rank=[F:Q]:%s |S|=%d |S*|(direct)=%d |S*|(formula)=%d p^s-f+1=%d  %s%s" % (
            p, s, f, ok_rank, len(S), len(A), len(B), P - f + 1, "agree" if A == B else "DIFFER",
            ("  S*=" + str(A)) if len(A) <= 12 else ""))
    # paper examples
    ex = [((3, 2, 2), [0, 1, 2, 3, 4, 5, 7, 8], "HH09 p.562"), ((7, 1, 3), [0, 1, 3, 4, 5], "HH09 p.568/570")]
    for key, want, src in ex:
        got = sstar_formula(*key)
        print("example", src, key, "S* =", got, "expected", want, "OK" if got == want else "MISMATCH")
        bad += got != want
    got = len(sstar_formula(5, 1, 2))
    print("example HH09 p.565 (p=5, F=Q(sqrt5), f=2): |S*| =", got, "expected 4", "OK" if got == 4 else "MISMATCH")
    bad += got != 4
    # HH12 Lemma 4
    for p in (3, 5, 7, 11, 13, 17, 19, 23):
        for f in range(1, p):
            if (p - 1) % f == 0:
                n = len(sstar_formula(p, 1, f))
                if n != p + 1 - f:
                    print("HH12 Lemma 4 MISMATCH", p, f, n); bad += 1
    print("HH12 Lemma 4 (s=1, |S*|=p+1-f) checked for p<=23, all f | p-1")
    # formula for larger s, the |S*| used below
    for p, smax in ((5, 11), (7, 7), (11, 5), (13, 5)):
        for s in range(1, smax + 1):
            for f in range(1, p):
                if (p - 1) % f == 0 and p ** s <= 2 * 10 ** 6:
                    n = len(sstar_formula(p, s, f))
                    if n != p ** s - f + 1:
                        print("formula count MISMATCH", p, s, f, n); bad += 1
    # compare with the author's file (data only)
    try:
        for line in open(sys.argv[1] if len(sys.argv) > 1 else "lindiv/hh09_compare/sstar_out.txt"):
            t = line.split()
            if len(t) > 7 and t[3] == 'rank_ok':
                key = (int(t[0]), int(t[1]), int(t[2]))
                ns, nss = int(t[5]), int(t[7])
                if key in res:
                    st = "agree" if res[key] == (ns, nss) else "DIFFER"
                    bad += st != "agree"
                    print("sstar_out.txt", key, "|S|,|S*| =", (ns, nss), "auditor:", res[key], st)
    except OSError as e:
        print("could not read sstar_out.txt:", e)
    print("FAILURES:", bad)

if __name__ == '__main__':
    main()
