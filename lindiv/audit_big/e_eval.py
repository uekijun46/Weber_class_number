#!/usr/bin/env python3
"""Audit-side decision of  gcd(sum_j d_j X^j, Phi_{p^r}) = 1  in F_ell[X]  by the values at the roots.
Written for this audit; nothing of the repository is imported (in particular not units_big.py, not c_fft7.py).

Differences from units_big.coprime_to_phi (so that the two do not share mistakes):
  - the field F_{ell^f} is F_ell[t]/(Q) with Q = t^f + a t + b found here by Rabin's irreducibility test
    (units_big uses a factor of Phi_p found by FLINT);
  - the element of order p^r is found here from t + c, c = 1, 2, ... and its order is checked both ways;
  - the values are computed by splitting the INDEX j by residue classes (decimation in time):
        W_{k+1}[c, a] = sum_{q<p} (omega^(p^(r-k-1)))^(a q) W_k[c + p^(r-k-1) q, a mod p^k],
        W_k[c, a] = sum_i d_{c + p^(r-k) i} (omega^(p^(r-k)))^(a i),
    (units_big cuts the remainder modulo X^L - c into blocks: a remainder tree);
  - every product of two residues is reduced at once unless 2 f ell^2 < 2^63.
all_values(): the values d(omega^e) for all e in [0, p^r) (no pruning), verdict(): only e with e mod p in a set of
representatives of F_p^* / <ell> (d has coefficients in F_ell, so d(omega^(ell e)) = d(omega^e)^ell).
direct(): the definition, in plain Python (for small p^r).
"""
import numpy as np


def order_mod(a, m):
    k = 1; x = a % m
    while x != 1:
        x = x * a % m; k += 1
    return k


