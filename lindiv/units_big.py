#!/usr/bin/env python3
"""Faster computation of the gcd condition of Lemma U / U' for layers with many conjugates (D = p^min(n,s) large).
Same decision as units3.layer_ok_gcd, hence the same certificates; only the way of computing differs.

1. coprime_to_phi(dv, p, r, ell): decides gcd(sum_j dv[j] X^j, Phi_{p^r}(X)) = 1 in F_ell[X] without a polynomial gcd.
   The gcd is 1 iff d(omega) != 0 for every primitive p^r-th root of unity omega.  For r <= s these roots lie in
   F = F_{ell^f} (f = order of ell mod p), because p^s | ell^f - 1.  Since X^L - c = prod_{c'^p = c} (X^{L/p} - c'),
   the remainder of d modulo X^{L/p} - c' is obtained from the remainder modulo X^L - c by cutting it into p blocks
   B_0, ..., B_{p-1} of length L/p and forming sum_b c'^b B_b.  After r steps the remainders are the values d(omega^e).
   Only e with p not dividing e are needed, and d(omega^(ell e)) = d(omega^e)^ell (the coefficients are in F_ell), so
   one e in each class of F_p^* modulo <ell> is enough at the first step.
   F is represented as F_ell[y]/(g), g an irreducible factor of Phi_p; the arithmetic is done on numpy int64 arrays
   (ell < 2^31 is required, so that products fit).
2. layer_ok_big: the D conjugates are computed in parallel processes (they are independent), with a two-level table
   of the powers of rho instead of a table of length D.

The number of processes is the environment variable LINDIV_PROCS (default 1).
Checked against units3.layer_ok_gcd and against flint's gcd by test_units_big.py.
"""
import os
import numpy as np
from gmpy2 import mpz, powmod, invert


# ---------- arithmetic in F = F_ell[y]/(g), elements = int64 arrays with leading axis of length f ----------

class Field:
    def __init__(self, p, ell):
        from flint import nmod_poly
        if ell >= 1 << 31:
            raise ValueError("ell must be < 2^31")
        self.p = p; self.ell = ell
        f = 1
        while pow(ell, f, p) != 1:
            f += 1
        self.f = f
        self.lazy = (f + 1) * ell * ell < 1 << 63
        if f == 1:
            self.g = None
        else:
            phi = nmod_poly([1] * p, ell)
            fac = sorted([int(c) for c in q.coeffs()] for q, _ in phi.factor()[1])
            if any(len(c) != f + 1 for c in fac):
                raise RuntimeError("factors of Phi_p")
            self.g = fac[0]                       # monic, degree f
            if self.g[f] != 1:
                raise RuntimeError("the factor is not monic")
            # y^(f+k) mod g, k = 0..f-2
            red = []
            cur = [(-c) % ell for c in self.g[:f]]
            for _ in range(f - 1):
                red.append(cur)
                top = cur[f - 1]
                cur = [((cur[i - 1] if i else 0) - top * self.g[i]) % ell for i in range(f)]
            self.red = red
            # g divides Phi_p: in F_ell[y]/(g) the class of y satisfies y^p = 1 and y != 1 (p is prime)
            y = [0, 1] + [0] * (f - 2)
            if self.spow(y, p) != [1] + [0] * (f - 1):
                raise RuntimeError("g does not divide Phi_p")

    # scalars as python lists (for setting up)
    def smul(self, a, b):
        ell = self.ell; f = self.f
        if f == 1:
            return [a[0] * b[0] % ell]
        c = [0] * (2 * f - 1)
        for i in range(f):
            for j in range(f):
                c[i + j] += a[i] * b[j]
        out = [x % ell for x in c[:f]]
        for k in range(f - 1):
            t = c[f + k] % ell
            if t:
                for i in range(f):
                    out[i] = (out[i] + t * self.red[k][i]) % ell
        return out

    def spow(self, a, e):
        r = [1] + [0] * (self.f - 1)
        while e:
            if e & 1:
                r = self.smul(r, a)
            a = self.smul(a, a)
            e >>= 1
        return r

    def root(self, r):
        """a primitive p^r-th root of unity (r <= s)"""
        p = self.p; ell = self.ell; f = self.f
        q = ell ** f - 1; s = 0
        while q % p == 0:
            q //= p; s += 1
        if r > s:
            raise ValueError("r > s")
        one = [1] + [0] * (f - 1)
        c = 2
        while True:
            a = [c] if f == 1 else [c, 1] + [0] * (f - 2)
            b = self.spow(a, q)
            if self.spow(b, p ** (s - 1)) != one:
                w = self.spow(b, p ** (s - r))
                # w has order exactly p^r
                if self.spow(w, p ** r) != one or (r >= 1 and self.spow(w, p ** (r - 1)) == one):
                    raise RuntimeError("order of the root of unity")
                return w
            c += 1

    # arrays
    def mul(self, A, B):
        """product of field arrays A, B (leading axis f, the other axes broadcast)"""
        ell = self.ell; f = self.f
        if f == 1:
            return (A * B) % ell
        lazy = self.lazy                          # f * ell^2 < 2^63: sums of f products fit in int64
        ext = [None] * (2 * f - 1)
        for i in range(f):
            for j in range(f):
                t = A[i] * B[j] if lazy else (A[i] * B[j]) % ell
                ext[i + j] = t if ext[i + j] is None else ext[i + j] + t
        out = [ext[i] % ell for i in range(f)]
        for k in range(f - 1):
            t = ext[f + k] % ell
            for i in range(f):
                c = self.red[k][i]
                if c:
                    out[i] = out[i] + t * c if lazy else (out[i] + t * c) % ell
        if lazy:
            out = [x % ell for x in out]
        return np.stack(np.broadcast_arrays(*out))

    def mul_base(self, S, v):
        """field array S times array v with entries in F_ell"""
        return (S * v[None]) % self.ell

    def const(self, a, shape=()):
        return np.array(a, dtype=np.int64).reshape((self.f,) + (1,) * len(shape))


