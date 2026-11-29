# Tests of span_n.py on cyclic fields of degree d = p^n and prime conductor l (d | l-1), with known class groups (PARI).
# The module structure over Z[zeta_d] needs class number 1 for the subfield of degree d/p; the test checks it with PARI.
# If h = 1, span_n.prove must give a gcd that is 1 or a power of p.  If h > 1 and T contains primes with non-principal ideals,
# the gcd must not be 1 nor a power of p.
#   python3 span_n_test.py l d B Y      (all elements with |c|, |a_i| <= B and at most W nonzero a_i; split primes < Y)
import sys, itertools, math, random
from verify import need, is_prime
import span, span_n
from span_test import PrimeConductorField
class PCF(PrimeConductorField):
    def __init__(self,l,d):
        need(is_prime(l) and (l-1)%d==0,"field"); self.p=l; self.M=l; self.N=d
        self.g=g=next(x for x in range(2,l) if all(pow(x,(l-1)//r,l)!=1 for r in range(2,l) if (l-1)%r==0 and is_prime(r)))
        self.H=[pow(g,d*t,l) for t in range((l-1)//d)]
        self.exps=[[pow(g,i,l)*h%l for h in self.H] for i in range(d)]
        need(sorted(e for ex in self.exps for e in ex)==list(range(1,l)),"cosets")
        self.aux=[]; a=(2**61//l)*l+1
        while len(self.aux)<40:
            a+=l
            if not is_prime(a): continue
            z=next(pow(x,(a-1)//l,a) for x in range(2,200) if pow(x,(a-1)//l,a)!=1)
            self.aux.append((a,[sum(pow(z,e,a) for e in ex)%a for ex in self.exps]))
def pari_info(l,d):
    import cypari2; pari=cypari2.Pari(); pari.allocatemem(2*10**9)
    pol=pari("polsubcyclo(%d,%d)"%(l,d)); bnf=pari.bnfinit(pari.polredbest(pol),1); h=int(bnf.bnf_get_no())
    p=next(r for r in range(2,d+1) if d%r==0)
    hs=int(pari.bnfinit(pari.polredbest(pari("polsubcyclo(%d,%d)"%(l,d//p))),1).bnf_get_no()) if d>p else 1
    return h,hs,[int(x) for x in bnf.bnf_get_cyc()]
def relations(F,B,W,Y,rnd,cap):
    N=F.N; out=[]; seen=set(); cache={}
    def f_of(q):
        f=1
        while pow(q,f,F.M)!=1: f+=1
        return f
    sp=[q for q in range(2,Y) if is_prime(q) and F.split(q) and f_of(q)<=FMAX]
    def nonsplit_ok(x):
        q=2
        while x>1 and q*q<=x and q<Y:
            if x%q==0:
                if F.split(q): return None
                while x%q==0: x//=q
            q+=1
        return x
    bad=[q for q in range(2,Y) if is_prime(q) and F.split(q) and q not in set(sp)]
    tries=0; seenI=set()
    while len(out)<cap and tries<400*cap:
        tries+=1; w=rnd.randint(1,W); I=sorted(rnd.sample(range(N),w)); c=rnd.randint(-B,B)
        coef=[(i,rnd.choice([v for v in range(-B,B+1) if v])) for i in I]
        key=(c,tuple(coef))
        if key in seen: continue
        seen.add(key); x=F.norm(c,coef)
        if x<2: continue
        while x%F.p==0: x//=F.p
        fac=[]
        if any(x%q==0 for q in bad): continue
        for q in sp:
            if x%q==0:
                k=0
                while x%q==0: x//=q; k+=1
                fac.append((q,k))
        # the rest must consist of non-split primes (harmless, the subfields have class number 1)
        q=2; ok=True; y=x
        while y>1 and q<Y:
            if y%q==0:
                while y%q==0: y//=q
            q+=1
        if y!=1 or not fac: continue
        good=True
        for q,k in fac:
            if q not in cache: cache[q]=span_n.periods(F,q)
            if sum(1 for j in range(N) if (c+sum(a*cache[q][(i+j)%N] for i,a in coef))%q==0)!=k: good=False
        if good:
            # one element for each ideal up to the Galois group: key = smallest translate of the pattern of prime ideals
            pat=[(q,frozenset(j for j in range(N) if (c+sum(a*cache[q][(i+j)%N] for i,a in coef))%q==0)) for q,k in fac]
            key=min(tuple(sorted((q,tuple(sorted((j-t)%N for j in J))) for q,J in pat)) for t in range(N))
            if key not in seenI: seenI.add(key); out.append((c,coef,fac))
    return out
if __name__=="__main__":
    l,d,B,W,Y,cap=[int(v) for v in sys.argv[1:7]]; FMAX=int(sys.argv[7]) if len(sys.argv)>7 else 4; F=PCF(l,d)
    h,hs,cyc=pari_info(l,d); print("field of degree %d, conductor %d: PARI class group %s, subfield class number %d"%(d,l,cyc,hs),flush=True)
    need(hs==1,"the subfield of degree d/p must have class number 1")
    rels=relations(F,B,W,Y,random.Random(1),cap)
    T,g=span_n.prove(F,span_n.relation_rows(F,rels),0)
    p=span_n.ring_of(d).p
    print("%d relations, T has %d primes (smallest %s); gcd of step (c): %d"%(len(rels),len(T),T[:8],g))
    ok=g!=0 and span.ppower(g,p)
    print("expected: %s"%("gcd 1 or a power of %d"%p if h==1 else "not 1 nor a power of %d (class number %d)"%(p,h)))
    need(ok if h==1 else (g>1 and not ok),"TEST FAILED" if g!=0 else "TEST WITHOUT RESULT")
    print("TEST PASSED")
