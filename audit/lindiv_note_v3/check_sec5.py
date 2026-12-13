#!/usr/bin/env python3
"""Section 5 of the note (third draft), small cases, exact arithmetic in F_{ell^k} (python-flint fq_default).
Theorem 5.1:
  - Psi(T) = T * Q(T^{p^s}) as elements of F_ell[T]/(T^M - 1) (definition of Q, a_0(eta), o(eta, A));
  - Step 2 identity L(chi) * 2(1 - chibar(2)) = gamma_0 * S(chi)  (consequence of L = -gamma_0 B_{1,psi} and
    (2 - psi^{-1}(2)) B_{1,psi} = -S(chi)), for every character chi of order p^n and the field's zeta;
  - Step 3: L(chi) = p^s sum_{c0 in C0} chibar(c0) F_nu(c0);  Step 4: F_nu(-c) = F_nu(c),
    sum_{j in T} chi(c1)^j L(chi^j) = p^n sum_delta F_nu(delta c1);
  - the implication: Psi(zeta) != 0 for all primitive zeta  =>  S(chi) != 0 for all chi.
Proposition 5.3: entries, rows, levels from Definition 5.2; own exhaustive search for (d, rho0, K) satisfying (1)-(4);
  for each one found, Q(t1) != 0 for every primitive p^N-th root t1 (gcd(Q, Phi_{p^N}) = 1 in F_ell[T1]).
"""
import sys
sys.path.insert(0, "audit/lindiv_note_v3")
from common3 import *
from flint import nmod_poly

bad = 0


def rep(ok, msg):
    global bad
    if not ok:
        bad += 1
        print("PROBLEM:", msg)


