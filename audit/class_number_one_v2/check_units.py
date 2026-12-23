"""Own implementation of the test of Lemma 6.2 (and the equivalent form of Lemma 6.3), written from the text of
the note: tau = (zeta -> zeta^(1+p)), eta = tau(pi)/pi, R = 1 mod 2 l M prime, z of order M in F_R,
d_j = dlog_beta of (tau^j(eta) mod r)^((R-1)/l), test gcd(sum d_j X^j, Phi_N) = 1 in F_l[X].
Does not use the repository programs.  Printed, not asserted."""
import sys, random
from math import isqrt
from flint import nmod_poly
from sympy import isprime, primerange, n_order

FIELDS = {31: (31, 1), 37: (37, 1), 41: (41, 1), 43: (43, 1), 47: (47, 1), 53: (53, 1), 59: (59, 1), 125: (5, 3)}

def bsgs(beta, x, l, R):
    m = isqrt(l) + 1
    tab = {}
    e = 1
    for j in range(m):
        tab.setdefault(e, j); e = e * beta % R
    factor = pow(beta, (l - m) % l * 1, R)  # beta^(-m) = beta^(l-m)
    factor = pow(beta, l - (m % l), R)
    y = x
    for i in range(m + 1):
        if y in tab:
            return (i * m + tab[y]) % l
        y = y * factor % R
    raise ValueError('no log')

def d_vector(p, n, l, R):
    M = p ** (n + 1); N = p ** n
    # element z of order M in F_R
    while True:
        a = random.randrange(2, R - 1)
        z = pow(a, (R - 1) // M, R)
        if pow(z, M // p, R) != 1:
            break
    H = [x for x in range(1, M) if pow(x, p - 1, M) == 1]
    # beta of order l
    while True:
        beta = pow(random.randrange(2, R - 1), (R - 1) // l, R)
        if beta != 1:
            break
    t = 1 + p
    def pi_conj(j):  # tau^j(pi) mod r = prod_a (1 - z^{(1+p)^j a})
        e = pow(t, j, M); v = 1
        for a in H:
            v = v * (1 - pow(z, e * a % M, R)) % R
        return v
    pis = [pi_conj(j) for j in range(N + 1)]
    v = [pis[j + 1] * pow(pis[j], R - 2, R) % R for j in range(N)]
    w = [pow(x, (R - 1) // l, R) for x in v]
    return [bsgs(beta, x, l, R) for x in w], w, beta

def phi_N(p, n, l):
    N = p ** n
    c = [0] * (N - p ** (n - 1) + 1)
    for i in range(p):
        c[i * p ** (n - 1)] = 1
    return nmod_poly(c, l)

def test(m, l, maxR=10, check_split=False):
    p, n = FIELDS[m]; M = p ** (n + 1); N = p ** n
    Phi = phi_N(p, n, l)
    k = 1; tried = 0
    while tried < maxR:
        R = 2 * l * M * k + 1; k += 1
        if not isprime(R):
            continue
        tried += 1
        d, w, beta = d_vector(p, n, l, R)
        gg = nmod_poly(d, l).gcd(Phi)
        coprime = gg.degree() == 0
        if check_split and l % N == 1:
            # Lemma 6.3: theta of order N in F_l, t_kj representatives, prod v_j^{t_kj} != 1 for all k, p not | k
            th = next(pow(a, (l - 1) // N, l) for a in range(2, l) if pow(pow(a, (l - 1) // N, l), N // p, l) != 1)
            ok63 = True
            for kk in range(1, N):
                if kk % p == 0: continue
                prod = 1
                for j in range(N):
                    prod = prod * pow(w[j], pow(th, kk * j, l), R) % R
                if prod == 1: ok63 = False; break
            if ok63 != coprime:
                return ('LEMMA 6.3 DISAGREES', R, tried)
        if coprime:
            return ('pass', R, tried)
    return ('FAIL', None, tried)

if __name__ == '__main__':
    random.seed(1)
    old = {31: 445.158, 37: 10731.548, 41: 67081.618, 43: 67100.600, 47: 146459.914}
    which = sys.argv[1:] or ['small']
    if 'small' in which:
        for m, B in old.items():
            L = [l for l in primerange(3, int(B) + 2) if m % l and l ** n_order(l, m) < B]
            res = [test(m, l) for l in L]
            npass = sum(r[0] == 'pass' for r in res)
            notfirst = [(l, r[2]) for l, r in zip(L, res) if r[0] == 'pass' and r[2] > 1]
            print(f"m={m}: {len(L)} primes l, pass {npass}, fail {[l for l, r in zip(L, res) if r[0] != 'pass']}, "
                  f"needed more than one R (l, number of R): {notfirst}")
            sys.stdout.flush()
    if 'big' in which:
        for m, B in [(53, 1e11), (59, 7.6823020e10), (125, 9.5691e9)]:
            p, n = FIELDS[m]; N = p ** n
            fge2 = [l for l in primerange(3, isqrt(int(B)) + 2) if m % l and l % m != 1 and l ** n_order(l, m) < B]
            res = [test(m, l) for l in fge2]
            print(f"m={m}: f>=2: {len(fge2)} primes, pass {sum(r[0] == 'pass' for r in res)}")
            ones = [l for l in primerange(3, 10**6) if l % m == 1][:150]
            res = [test(m, l, check_split=True) for l in ones]
            print(f"m={m}: first {len(ones)} primes l = 1 mod m: pass {sum(r[0] == 'pass' for r in res)}, "
                  f"Lemma 6.3 disagreements {sum(r[0].startswith('LEMMA') for r in res)}, "
                  f"needed more than one R: {[(l, r[2]) for l, r in zip(ones, res) if r[2] > 1]}")
            sys.stdout.flush()
        r = test(59, 4013, check_split=True)
        print("m=59, l=4013:", r)
