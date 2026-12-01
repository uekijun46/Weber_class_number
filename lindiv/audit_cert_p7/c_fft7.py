#!/usr/bin/env python3
"""Audit (p = 7): decision of  gcd(sum_j d_j X^j, Phi_{7^r}) = 1  in F_ell[X]  by evaluation at all roots.

Assumption (checked): 7^r divides ell^f - 1, f = order of ell mod 7.  Then F_q = F_ell[t]/(Q), Q an irreducible
factor of Phi_7 mod ell (degree f), contains an element xi of exact order 7^r; the roots of Phi_{7^r} are the
xi^a with 7 not dividing a, and Phi_{7^r} is squarefree mod ell.  Hence
      gcd(D, Phi_{7^r}) = 1   <=>   D(xi^a) != 0 for every a in [0, 7^r) with 7 not dividing a.
All values D(xi^a) are computed exactly (integers mod ell, numpy int64; ell < 2^24 so that products fit) by the
radix 7 recursion  D^(c)_{j+1}(Y) = sum_{k<7} Y^k D^(c + C k)_j(Y^7),  C = 7^(r-j-1),
where D^(c)_j(Y) = sum_i d_{c + 7^(r-j) i} Y^i (length 7^j) is evaluated at the powers of xi^(7^(r-j)).
Irreducibility of Q: FLINT's factors of Phi_7 are checked to be monic of degree f with product Phi_7; every
irreducible factor of Phi_7 mod ell has degree f, so each of them is irreducible.
spot(): D(xi^a) recomputed for single a by FLINT (D mod the minimal polynomial of xi^a) and scalar arithmetic.
"""
import numpy as np
from flint import nmod_poly

P = 7


