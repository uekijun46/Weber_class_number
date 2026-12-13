# sanity check of fact (i) of Lemma U for n = 1: Reg(C) = 2^{p-1} h R for k_p (C = <-1, conjugates of eta>), small p
import mpmath as mp, sys
mp.mp.dps = 30
for p in (3, 5, 7, 11):
    m = p*p; g = 1 + p
    Delta = [pow(a, p, m) for a in range(1, p)]
    zeta = lambda e: mp.expjpi(mp.mpf(2*e)/m)
    # embeddings of k_p: tau_k : zeta -> zeta^{g^k}, k = 0..p-1 ; eta^{sigma^j} under tau_k = value at exponent shift g^{j+k}
    def logabs_eta(j):   # log|sigma^j eta| (real embedding = identity)
        gj = pow(g, j, m)
        return sum(mp.log(abs(1 - zeta(gj*g*d % m))) - mp.log(abs(1 - zeta(gj*d % m))) for d in Delta)
    L = [logabs_eta(j) for j in range(p)]
    M = mp.matrix(p-1, p-1)
    for i in range(p-1):
        for k in range(p-1):
            M[i, k] = L[(i+k) % p]
    regC = abs(mp.det(M))
    # hR from the class number formula (digamma)
    pr = next(a for a in range(2, m) if a % p and all(pow(a, p*(p-1)//r, m) != 1 for r in range(2, p*(p-1)+1) if (p*(p-1)) % r == 0 and all(r % d for d in range(2, r))))
    ind = {}; x = 1
    for k in range(p*(p-1)): ind[x] = k; x = x*pr % m
    rK = mp.re(mp.fprod(-sum(mp.expjpi(mp.mpf(2*j*ind[a])/p)*mp.digamma(mp.mpf(a)/m) for a in ind)/m for j in range(1, p)))
    hR = mp.sqrt(mp.mpf(p)**(2*(p-1)))*rK/2**(p-1)
    print(p, 'Reg(C)/(2^{p-1} hR) =', mp.nstr(regC/(2**(p-1)*hR), 20))
