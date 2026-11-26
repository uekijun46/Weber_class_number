# Audit helpers (written independently of the author's code).
import math

def sieve(n):
    b = bytearray([1]) * (n + 1); b[0:2] = b'\x00\x00'
    for i in range(2, int(n ** 0.5) + 1):
        if b[i]:
            b[i * i::i] = bytearray(len(b[i * i::i]))
    return [i for i in range(n + 1) if b[i]]

def is_prime_td(n):
    if n < 2: return False
    i = 2
    while i * i <= n:
        if n % i == 0: return False
        i += 1
    return True

def sf(ell):
    """f = order of ell mod 5, s = v_5(ell^f - 1)."""
    f = 1
    while pow(ell, f, 5) != 1: f += 1
    t = ell ** f - 1; s = 0
    while t % 5 == 0: t //= 5; s += 1
    return s, f

def n0_of(ell, s):
    n = 2 * s
    while not (8 * ell * ell * 5 ** (n + 1) <= (5 ** (n - s + 1) - 4) ** 2):
        n += 1
    return n

def lemmaL_ok(ell, s, n):
    """exact test of  ell*5^((N+s)/2)/sqrt2 <= 5^N/4 - 1,  N = n-s+1 (squared, integers)."""
    N = n - s + 1
    rhs = 5 ** N - 4
    return N >= s and rhs > 0 and 8 * ell * ell * 5 ** (N + s) <= rhs * rhs

def pocklington(R, known):
    """known: list of distinct primes q (already proved prime) with prod q^{v_q(R-1)} = Fpart.
    Returns (True, Fpart) if R is proved prime: for each q a base a with a^(R-1)=1 and
    gcd(a^((R-1)/q)-1, R)=1, and Fpart^2 > R."""
    if R < 2 or R % 2 == 0: return False, 0
    Fp = 1; m = R - 1
    for q in known:
        while m % q == 0: m //= q; Fp *= q
    if Fp * Fp <= R: return False, Fp
    for q in known:
        okq = False
        for a in range(2, 200):
            if pow(a, R - 1, R) != 1: return False, Fp   # composite
            g = math.gcd(pow(a, (R - 1) // q, R) - 1, R)
            if g == 1: okq = True; break
            if g != R: return False, Fp                   # proper factor -> composite
        if not okq: return False, Fp
    return True, Fp

# polynomials over F_l as lists (low degree first)
def ptrim(a):
    while a and a[-1] == 0: a.pop()
    return a

def pmod(a, b, l):
    a = a[:]; db = len(b) - 1; inv = pow(b[-1], -1, l)
    while len(a) - 1 >= db and a:
        c = a[-1] * inv % l
        if c:
            sh = len(a) - 1 - db
            for i in range(db + 1):
                a[sh + i] = (a[sh + i] - c * b[i]) % l
        a.pop()
        ptrim(a)
    return a

def pgcd(a, b, l):
    a = ptrim([x % l for x in a]); b = ptrim([x % l for x in b])
    while b:
        a, b = b, pmod(a, b, l)
    return a      # not normalised; degree = len-1

def phi5(r):
    """Phi_{5^r}(X) = 1 + X^{5^{r-1}} + ... + X^{4*5^{r-1}}"""
    q = 5 ** (r - 1); c = [0] * (4 * q + 1)
    for i in range(5): c[i * q] = 1
    return c