class Fq:
    def __init__(self, ell, r):
        if ell >= 1 << 24:
            raise RuntimeError("ell too large for int64 products")
        self.ell = ell; self.r = r
        f = 1
        while pow(ell, f, P) != 1:
            f += 1
        self.f = f
        if (ell ** f - 1) % P ** r:
            raise RuntimeError("7^r does not divide ell^f - 1")
        phi7 = nmod_poly([1] * 7, ell)
        c, fs = phi7.factor()
        prod = nmod_poly([1], ell)
        for Pi, e in fs:
            if e != 1 or Pi.degree() != f or int(Pi[f]) != 1:
                raise RuntimeError("factor of Phi_7")
            prod = prod * Pi
        if prod != phi7 or len(fs) * f != 6:
            raise RuntimeError("factorisation of Phi_7")
        self.q = [int(fs[0][0][m]) for m in range(f)]      # Q = t^f + sum q[m] t^m
        # element of exact order 7^r
        e = (ell ** f - 1) // P ** r
        g = 2
        while True:
            cand = ([g % ell] if f == 1 else [g % ell, 1] + [0] * (f - 2))
            xi = self.spow(cand, e)
            if self.spow(xi, P ** (r - 1)) != self.one():
                break
            g += 1
        if self.spow(xi, P ** r) != self.one():
            raise RuntimeError("xi")
        self.xi = xi

    def one(self):
        return [1] + [0] * (self.f - 1)

    def smul(self, a, b):
        f = self.f; ell = self.ell
        c = [0] * (2 * f - 1)
        for i in range(f):
            for j in range(f):
                c[i + j] += a[i] * b[j]
        for i in range(2 * f - 2, f - 1, -1):
            ci = c[i] % ell
            for m in range(f):
                c[i - f + m] -= ci * self.q[m]
        return [x % ell for x in c[:f]]

    def spow(self, a, e):
        res = self.one()
        while e:
            if e & 1:
                res = self.smul(res, a)
            a = self.smul(a, a)
            e >>= 1
        return res

    def amul(self, A, B):
        """product in F_q of arrays (..., f) with entries in [0, ell); ell < 2^24, f <= 6, so every intermediate value
        is below 2^53 in absolute value (at most 6 products < 2^48 added, at most 6 products < 2^48 subtracted)"""
        f = self.f; ell = self.ell
        if f == 1:
            return A * B % ell
        c = [None] * (2 * f - 1)
        for i in range(f):
            Ai = A[..., i]
            for j in range(f):
                t = Ai * B[..., j]
                c[i + j] = t if c[i + j] is None else c[i + j] + t
        for i in range(2 * f - 2, f - 1, -1):
            ci = c[i] % ell
            for m in range(f):
                if self.q[m]:
                    c[i - f + m] = c[i - f + m] - ci * self.q[m]
        return np.stack([x % ell for x in c[:f]], axis=-1)

    def powers(self):
        """pw[a] = xi^a, a < 7^r, shape (7^r, f)"""
        if hasattr(self, "_pw"):
            return self._pw
        pw = np.array([self.one()], dtype=np.int64)
        b = 1
        while b < P ** self.r:
            step = self.spow(self.xi, b)
            parts = [pw]
            cur = self.one()
            for k in range(1, P):
                cur = self.smul(cur, step)
                parts.append(self.amul(pw, np.array(cur, dtype=np.int64)[None, :]))
            pw = np.concatenate(parts, axis=0)
            b *= P
        self._pw = pw
        return pw

    def cosets(self):
        """representatives of F_7^* / <ell mod 7> (checked)"""
        H = {pow(self.ell, i, P) for i in range(self.f)}
        reps = []; cov = set()
        for a in range(1, P):
            if a not in cov:
                reps.append(a); cov |= {a * h % P for h in H}
        if cov != set(range(1, P)) or len(reps) * self.f != P - 1:
            raise RuntimeError("cosets")
        return reps

    def evaluate(self, d, reps=None):
        """(A, V): V[i] = sum_j d_j xi^(A[i] j), where A runs over the a in [0, 7^r) with a mod 7 in reps
        (reps = None: all a, and A[i] = i after sorting)"""
        r = self.r; f = self.f; n = P ** r
        if len(d) != n:
            raise RuntimeError("length")
        if reps is None:
            reps = list(range(P))
        pw = self.powers()
        V = np.zeros((n, 1, f), dtype=np.int64)
        V[:, 0, 0] = np.asarray(d, dtype=np.int64) % self.ell
        A = np.zeros(1, dtype=np.int64)
        m = 1
        while m < n:
            C = n // (P * m)
            L = len(A)
            V = V.reshape(P, C, L, f)
            if m == 1:
                newA = np.array(reps, dtype=np.int64)
            else:
                newA = np.concatenate([A + m * q for q in range(P)])
            rep = len(newA) // L
            acc = np.tile(V[0], (1, rep, 1))
            for k in range(1, P):
                tw = pw[(newA * k % (P * m)) * C]
                acc += self.amul(np.tile(V[k], (1, rep, 1)), tw[None, :, :])
            V = acc % self.ell
            A = newA
            m *= P
        return A, V.reshape(len(A), f)

    def verdict(self, d, full=False):
        """(gcd condition holds, number of roots xi^a of Phi_{7^r} with D(xi^a) = 0, A, V).
        full = False: only one a mod 7 in each coset of <ell mod 7> is evaluated; D has coefficients in F_ell, so
        D(xi^(a ell)) = D(xi^a)^ell and the other roots vanish or not together with these."""
        A, V = self.evaluate(d, None if full else self.cosets())
        nz = np.any(V != 0, axis=1)
        zeros = int(np.count_nonzero(~nz & (A % P != 0)))
        if not full:
            zeros *= self.f
        return zeros == 0, zeros, A, V

    def spot(self, d, A, V, plist, Dp=None):
        """True iff V[i] equals D(xi^(A[i])) computed through FLINT (remainder modulo the minimal polynomial of
        xi^(A[i])) for the positions i in plist"""
        ell = self.ell; f = self.f
        if Dp is None:
            Dp = nmod_poly([int(x) for x in d], ell)
        for pos in plist:
            a = int(A[pos])
            x = self.spow(self.xi, a)
            # minimal polynomial over F_ell of x: prod_{i<f} (X - x^(ell^i)), coefficients must lie in F_ell
            coeffs = [self.one()]                      # polynomial in X with coefficients in F_q, low to high
            y = x
            for i in range(f):
                new = [[0] * f for _ in range(len(coeffs) + 1)]
                for k, ck in enumerate(coeffs):
                    new[k + 1] = [(u + v) % ell for u, v in zip(new[k + 1], ck)]
                    my = self.smul(ck, y)
                    new[k] = [(u - v) % ell for u, v in zip(new[k], my)]
                coeffs = new
                y = self.spow(y, ell)
            if y != x or any(any(c[1:]) for c in coeffs):
                raise RuntimeError("minimal polynomial")
            Qa = nmod_poly([c[0] for c in coeffs], ell)
            rem = Dp % Qa
            val = [0] * f
            xp = self.one()
            for m in range(f):
                cm = int(rem[m])
                val = [(u + cm * v) % ell for u, v in zip(val, xp)]
                xp = self.smul(xp, x)
            if val != [int(t) for t in V[pos]]:
                return False
        return True


