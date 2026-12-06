# independent: hR(k_p) = sqrt(D) prod L(1,chi) / 2^{p-1}, L(1,chi) = -(1/m) sum chi(a) digamma(a/m)
import sys, mpmath as mp
mp.mp.dps = 40
p = int(sys.argv[1]); m = p*p
def is_prim(g):
    o=1; x=g%m
    while x!=1: x=x*g%m; o+=1
    return o==p*(p-1)
g = next(a for a in range(2,m) if a%p and is_prim(a))
ind = {}; x=1
for k in range(p*(p-1)): ind[x]=k; x=x*g%m
dig = {a: mp.digamma(mp.mpf(a)/m) for a in range(1,m) if a%p}
prod = mp.mpc(1)
for j in range(1,p):
    s = mp.mpc(0)
    for a,d in dig.items():
        s += mp.expjpi(mp.mpf(2*j*ind[a])/p) * d   # chi(a) = exp(2 pi i j ind(a)/p)
    prod *= -s/m
D = mp.mpf(p)**(2*(p-1))
print("rK", prod)
print("hR", mp.sqrt(D)*prod.real/2**(p-1))