class GF:
    def __init__(self, p, ell):
        if ell >= 1 << 31 or ell < 3 or ell == p:
            raise ValueError("ell")
        self.p = p; self.ell = ell
        self.f = f = order_mod(ell, p)
        v = ell ** f - 1; s = 0
        while v % p == 0:
            v //= p; s += 1
        self.s = s; self.cof = v
        self.Q = self._irreducible()
        self.lazy = 2 * f * ell * ell < 1 << 63
        self._om = {}

    # ----- polynomials over F_ell as lists, low degree first (set-up only)
    def _polmulmod(self, a, b, Q):
        ell = self.ell; f = len(Q) - 1
        c = [0] * (len(a) + len(b) - 1)
        for i, x in enumerate(a):
            if x:
                for j, y in enumerate(b):
                    c[i + j] += x * y
        c = [x % ell for x in c]
        for i in range(len(c) - 1, f - 1, -1):
            t = c[i]
            if t:
                for m in range(f):
                    c[i - f + m] = (c[i - f + m] - t * Q[m]) % ell
            c[i] = 0
        c = c[:f] + [0] * max(0, f - len(c))
        return c[:f]

    def _polpow(self, a, e, Q):
        f = len(Q) - 1
        r = [1] + [0] * (f - 1)
        while e:
            if e & 1:
                r = self._polmulmod(r, a, Q)
            a = self._polmulmod(a, a, Q)
            e >>= 1
        return r

    def _polgcd_deg(self, a, b):
        ell = self.ell
        def trim(x):
            x = [y % ell for y in x]
            while x and x[-1] == 0:
                x.pop()
            return x
        a = trim(a); b = trim(b)
        while b:
            inv = pow(b[-1], -1, ell)
            while len(a) >= len(b):
                q = a[-1] * inv % ell; sh = len(a) - len(b)
                for i, y in enumerate(b):
                    a[sh + i] = (a[sh + i] - q * y) % ell
                a = trim(a)
            a, b = b, a
        return len(a) - 1

    def _irreducible(self):
        """monic Q of degree f, irreducible over F_ell (Rabin: x^(ell^f) = x mod Q and gcd(x^(ell^(f/q)) - x, Q) = 1
        for the primes q dividing f)"""
        f = self.f; ell = self.ell
        if f == 1:
            return [0, 1]
        for b in range(1, 400):
            for a in range(0, 40):
                Q = [b % ell, a % ell] + [0] * (f - 2) + [1]
                x = [0, 1] + [0] * (f - 2)
                pw = [x]
                for k in range(f):
                    pw.append(self._polpow(pw[-1], ell, Q))
                if pw[f] != x:
                    continue
                ok = True
                for q in (2, 3, 5, 7):
                    if f % q == 0:
                        y = pw[f // q][:]
                        y[1] = (y[1] - 1) % ell
                        if self._polgcd_deg(Q[:], y) != 0:
                            ok = False
                if ok:
                    return Q
        raise RuntimeError("no irreducible polynomial found")

    # ----- field elements as lists
    def one(self):
        return [1] + [0] * (self.f - 1)

    def smul(self, a, b):
        return self._polmulmod(a, b, self.Q) if self.f > 1 else [a[0] * b[0] % self.ell]

    def spow(self, a, e):
        r = self.one()
        while e:
            if e & 1:
                r = self.smul(r, a)
            a = self.smul(a, a)
            e >>= 1
        return r

    def omega(self, r):
        """an element of exact order p^r (r <= s); the same element is returned on every call"""
        if r not in self._om:
            p = self.p; f = self.f
            if not 1 <= r <= self.s:
                raise ValueError("r > s")
            c = 1
            while True:
                a = [c + 1] if f == 1 else [c, 1] + [0] * (f - 2)
                b = self.spow(a, self.cof)                 # order divides p^s
                if self.spow(b, p ** (self.s - 1)) != self.one():
                    break
                c += 1
            if self.spow(b, p ** self.s) != self.one():
                raise RuntimeError("order")
            w = self.spow(b, p ** (self.s - r))
            if self.spow(w, p ** r) != self.one() or self.spow(w, p ** (r - 1)) == self.one():
                raise RuntimeError("order of omega")
            self._om[r] = w
        return self._om[r]

    # ----- arrays (..., f)
    def amul(self, A, B):
        f = self.f; ell = self.ell
        if f == 1:
            return A * B % ell
        Q = self.Q
        c = [None] * (2 * f - 1)
        if self.lazy:
            for i in range(f):
                Ai = A[..., i]
                for j in range(f):
                    t = Ai * B[..., j]
                    c[i + j] = t if c[i + j] is None else c[i + j] + t
            for i in range(2 * f - 2, f - 1, -1):
                ci = c[i] % ell
                for m in range(f):
                    if Q[m]:
                        c[i - f + m] = c[i - f + m] - ci * Q[m]
        else:
            for i in range(f):
                Ai = A[..., i]
                for j in range(f):
                    t = Ai * B[..., j] % ell
                    c[i + j] = t if c[i + j] is None else (c[i + j] + t) % ell
            for i in range(2 * f - 2, f - 1, -1):
                ci = c[i]
                for m in range(f):
                    if Q[m]:
                        c[i - f + m] = (c[i - f + m] - ci * Q[m] % ell) % ell
        return np.stack(np.broadcast_arrays(*[x % ell for x in c[:f]]), axis=-1)

    def powers(self, r):
        """pw[x] = omega_r^x, x < p^r, shape (p^r, f)"""
        p = self.p
        w = self.omega(r)
        pw = np.array([self.one()], dtype=np.int64)
        b = 1
        while b < p ** r:
            step = self.spow(w, b)
            parts = [pw]; cur = self.one()
            for k in range(1, p):
                cur = self.smul(cur, step)
                parts.append(self.amul(pw, np.array(cur, dtype=np.int64)[None, :]))
            pw = np.concatenate(parts, axis=0)
            b *= p
        return pw

    def reps(self):
        """one element of each coset of <ell> in F_p^*"""
        p = self.p
        H = {pow(self.ell, i, p) for i in range(self.f)}
        out = []; cov = set()
        for a in range(p - 1, 0, -1):                    # the largest element of each coset (units_big takes the smallest)
            if a not in cov:
                out.append(a); cov |= {a * h % p for h in H}
        if len(cov) != p - 1 or len(out) * self.f != p - 1:
            raise RuntimeError("cosets")
        return out

    def evaluate(self, d, r, first=None):
        """(A, V): V[i] = sum_j d_j omega_r^(A[i] j) for the a in [0, p^r) with a mod p in first (None: all a)"""
        p = self.p; f = self.f; ell = self.ell; D = p ** r
        d = np.asarray(d, dtype=np.int64)
        if d.shape != (D,) or d.min() < 0 or d.max() >= ell:
            raise ValueError("d")
        if first is None:
            first = list(range(p))
        pw = self.powers(r)
        W = np.zeros((D, 1, f), dtype=np.int64)
        W[:, 0, 0] = d
        A = np.zeros(1, dtype=np.int64)
        m = 1                                             # p^k
        while m < D:
            C = D // (p * m)
            nA = len(A)
            W = W.reshape(p, C, nA, f)
            if m == 1:
                newA = np.array(first, dtype=np.int64); idx = np.zeros(len(first), dtype=np.int64)
            else:
                newA = np.concatenate([A + m * q for q in range(p)]); idx = np.tile(np.arange(nA), p)
            acc = W[0][:, idx, :].copy()
            for q in range(1, p):
                tw = pw[(newA * q % (p * m)) * C]          # (omega^C)^(a q)
                acc = (acc + self.amul(W[q][:, idx, :], tw[None, :, :])) % ell
            W = acc; A = newA; m *= p
        return A, W.reshape(len(A), f)

    def verdict(self, d, r, full=False):
        """(True iff d(omega^e) != 0 for every e prime to p, number of e prime to p with d(omega^e) = 0 among the
        evaluated ones, number of evaluated e prime to p)"""
        A, V = self.evaluate(d, r, None if full else self.reps())
        unit = A % self.p != 0
        zero = ~np.any(V != 0, axis=1)
        nz = int(np.count_nonzero(zero & unit))
        return nz == 0, nz, int(np.count_nonzero(unit))

    def direct(self, d, r, e):
        """d(omega_r^e) by the definition"""
        x = self.spow(self.omega(r), e)
        val = [0] * self.f; xp = self.one(); ell = self.ell
        for dj in d:
            dj = int(dj)
            if dj:
                val = [(u + dj * v) % ell for u, v in zip(val, xp)]
            xp = self.smul(xp, x)
        return val

    def minpoly(self, r, e):
        """coefficients (low first, in F_ell) of prod_{k<f} (X - omega_r^(e ell^k))"""
        ell = self.ell; f = self.f
        x = self.spow(self.omega(r), e)
        co = [self.one()]
        y = x
        for _ in range(f):
            new = [[0] * f for _ in range(len(co) + 1)]
            for k, ck in enumerate(co):
                new[k + 1] = [(u + v) % ell for u, v in zip(new[k + 1], ck)]
                my = self.smul(ck, y)
                new[k] = [(u - v) % ell for u, v in zip(new[k], my)]
            co = new
            y = self.spow(y, ell)
        if y != x or any(any(c[1:]) for c in co):
            raise RuntimeError("minimal polynomial")
        return [c[0] for c in co]


_cache = {}


def field(p, ell):
    key = (p, ell)
    if key not in _cache:
        if len(_cache) > 2:
            _cache.clear()
        _cache[key] = GF(p, ell)
    return _cache[key]