def coprime_to_phi(dv, p, r, ell, F=None):
    """True iff gcd(sum_j dv[j] X^j, Phi_{p^r}(X)) = 1 over F_ell.  dv: sequence of length p^r with entries in [0, ell)."""
    if F is None:
        F = Field(p, ell)
    f = F.f
    D = p ** r
    d = np.asarray(dv, dtype=np.int64)
    if d.shape != (D,):
        raise ValueError("length of dv")
    if D and (int(d.min()) < 0 or int(d.max()) >= ell):
        raise ValueError("entries of dv must be in [0, ell)")
    omega = F.root(r)
    # two-level table of the powers of omega
    H = p ** ((r + 1) // 2)
    lo = np.empty((f, H), dtype=np.int64); hi = np.empty((f, D // H), dtype=np.int64)
    cur = [1] + [0] * (f - 1)
    for x in range(H):
        lo[:, x] = cur; cur = F.smul(cur, omega)
    wH = cur; cur = [1] + [0] * (f - 1)
    for x in range(D // H):
        hi[:, x] = cur; cur = F.smul(cur, wH)

    def power(X):                                  # omega^X for an int64 array X with entries in [0, D)
        return F.mul(hi[:, X // H], lo[:, X % H])

    xi = F.spow(omega, D // p)                     # primitive p-th root of unity
    xip = [F.spow(xi, k) for k in range(p)]
    # classes of F_p^* modulo <ell>
    seen = set(); reps = []
    for e in range(1, p):
        if e not in seen:
            reps.append(e)
            x = e
            for _ in range(f):
                seen.add(x); x = x * ell % p
    L = D // p
    blocks = d.reshape(p, L)
    # first step: remainders modulo X^L - xi^e, e in reps
    V = np.zeros((f, len(reps), L), dtype=np.int64)
    for i, e in enumerate(reps):
        acc = np.zeros((f, L), dtype=np.int64)
        for b in range(p):
            w = np.array(xip[e * b % p], dtype=np.int64).reshape(f, 1)
            acc = (acc + F.mul_base(w, blocks[b])) % ell
        V[:, i, :] = acc
    E = np.array(reps, dtype=np.int64)             # node = remainder modulo X^L - omega_k^E, omega_k = omega^(p^(r-k))
    k = 1
    while L > 1:
        nodes = V.shape[1]
        L2 = L // p
        B = V.reshape(f, nodes, p, L2)
        q = power(E * p ** (r - k - 1))            # omega_{k+1}^E, shape (f, nodes)
        qb = [None, q]
        for b in range(2, p):
            qb.append(F.mul(qb[-1], q))
        out = np.empty((f, nodes, p, L2), dtype=np.int64)
        # C_b = q^b B_b, then out_a = sum_b xi^(a b) C_b
        C = [B[:, :, 0, :]] + [F.mul(qb[b][:, :, None], B[:, :, b, :]) for b in range(1, p)]
        for a in range(p):
            acc = C[0].copy()
            for b in range(1, p):
                w = np.array(xip[a * b % p], dtype=np.int64).reshape(f, 1, 1)
                acc = (acc + F.mul(w, C[b])) % ell
            out[:, :, a, :] = acc
        E = (E[:, None] + np.arange(p, dtype=np.int64)[None, :] * p ** k).reshape(-1)
        V = out.reshape(f, nodes * p, L2)
        L = L2; k += 1
    return bool(np.all(np.any(V[:, :, 0] != 0, axis=0)))


# ---------- the conjugates, in parallel ----------

_CTX = {}
PAR_MIN = 300000     # below this number of conjugates a layer is computed in one process (starting processes costs more)


def _chunk(args):
    j0, cnt = args
    c = _CTX
    R = c["R"]; M = c["M"]; D = c["D"]; sh = c["sh"]; tau = c["tau"]; ex = c["ex"]; H = c["H"]
    lo = c["lo"]; zg = c["zg"]; zd = c["zd"]; log = c["dl"].log
    out = np.empty(cnt, dtype=np.int64)
    t = pow(tau, j0, M)
    for j in range(cnt):
        u = (t - 1) // sh
        num = mpz(1); den = mpz(1)
        for (cc, hz) in zg:                       # hz[k] = zc * rho^(H k), so hz[e // H] * lo[e % H] = zc * rho^e
            e = cc * u % D
            num = num * (1 - hz[e // H] * lo[e % H]) % R
        for (cc, hz) in zd:
            e = cc * u % D
            den = den * (1 - hz[e // H] * lo[e % H]) % R
        out[j] = log(powmod(num * invert(den, R) % R, ex, R))
        t = t * tau % M
    return out


def conjugate_logs(p, R, ell, s, n, z_top, e_top, dl, procs=None):
    """dv[j] = log of the j-th conjugate, as in units3.layer_ok_gcd; numpy int64 array of length D"""
    M = p ** (n + 1)
    zeta = powmod(z_top, p ** (e_top - n - 1), R)
    r = min(n, s); D = p ** r
    g = 1 + p
    Delta = [pow(a, p ** n, M) for a in range(1, p)]
    sh = p ** (n - r + 1)
    rho = powmod(zeta, sh, R)
    H = p ** ((r + 1) // 2)
    lo = [mpz(1)] * H
    for k in range(1, H):
        lo[k] = lo[k - 1] * rho % R
    rhoH = lo[-1] * rho % R
    hi = [mpz(1)] * (D // H)
    for k in range(1, D // H):
        hi[k] = hi[k - 1] * rhoH % R
    _CTX.clear()
    def tab(zc):
        return [zc * h % R for h in hi]
    _CTX.update(R=R, M=M, D=D, sh=sh, tau=pow(g, p ** (n - r), M), ex=(R - 1) // ell, H=H, lo=lo, dl=dl,
                zd=[(d % D, tab(powmod(zeta, d, R))) for d in Delta],
                zg=[(d * g % M % D, tab(powmod(zeta, d * g % M, R))) for d in Delta])
    if procs is None:
        procs = int(os.environ.get("LINDIV_PROCS", "1"))
    if procs <= 1 or D < PAR_MIN:
        return _chunk((0, D))
    import multiprocessing as mp
    size = max(5000, D // (procs * 16))
    tasks = [(j0, min(size, D - j0)) for j0 in range(0, D, size)]
    with mp.get_context("fork").Pool(procs) as pool:
        parts = pool.map(_chunk, tasks, chunksize=1)
    return np.concatenate(parts)


def layer_ok_big(p, R, ell, s, n, z_top, e_top, dl, F=None, procs=None):
    dv = conjugate_logs(p, R, ell, s, n, z_top, e_top, dl, procs)
    return coprime_to_phi(dv, p, min(n, s), ell, F)
