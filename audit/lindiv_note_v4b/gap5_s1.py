"""Audit of lindiv note v4 (f995cca): the sentence after Theorem 4.5
"However, for all but four of these primes, their lemma gives a larger bound than n_5(l)".

Among the 2,939 primes l < 10^8 with l-1 <= 5^s(5^s-1), those with s=1 are the primes l <= 21, l != 5
(l-1 <= 20).  For s=1, [HH12, Lemma 4] (cited in Remark 4.17) gives |S*| = p+1-f.
For p=5, V={1,i} and N(a+bi)=a^2+b^2, so M = max((T-1)^2,1)+T^2 with T=|S*| l (maximum of a convex
function on the box [0,T]^2 is at a vertex).  HH09 Lemma 3 then gives: l does not divide h_n/h_{n-1}
if n >= 2s-1 and 5^(n+1-s) > M.
For s >= 2 the gaps with |S*| <= 5^s are >= 1 (audit/lindiv_note_v4/hh_gap5_v4.out, (a)), and a smaller
|S*| can only lower the bound, so only the s=1 primes can be exceptions when |S*| is not known; here we
list the s=1 primes with both choices.  Integer arithmetic only; no assert.
"""
def sf(p, l):
    f = 1; x = l % p
    while x != 1:
        x = x * l % p; f += 1
    y = pow(l, f) - 1; s = 0
    while y % p == 0:
        y //= p; s += 1
    return s, f

def n5(l, s):
    n = 2 * s
    while 8 * l * l * 5 ** (n + 1) > (5 ** (n - s + 1) - 4) ** 2:
        n += 1
    return n

def nHH(s, T):
    M = max((T - 1) ** 2, 1) + T * T
    n = max(2 * s - 1, 1)
    while 5 ** (n + 1 - s) <= M:
        n += 1
    return n, M

exc_bound = []; exc_exact = []
for l in [3, 7, 11, 13, 17, 19]:
    s, f = sf(5, l)
    if l - 1 > 5 ** s * (5 ** s - 1):
        print(l, "not in the range"); continue
    a = n5(l, s)
    nb, Mb = nHH(s, 5 ** s * l)
    ne, Me = nHH(s, (5 + 1 - f) * l) if s == 1 else (None, None)
    tail = f"|S*|=6-f={6-f}: M={Me} n_HH={ne}" if s == 1 else "s>=2: [HH12, Lemma 4] does not apply"
    print(f"l={l} (s,f)=({s},{f}) n_5={a}  |S*|<=5^s: M={Mb} n_HH={nb}   {tail}")
    if nb <= a: exc_bound.append(l)
    if ne is not None and ne <= a: exc_exact.append(l)
print("n_HH <= n_5 with |S*| <= 5^s      :", exc_bound)
print("n_HH <= n_5 with |S*| = p+1-f (HH12):", exc_exact)