def setup(p, ell, n):
    s, f = invariants(p, ell)
    M = p ** (n + 1)
    N = n - s + 1
    w0 = 2 if p == 5 else 3
    D = delta_group(p, n)
    w = [d for d in D if d % p == w0][0]
    E = [pow(w, k, M) for k in range((p - 1) // 2)]
    b0 = {eta: pow(eta, -1, p ** s) for eta in E}
    return s, f, M, N, E, b0


def Psi_coeffs(p, ell, n):
    s, f, M, N, E, b0 = setup(p, ell, n)
    ps = p ** s
    out = [0] * M
    for eta in E:
        # prod over eta' != eta of (1 - T^{eta' p^s ell})
        prod = {0: 1}
        for e2 in E:
            if e2 == eta:
                continue
            new = {}
            for k, v in prod.items():
                new[k] = (new.get(k, 0) + v) % ell
                kk = (k + e2 * ps * ell) % M
                new[kk] = (new.get(kk, 0) - v) % ell
            prod = new
        for b in range(1, ps * ell):
            if b % ell == 0 or (b - pow(eta, -1, ps)) % ps:
                continue
            cb = pow(b, -1, ell)
            for k, v in prod.items():
                kk = (k + eta * b) % M
                out[kk] = (out[kk] + v * cb) % ell
    return out


def Q_entries(p, ell, n):
    """entries (eta, A, i, e, coefficient or None) of Definition 5.2"""
    s, f, M, N, E, b0 = setup(p, ell, n)
    ps = p ** s; PN = p ** N
    ents = []
    for eta in E:
        a0 = ((eta * b0[eta] - 1) % M) // ps % PN
        others = [x for x in E if x != eta]
        for mask in range(1 << len(others)):
            A = tuple(others[k] for k in range(len(others)) if mask >> k & 1)
            o = (a0 + ell * sum(A)) % PN
            for i in range(ell):
                e = (o + eta * i) % PN
                den = (b0[eta] + ps * i) % ell
                coef = None if den == 0 else (-1) ** len(A) * pow(den, -1, ell) % ell
                ents.append((eta, A, i, e, coef))
    return ents


def Q_coeffs(p, ell, n):
    s, f, M, N, E, b0 = setup(p, ell, n)
    q = [0] * p ** N
    for eta, A, i, e, coef in Q_entries(p, ell, n):
        if coef is not None:
            q[e] = (q[e] + coef) % ell
    return q


def check_thm51(p, ell, n):
    s, f, M, N, E, b0 = setup(p, ell, n)
    ps = p ** s
    psi = Psi_coeffs(p, ell, n)
    q = Q_coeffs(p, ell, n)
    shifted = [0] * M
    for e, v in enumerate(q):
        shifted[(1 + ps * e) % M] = (shifted[(1 + ps * e) % M] + v) % ell
    rep(psi == shifted, f"Psi = T Q(T1) for {(p, ell, n)}")
    ctx, z = field_with_root(ell, M)
    g = p + 1
    Dl = delta_group(p, n)
    # index: c -> j with c = delta g^j
    idx = {}
    gj = 1
    for j in range(p ** n):
        for d in Dl:
            idx[d * gj % M] = j
        gj = gj * g % M
    xi = z ** p   # primitive p^n-th root
    zp = [z ** k for k in range(M)]
    units = [c for c in range(1, M) if c % p]
    F = ell * M
    psi_all_nonzero = all(sum((ctx(psi[k]) * zp[(k * c) % M] for k in range(M) if psi[k]), ctx(0)) != 0 for c in units)
    # Omega(zeta^c)
    def Omega(c):
        num = sum((ctx(pow(b, -1, ell)) * zp[(b * c) % M] for b in range(1, ell)), ctx(0))
        return num / (1 - zp[(c * ell) % M])
    Om = {c: Omega(c) for c in units}
    S_all_nonzero = True
    tset = [t for t in range(1, p ** n) if t % p]
    for t in tset:
        chi = lambda c: xi ** ((t * idx[c % M]) % p ** n)
        chib = lambda c: xi ** ((-t * idx[c % M]) % p ** n)
        S = sum((chi(a) * ctx(pow(a, -1, ell)) for a in range(1, (F + 1) // 2) if a % p and a % ell), ctx(0))
        if S == 0:
            S_all_nonzero = False
        L = sum((chib(c) * Om[c] for c in units), ctx(0))
        gam = sum((chib(c) * zp[c] for c in units), ctx(0))
        rep(L * 2 * (1 - chib(2)) == gam * S, f"Step 2 identity {(p, ell, n, t)}")
        # Step 3
        Np = p ** N
        theta = chib(1 + Np)
        nu = next(v for v in range(1, ps) if v % p and zp[(-Np * v) % M] == theta)
        U = [(1 + Np * x) % M for x in range(ps)]
        reps = []
        seen = set()
        for c in units:
            if c in seen:
                continue
            reps.append(c)
            for u in U:
                seen.add(c * u % M)
        def Fnu(c):
            num = sum((ctx(pow(b, -1, ell)) * zp[(c * b) % M] for b in range(1, ps * ell) if b % ell and (c * b - nu) % ps == 0), ctx(0))
            return num / (1 - zp[(c * ps * ell) % M])
        rep(L == ctx(ps) * sum((chib(c0) * Fnu(c0) for c0 in reps), ctx(0)), f"Step 3 {(p, ell, n, t)}")
        for c in units[:6]:
            rep(Fnu(M - c) == Fnu(c), "F_nu(-c) = F_nu(c)")
        # Step 4 identity, for a few c1
        Tset = [j for j in range(p ** n) if j % ps == 1]
        for c1 in units[:4]:
            lhs = ctx(0)
            for j in Tset:
                tj = t * j % p ** n
                Lj = sum((xi ** ((-tj * idx[c]) % p ** n) * Om[c] for c in units), ctx(0))
                lhs += chi(c1) ** j * Lj
            rhs = ctx(p ** n) * sum((Fnu(d * c1 % M) for d in Dl), ctx(0))
            rep(lhs == rhs, f"Step 4 {(p, ell, n, t, c1)}")
    rep((not psi_all_nonzero) or S_all_nonzero, f"Theorem 5.1 implication {(p, ell, n)}")
    return psi_all_nonzero, S_all_nonzero


def check_prop53(p, ell, n, maxK=None):
    s, f, M, N, E, b0 = setup(p, ell, n)
    ps = p ** s; PN = p ** N; Pr = p ** (N - s)
    ents = Q_entries(p, ell, n)
    rows = {}
    for eta, A, i, e, coef in ents:
        rows.setdefault(e % Pr, []).append((eta, A, i, e // Pr))
    q = Q_coeffs(p, ell, n)
    T1 = nmod_poly([0, 1], ell)
    concl = nmod_poly(q, ell).gcd(phi_poly(PN, ell)).degree() == 0
    found = 0
    for d in range(-Pr + 1, Pr):
        if d == 0:
            continue
        dEta = {}
        for eta in E:
            x = pow(eta, -1, PN) * d % PN
            if x > PN // 2:
                x -= PN
            dEta[eta] = x
        for rho0 in range(Pr):
            R0 = rows.get(rho0, [])
            J = len(R0)
            if J < 1:
                continue
            types0 = set((eta, A) for eta, A, i, m in R0)
            if any(dEta[eta] % ell == 0 for eta, A in types0):
                continue
            K = 2 * J
            if K > ell:
                continue
            if not all(0 <= rho0 + t * d < Pr for t in range(K)):
                continue
            ok = True
            for t in range(1, K):
                Rt = rows.get(rho0 + t * d, [])
                exp = sorted((eta, A, i + t * dEta[eta], m) for eta, A, i, m in R0)
                if sorted(Rt) != exp:
                    ok = False; break
            if not ok:
                continue
            ys = {}
            for eta, A, i, m in R0:
                y = (-(b0[eta] + ps * i) * pow(ps * dEta[eta], -1, ell)) % ell
                ys[(eta, A, i)] = y
            vals = list(ys.values())
            if not any(vals.count(v) == 1 for v in vals):
                continue
            found += 1
            rep(concl, f"Prop 5.3 conclusion fails for configuration {(p, ell, n, d, rho0, K)}")
    return found, concl


cases51 = [(5, 3, 1), (5, 3, 2), (5, 7, 3), (5, 11, 1), (5, 11, 2), (5, 19, 2), (5, 13, 2), (5, 29, 1),
           (7, 3, 1), (7, 3, 2), (7, 5, 2), (7, 13, 1), (7, 29, 1), (7, 43, 1), (7, 19, 3)]
for p, ell, n in cases51:
    s, f = invariants(p, ell)
    if n < 2 * s - 1:
        continue
    a, b = check_thm51(p, ell, n)
    print(f"Thm 5.1: p={p} ell={ell} n={n} (s,f)=({s},{f}): Psi(zeta)!=0 for all zeta: {a}; S(chi)!=0 for all chi: {b}", flush=True)

cases53 = [(5, 3, 2), (5, 3, 3), (5, 3, 4), (5, 13, 2), (5, 13, 3), (5, 19, 3), (5, 7, 4), (5, 7, 5), (5, 31, 3),
           (7, 3, 2), (7, 3, 3), (7, 5, 3), (7, 13, 3), (7, 29, 2), (7, 19, 6)]
for p, ell, n in cases53:
    s, f = invariants(p, ell)
    if n < 2 * s:
        continue
    k, c = check_prop53(p, ell, n)
    print(f"Prop 5.3: p={p} ell={ell} n={n} (s,f)=({s},{f}): configurations found (K=2J): {k}; gcd(Q,Phi_p^N)=1: {c}", flush=True)
print(f"problems: {bad}")
