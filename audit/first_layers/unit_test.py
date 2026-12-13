# Independent implementation of the cyclotomic-unit test (Lemma 5.2) and of the list of l with l^f < B.
import sys, random
from sympy import isprime, primerange, n_order
from flint import nmod_poly
Bs={31:445.158,37:10731.548,41:67081.618,43:67100.600,47:146459.914}
def dlog(h, w, l, R):
    # solve w^d = h in F_R, w of order l (baby-step giant-step)
    m=int(l**0.5)+1
    tab={}; e=1
    for j in range(m):
        tab.setdefault(e,j); e=e*w%R
    winv_m=pow(w,R-1-m,R); g=h
    for i in range(m+1):
        if g in tab: return (i*m+tab[g])%l
        g=g*winv_m%R
    raise ValueError("no log")
def test(p, l, maxR=20, seed=0, u=None):
    M=p*p; u = (1+p) if u is None else u
    H=[a for a in range(1,M) if a%p and pow(a,p-1,M)==1]
    Phi=nmod_poly([1]*p, l)
    rng=random.Random(seed); tried=0; R=1
    step=2*l*M
    while tried<maxR:
        R+=step
        if not isprime(R): continue
        tried+=1
        while True:
            z=pow(rng.randrange(2,R-1),(R-1)//M,R)
            if pow(z,p,R)!=1: break
        while True:
            w=pow(rng.randrange(2,R-1),(R-1)//l,R)
            if w!=1: break
        d=[]
        for j in range(p):
            uj=pow(u,j,M); uj1=uj*u%M
            num=1; den=1
            for a in H:
                num=num*(1-pow(z,uj1*a%M,R))%R
                den=den*(1-pow(z,uj*a%M,R))%R
            e=num*pow(den,R-2,R)%R
            d.append(dlog(pow(e,(R-1)//l,R), w, l, R))
        Dp=nmod_poly(d,l)
        if Dp!=0 and Dp.gcd(Phi).degree()==0:
            return True, R, tried
    return False, None, tried
def ell_list(p,B):
    out=[]
    for l in primerange(3,int(B)+1):
        if l==p: continue
        f=n_order(l,p)
        if l**f < B: out.append((l,f))
    return out
if __name__=="__main__":
    for p in [int(a) for a in sys.argv[1:]]:
        L=ell_list(p,Bs[p])
        fge2=[(l,f) for l,f in L if f>=2]
        print(p,'#odd l:',len(L),' f>=2:',fge2,' largest:',L[-1][0], ' all others l=1 mod p:', all(l%p==1 for l,f in L if f==1), flush=True)
        fails=[]; maxtried=0
        for l,f in L:
            ok,R,tried=test(p,l)
            maxtried=max(maxtried,tried)
            if not ok: fails.append(l)
        print('   failures:',fails,' max #R tried:',maxtried, flush=True)
