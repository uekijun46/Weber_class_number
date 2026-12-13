# Thresholds from Horie-Horie, Tohoku 61 (2009), Lemma 3 (p.557) with M as defined on p.556,
# compared with n_p(ell) of paper/lindiv.tex.
# Lemma 3: ell | h_n/h_{n-1} and p^{2nu} | p^{n+1}  =>  p^{n+1-nu} <= M  (q=p, nu=s).
# Hence: n >= 2s-1 and p^{n+1-s} > UM  =>  ell does not divide h_n/h_{n-1}, for any UM >= M.
import itertools, sys
from sympy import primerange, n_order, totient
from mpmath import iv, mp
iv.prec = 120
SSTAR = {}
for line in open('sstar_out.txt'):
    if line.startswith(('3 ','5 ','7 ','11 ','13 ')):
        t=line.split(); SSTAR[(int(t[0]),int(t[1]),int(t[2]))]=int(t[7])
def sf(p,l):
    f=n_order(l,p); x=pow(l,f,p**40)-1; s=0
    while x%p==0: x//=p; s+=1
    return s,f
def Sst(p,s,f):
    return SSTAR.get((p,s,f), p**s), (p,s,f) in SSTAR
# V for p: list of exponents of zeta_{p-1} (as k with delta = exp(2 pi i k/(p-1)))
def Vexp(p):
    if p==5:  return [0,1]          # {1, i}
    if p==7:  return [0,1,2]        # {1, w, w^2}, w=e^{pi i/3}
    if p==11: return [0,1,2,3,4]    # e^{pi i z/5} = zeta_10^z
    if p==13: return [0,2,3,4,5,7]  # HH09 p.555: (p-1)/2=6=2*3, V={e^{pi i z1/2} e^{pi i z2/3}} = zeta_12^{3 z1 + 2 z2}, z1<2, z2<3 (corrected 2026-12-12)
V = {p:Vexp(p) for p in (5,7,11,13)}
emb = {5:[1],7:[1],11:[1,3],13:[1,5]}  # one embedding from each complex-conjugate pair
_SA={}
def _sums(p):
    if p not in _SA:
        m=p-1; L=[]
        for k in emb[p]:
            lst=[]
            for A in itertools.product((0,1), repeat=len(V[p])):
                re=iv.mpf(0); im=iv.mpf(0)
                for a,e in zip(A,V[p]):
                    if a:
                        ang=2*iv.pi*k*e/m; re+=iv.cos(ang); im+=iv.sin(ang)
                lst.append((re,im))
            L.append(lst)
        _SA[p]=L
    return _SA[p]
def UM(p,T):
    # per conjugate pair, |sigma(x)|^2 is convex in the values of psi, so its max over the box is at a vertex;
    # the product of the per-pair maxima is an upper bound for M (interval arithmetic).
    prod=iv.mpf(1)
    for lst in _sums(p):
        best=None
        for re,im in lst:
            val=(T*re-1)**2+(T*im)**2
            if best is None or val.b>best.b: best=val
        prod*=best
    return prod
def UM_exact_small(p,T):
    if p==5: return (T-1)**2+T**2
    if p==7:
        best=0
        for a,b,c in itertools.product((0,T),repeat=3):
            A=a-1-c; B=b+c; best=max(best,A*A+A*B+B*B)
        return best
def n_hh(p,l,s,S):
    T=S*l; n=max(2*s-1,1)
    if p in (5,7):
        U=UM_exact_small(p,T)
        while p**(n+1-s) <= U: n+=1
        return n, False
    U=UM(p,T); amb=False
    while True:
        P=p**(n+1-s)
        if P > U.b: return n, amb
        if P > U.a: amb=True
        n+=1
def n_gen(p,l,s,S):  # Theorem 1 proof bound M < ((p-1)|S*| l/2)^{phi(p-1)}
    e=int(totient(p-1)); n=max(2*s-1,1)
    while 2**e*p**(n+1-s) < ((p-1)*S*l)**e: n+=1
    return n
def n_note(p,l,s):
    n=0
    while True:
        if p==5: ok = n>=2*s and 8*l*l*5**(n+1) <= (5**(n-s+1)-4)**2
        elif p==7: ok = n>=3*s-1 and 100*7**(n+1-3*s) >= 36481*l*l
        elif p==11: ok = n>=5*s-1 and 10**8*11**(n+1-5*s) >= 1621**4*l**4
        else: ok = n>=5*s-1 and 10**8*13**(n+1-5*s) >= 1573**4*l**4
        if ok: return n
        n+=1
if __name__=='__main__':
    LIM=int(sys.argv[1])
    for p in (5,7,11,13):
        BY={}; d={}; dg={}; namb=0; nexact=0; tot=0
        for l in primerange(3,LIM):
            if l==p: continue
            s,f=sf(p,l); S,ex=Sst(p,s,f); nexact+=ex; tot+=1
            a=n_note(p,l,s); b,amb=n_hh(p,l,s,S); namb+=amb
            c=n_gen(p,l,s,S)
            d[a-b]=d.get(a-b,0)+1; dg[a-c]=dg.get(a-c,0)+1
            key=(s if s<=2 else '>=3',f); BY.setdefault(key,{}); BY[key][a-b]=BY[key].get(a-b,0)+1
        print('p=%d primes=%d exact|S*|=%d ambiguous=%d'%(p,tot,nexact,namb))
        print('  n_p - n_HH(M exact/upper):', dict(sorted(d.items())))
        print('  n_p - n_HH(Thm1 bound)  :', dict(sorted(dg.items())))
        for k in sorted(BY, key=str): print('   (s,f)=',k, dict(sorted(BY[k].items())))
    for p,l in [(5,11),(5,31),(5,7),(5,101),(5,1000003),(5,99999989),(7,197),(7,1373),(7,1000003),(7,99999989),(11,3),(11,727),(11,1000003),(11,9999991),(13,677),(13,1000033),(13,9999991)]:
        s,f=sf(p,l); S,ex=Sst(p,s,f)
        print(p,l,(s,f),'|S*|',S,'exact' if ex else 'bound','note',n_note(p,l,s),'HH(M)',n_hh(p,l,s,S)[0],'HH(Thm1)',n_gen(p,l,s,S))
