# Audit (a): S_k from the definition (README sec. 3-4) versus the closed formula of Proposition F,
# both implemented from the README text only.
import sys, time
from aud_common import sf

def delta_set(n):
    M = 5 ** (n + 1)
    i = pow(2, 5 ** n, M)
    return [1, i, M - 1, M - i]

def brute(ell, n):
    """c_j for j<5^n from the definition; returns dict k -> list of 5^s coefficients (S_k)."""
    s, f = sf(ell)
    M = 5 ** (n + 1); F = ell * M
    idx = {}
    x = 1
    D = delta_set(n)
    for j in range(5 ** n):
        for d in D: idx[d * x % M] = j
        x = x * 6 % M
    if len(idx) != 4 * 5 ** n: raise RuntimeError('index table')
    inv = [0] + [pow(a, -1, ell) for a in range(1, ell)]
    c = [0] * (5 ** n)
    a = 1
    while 2 * a < F:
        if a % 5 and a % ell:
            j = idx[a % M]
            c[j] = (c[j] + inv[a % ell]) % ell
        a += 1
    st = 5 ** (n - s)
    return {k: [c[k + m * st] for m in range(5 ** s)] for k in range(st)}, c

def formula(ell, n, k, paired=False):
    s, f = sf(ell)
    N = n - s + 1; M = 5 ** (n + 1); q = 5 ** s
    alpha = pow(6, k, M)
    g = pow(6, 5 ** (n - s), 5 ** (N + s + 2))
    if (g - 1) % 5 ** N: raise RuntimeError('v')
    v = ((g - 1) // 5 ** N) % q
    Pi = 5 ** N % ell
    U = (ell * q - 3) // 2
    out = [0] * q
    def W(y, h, e, Pi_=None):
        Pi_ = Pi if Pi_ is None else Pi_
        w = [0] * q
        for u in range(U + h + 1):
            den = (y + Pi_ * u) % ell
            if den:
                w[e * u % q] = (w[e * u % q] + pow(den, -1, ell)) % ell
        return w
    def shift(w, t):          # multiply by Y^t in A
        r = [0] * q
        for i, x in enumerate(w): r[(i + t) % q] = x
        return r
    D = delta_set(n)
    info = {}
    for d in D:
        beta = d * alpha % M
        x = beta % 5 ** N; E = beta // 5 ** N
        y = x % ell; h = 1 if 2 * x < 5 ** N else 0
        e = pow(x * v, -1, q)
        info[d] = (x, E, y, h, e)
        if not paired:
            w = shift(W(y, h, e), -E * e)
            out = [(a + b) % ell for a, b in zip(out, w)]
    if paired:
        # S_k = Y^{-E1 e1} V_Pi(y1,h1;e1) + Y^{-Ei ei} V_Pi(yi,hi;ei),  V_Pi = W_Pi(y,h,e) + Y^{-e} W_Pi(Pi-y,1-h,-e)
        for d in (D[0], [t for t in D if t % 5 == 2][0]):
            x, E, y, h, e = info[d]
            V = [(a + b) % ell for a, b in zip(W(y, h, e), shift(W((Pi - y) % ell, 1 - h, (-e) % q), -e))]
            # V_Pi = Pi^{-1} V_1(y/Pi,h;e)
            yy = y * pow(Pi, -1, ell) % ell
            V1 = [(a + b) % ell for a, b in zip(W(yy, h, e, 1), shift(W((1 - yy) % ell, 1 - h, (-e) % q, 1), -e))]
            if [x_ * Pi % ell for x_ in V] != V1: raise RuntimeError('V_Pi != Pi^-1 V_1 at ell=%d n=%d k=%d' % (ell, n, k))
            # audit observation: V_1(y,h;e) = 2 W_1(y,h,e)
            W1 = W(yy, h, e, 1)
            if V1 != [2 * t % ell for t in W1]: raise RuntimeError('V_1 != 2 W_1')
            out = [(a + b) % ell for a, b in zip(out, shift(V, -E * e))]
    return out

if __name__ == '__main__':
    cases = [(11, 1), (11, 2), (11, 3), (31, 2), (31, 3), (19, 1), (19, 2), (19, 3), (3, 1), (3, 2), (3, 3), (3, 4), (13, 2), (13, 3),
             (7, 2), (7, 3), (7, 4), (7, 5), (43, 3), (43, 4), (101, 2), (101, 3), (101, 4), (149, 3), (149, 4), (151, 3),
             (251, 4), (251, 5), (307, 5), (193, 3), (2, 3)]
    if len(sys.argv) > 1: cases = [(int(sys.argv[1]), int(sys.argv[2]))]
    for ell, n in cases:
        if ell == 2:
            continue
        s, f = sf(ell)
        if n < s: print(ell, n, 'n<s skip'); continue
        t0 = time.time()
        B, c = brute(ell, n)
        nk = len(B); bad = 0; badp = 0
        ks = range(nk) if nk <= 700 else list(range(0, nk, max(1, nk // 300)))
        for k in ks:
            if formula(ell, n, k) != B[k]: bad += 1
            if formula(ell, n, k, paired=True) != B[k]: badp += 1
        hyp = 'n>=2s-1' if n >= 2 * s - 1 else 'n<2s-1 (outside hypothesis)'
        print('ell=%d s=%d f=%d n=%d %s: k tested %d of %d, mismatches formula %d, paired form %d  (%.1fs)'
              % (ell, s, f, n, hyp, len(ks), nk, bad, badp, time.time() - t0), flush=True)
