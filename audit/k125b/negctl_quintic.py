# Negative control of the Lemma-U test (same mechanism as luf3.c) on the cyclic quintic field K of conductor 191,
# h(K) = 11 (bnfcertify).  q prime => [E_K : C_K] = h_K (Sinnott), eta = prod_{h in H} (1-zeta^{g h})/(1-zeta^h).
# For ell = 11 the test must fail for EVERY prime R = 1 mod 2*ell*191; for ell = 1 mod 5 not dividing 11 it should pass.
import cypari2
pari = cypari2.Pari(); pari.allocatemem(10**9)
q = 191; n = 5
cert = int(pari('my(f=polsubcyclo(191,5)); if(type(f)=="t_VEC", f=f[1]); my(b=bnfinit(f,1)); [b.no, bnfcertify(b)]')[1])
h = int(pari('my(f=polsubcyclo(191,5)); if(type(f)=="t_VEC", f=f[1]); bnfinit(f,1).no'))
print('h =', h, 'bnfcertify =', cert)
g = int(pari.znprimroot(q).lift())
H = sorted({pow(g, 5 * i, q) for i in range((q - 1) // 5)})
def test(ell, R, zsel=0):
    e = (R - 1) // ell
    zs = []
    x = 2
    while len(zs) <= zsel:
        z = pow(x, (R - 1) // q, R)
        if z != 1: zs.append(z)
        x += 1
    z = zs[zsel]
    v = []
    for j in range(n):
        s = pow(g, j, q); num = den = 1
        for hh in H:
            num = num * (1 - pow(z, g * s * hh % q, R)) % R
            den = den * (1 - pow(z, s * hh % q, R)) % R
        v.append(pow(num * pow(den, -1, R) % R, e, R))
    y = 2
    while pow(y, e, R) == 1: y += 1
    om = pow(y, e, R)
    d = [int(pari.znlog(pari.Mod(vj, R), pari.Mod(om, R), ell)) if vj != 1 else 0 for vj in v]
    P = pari('Pol(%s, X)' % str(list(reversed(d)))) * pari.Mod(1, ell)
    gd = int(pari.poldegree(pari.gcd(P, pari('polcyclo(5, X)') * pari.Mod(1, ell))))
    # W_k form (theta of order 5 mod ell)
    t = 2
    while True:
        th = pow(t, (ell - 1) // 5, ell)
        if th != 1: break
        t += 1
    W = [1] * 5
    for k in range(1, 5):
        for j in range(n): W[k] = W[k] * pow(v[j], pow(th, k * j, ell), R) % R
    return gd, [k for k in range(1, 5) if W[k] == 1]
for ell in (11, 31, 41, 61, 71):
    F = 2 * ell * q; R = F + 1; res = []
    while len(res) < 6:
        if pari.isprime(R): res.append((R, test(ell, R), test(ell, R, 3)))
        R += F
    print('ell', ell, ['R=%d gcd-deg=%d W_k=1 at k=%s | other prime above R: gcd-deg=%d' % (R, a[0], a[1], b[0]) for R, a, b in res])
