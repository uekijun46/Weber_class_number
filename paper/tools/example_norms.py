#!/usr/bin/env python3
"""Exact check of the two worked examples of paper/class_number_one.tex (after Definition 4.1 and after Definition 4.7).
The norm is computed in Z[x]/(x^M - 1) with Python integers and then reduced modulo Phi_M; no floating point numbers.
Output of 2026-12-25: norms 1979275917217169 = 7669 * 246319 * 1047779 and -38060129575411261 = -85903 * 478139 * 926633."""
def check(p, g, c, coef, expected):
    N, M = p, p * p
    units = [a for a in range(1, M) if a % p]
    H = [a for a in units if pow(a, p - 1, M) == 1]
    order_g = next(k for k in range(1, len(units) + 1) if pow(g, k, M) == 1)
    print(f"p={p}: |H|={len(H)} (expected {p-1}); order of g={g} mod {M} is {order_g} (group order {len(units)})")
    def conj(j):
        d = {0: c} if c else {}
        for i, a in coef.items():
            gi = pow(g, (i + j) % N, M)
            for h in H:
                e = gi * h % M
                d[e] = d.get(e, 0) + a
        return {e: v for e, v in d.items() if v}
    prod = [0] * M; prod[0] = 1
    for j in range(N):
        s = conj(j); new = [0] * M
        for e, v in s.items():
            for k in range(M):
                pk = prod[k]
                if pk:
                    new[(k + e) % M] += pk * v
        prod = new
    red = [0] * M
    for r in range(p):
        last = prod[r + (p - 1) * p]
        for i in range(p):
            red[r + i * p] = prod[r + i * p] - last
    norm = red[0]
    print("  non-constant coefficients left after reduction:", len([k for k in range(1, M) if red[k]]))
    print("  norm =", norm)
    def is_prime(n):
        if n < 2: return False
        d = 2
        while d * d <= n:
            if n % d == 0: return False
            d += 1
        return True
    prodexp = 1
    for q in expected:
        prodexp *= q
        print(f"  {q}: prime={is_prime(q)}, q^(p-1) mod M = {pow(q, p - 1, M)} (1 means split), q^2 divides norm: {norm % (q*q) == 0}")
    print("  product of the listed primes =", prodexp, "| equals |norm|:", abs(norm) == prodexp)
check(23, 5, 0, {1: -1, 16: 1, 17: -1, 19: -1, 20: 1}, [7669, 246319, 1047779])
check(31, 3, -2, {0: 1, 2: 1, 17: 1, 25: -1}, [85903, 478139, 926633])