_cache = {}


def get(ell, r):
    key = (ell, r)
    if key not in _cache:
        if len(_cache) > 1:
            _cache.clear()
        _cache[key] = Fq(ell, r)
    return _cache[key]


if __name__ == "__main__":
    # self-test: against FLINT gcd and against direct evaluation; random vectors and vectors with a planted factor
    import random, sys, time
    rng = random.Random(99)
    tot = bad = planted = rej = 0
    for ell, r in ((29, 1), (29, 1), (43, 1), (13, 1), (3, 1), (5, 1), (11, 1), (197, 2), (97, 2), (19, 2), (19, 3), (31, 2), (67, 2),
                   (1373, 3), (1373, 2), (2130031, 3), (8465927, 4), (8465927, 3), (5109329, 5), (1411789, 4), (4200397, 4), (5682119, 4),
                   (4941257, 5), (3376853, 4), (3376853, 5)):
        F = Fq(ell, r)
        n = P ** r
        big = nmod_poly([ell - 1] + [0] * (n - 1) + [1], ell)
        phi = big // nmod_poly([ell - 1] + [0] * (n // P - 1) + [1], ell)
        c, fs = phi.factor()
        for it in range(12 if r <= 3 else 4):
            if it % 2 == 0:
                d = [rng.randrange(ell) for _ in range(n)]
            else:
                Pi = fs[rng.randrange(len(fs))][0]
                pr = Pi * nmod_poly([rng.randrange(ell) for _ in range(n - Pi.degree())], ell)
                d = [int(pr[j]) for j in range(n)]
                planted += 1
            ok, zeros, A, V = F.verdict(d, full=True)
            ok2, zeros2, A2, V2 = F.verdict(d)
            Dp = nmod_poly(d, ell)
            g = Dp.gcd(phi)
            tot += 1
            if ok != (g.degree() == 0) or zeros != g.degree() or ok2 != ok or zeros2 != zeros:
                bad += 1; print("DISAGREE", ell, r, it, ok, zeros, ok2, zeros2, g.degree())
            if sorted(int(x) for x in A) != list(range(n)) or len(set(int(x) for x in A2)) != len(A2) or len(A2) * 7 != n * len(F.cosets()):
                bad += 1; print("A", ell, r)
            if not F.spot(d, A, V, [rng.randrange(n) for _ in range(5)], Dp) or not F.spot(d, A2, V2, [rng.randrange(len(A2)) for _ in range(5)], Dp):
                bad += 1; print("SPOT", ell, r, it)
            i0 = int(np.nonzero(A == 0)[0][0])
            if int(V[i0][0]) != sum(d) % ell or any(int(x) for x in V[i0][1:]):
                bad += 1; print("V[0]", ell, r)
            if r <= 2:                                 # direct evaluation of everything
                for i in range(n):
                    a = int(A[i])
                    x = F.spow(F.xi, a); val = [0] * F.f; xp = F.one()
                    for j in range(n):
                        val = [(u + d[j] * v) % ell for u, v in zip(val, xp)]
                        xp = F.smul(xp, x)
                    if val != [int(t) for t in V[i]]:
                        bad += 1; print("DIRECT", ell, r, a); break
            if it % 2:
                rej += (not ok)
    print(f"c_fft7 self-test: {tot} vectors, problems {bad}, planted common factor {planted}, of them rejected {rej} "
          f"(number of zeros = degree of the FLINT gcd in every case)")
    if len(sys.argv) > 1:
        ell, r = 3376853, int(sys.argv[1])
        t = time.time(); F = Fq(ell, r); F.powers(); print("powers", time.time() - t)
        d = [rng.randrange(ell) for _ in range(P ** r)]
        t = time.time(); ok, zeros, A, V = F.verdict(d); print("evaluate", time.time() - t, ok, zeros, len(A))
        t = time.time(); print("spot", F.spot(d, A, V, [5, 12345]), time.time() - t)
