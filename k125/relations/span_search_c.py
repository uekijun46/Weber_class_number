# Search (NOT rigorous; the output is checked by span_n.py): relations for the layer k_{p^n} from small elements.
# Same as span_search_n.py, with the norms computed by the C helper norms_c.c (compiled to $NORMS_SO, default ./norms_c.so).
# Elements: c + sum_{i in I} s_i eta_i with |I| = w, s_i = +-1, c in -2..2, one element for each orbit under Gal(k_p/Q) and sign.
# The norm is computed modulo six or more primes l = 1 mod p^2 with numpy; an element is kept if its norm is
#   p^a * (split primes below Y) * (at most two more primes below LP).
#   python3 span_search_c.py p n w J:j Y LP OUT      (the part j of J of the supports; needs numpy)
import sys, math, itertools, pickle, time, numpy as np, flint
from field import Field
AMAX=1; CMAX=2; NEW=False; NSB=10**4   # --ns b: non-split primes below b are removed from the norms                 # optional: --A a (coefficients |a_i| <= a), --C c (|c| <= c), --new (only elements not
if "--A" in sys.argv: k=sys.argv.index("--A"); AMAX=int(sys.argv[k+1]); del sys.argv[k:k+2]       # searched with a = 1, c = 2)
if "--C" in sys.argv: k=sys.argv.index("--C"); CMAX=int(sys.argv[k+1]); del sys.argv[k:k+2]
if "--ns" in sys.argv: k=sys.argv.index("--ns"); NSB=int(float(sys.argv[k+1])); del sys.argv[k:k+2]
NLP=2
RAND=0
if "--rand" in sys.argv: k=sys.argv.index("--rand"); RAND=int(float(sys.argv[k+1])); del sys.argv[k:k+2]   # k125: RAND random canonical supports (seed j0) instead of the part j0 of J
if "--lp3" in sys.argv: NLP=3; sys.argv.remove("--lp3")              # allow three large primes
if "--new" in sys.argv: NEW=True; sys.argv.remove("--new")
p,nl,w=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]); J,j0=[int(u) for u in sys.argv[4].split(":")]; Y,LP,out=int(float(sys.argv[5])),int(float(sys.argv[6])),sys.argv[7]
F=Field(p,nl); N=F.N; M=F.M
ls=[]; l=(2**31//M)*M+1
nls=max(6,math.ceil(N*math.log2(1.2*math.sqrt(w*(p-1))*AMAX+CMAX/2)/31))    # enough primes for almost all norms (6 lose many norms for p >= 53)
while len(ls)<nls:
    l-=M
    if flint.fmpz(l).is_prime(): ls.append(l)
Rl=[np.array(F.periods_mod(l),dtype=np.int64) for l in ls]
Mc=math.prod(ls); cf=[(Mc//l)*pow(Mc//l,-1,l) for l in ls]
fb=[q for q in range(2,Y) if F.split(q) and flint.fmpz(q).is_prime()]; P=flint.fmpz(math.prod(fb)); Pi=math.prod(fb)
# non-split primes that can divide a norm of moderate size (q^f with f < N needs q^(p-1) = 1 mod p^2); harmless if the proper subfields have class number 1
ns=[q for q in range(2,NSB) if q!=p and not F.split(q) and flint.fmpz(q).is_prime() and (q<1000 or pow(q,p-1,p*p)==1)] if nl>1 else []
NS=math.prod(ns) if ns else 1; PALL=flint.fmpz(Pi*NS)
vals=[v for v in range(-AMAX,AMAX+1) if v]
sg=np.array([(a,)+s for a in range(1,AMAX+1) for s in itertools.product(vals,repeat=w-1)],dtype=np.int64); cs=np.array(list(range(-CMAX,CMAX+1)),dtype=np.int64)
# with --new, (coefficients, c) pairs with all |a_i| = 1 and |c| <= 2 are skipped below (they were searched before)
old1=np.array([all(abs(v)==1 for v in s) for s in sg.tolist()]); oldc=np.abs(cs)<=2
def canonical(I):                          # I: sorted, contains 0; True if I is the smallest among its translates that contain 0
    for a in I[1:]:
        if tuple(sorted((i-a)%N for i in I))<I: return False
    return True
def supports():
    if RAND:
        import random as _r
        rg=_r.Random(1000003*j0+w); got=set()
        while len(got)<RAND:
            I=(0,)+tuple(sorted(rg.sample(range(1,N),w-1)))
            if I not in got and canonical(I): got.add(I); yield I
        return
    for t,idx in enumerate(itertools.combinations(range(1,N),w-1)):
        if t%J==j0 and canonical((0,)+idx): yield (0,)+idx
rels=[]; n=0; t0=time.time(); tn=tp=0
import ctypes, os
lib=ctypes.CDLL(os.environ.get("NORMS_SO","./norms_c.so"))
K=len(ls); NL=K+1
la=np.array(ls,dtype=np.uint32); mua=np.array([(1<<64)//l for l in ls],dtype=np.uint64)
Ra=np.ascontiguousarray(np.array(Rl,dtype=np.uint32))
inva=np.array([pow(math.prod(ls[:k]),-1,ls[k]) if k else 1 for k in range(K)],dtype=np.uint32)
def limbs(x): return [(x>>(32*t))&0xffffffff for t in range(NL)]
Lka=np.array([limbs(math.prod(ls[:k])) for k in range(K)],dtype=np.uint32)
Lkmod=np.array([[math.prod(ls[:i])%ls[k] for i in range(K)] for k in range(K)],dtype=np.uint32)
sga=np.ascontiguousarray(sg.astype(np.int32)); csa=cs.astype(np.int32)
P_=lambda arr,t: arr.ctypes.data_as(ctypes.POINTER(t))
def batch(Is):
    global n,tn,tp
    t=time.time(); I=np.ascontiguousarray(np.array(Is,dtype=np.int32)); S=len(Is)
    out=np.zeros((S*len(sg)*len(cs),NL),dtype=np.uint32)
    lib.norms(N,K,P_(la,ctypes.c_uint32),P_(mua,ctypes.c_uint64),P_(Ra,ctypes.c_uint32),S,w,P_(I,ctypes.c_int32),len(sg),P_(sga,ctypes.c_int32),
              len(cs),P_(csa,ctypes.c_int32),P_(inva,ctypes.c_uint32),NL,P_(Lka,ctypes.c_uint32),P_(Lkmod,ctypes.c_uint32),P_(out,ctypes.c_uint32))
    by=out.tobytes(); st=4*NL
    acc=[int.from_bytes(by[i*st:(i+1)*st],"little") for i in range(len(out))]
    tn+=time.time()-t; t=time.time(); n+=len(acc); half=Mc//2
    acc=[x if x<=half else Mc-x for x in acc]
    for k0 in range(0,len(acc),256):
        blk=acc[k0:k0+256]; lev=[[flint.fmpz(x) if x>1 else flint.fmpz(3) for x in blk]]
        while len(lev[-1])>1:
            a=lev[-1]; lev.append([a[i]*a[i+1] if i+1<len(a) else a[i] for i in range(0,len(a),2)])
        r=[PALL%lev[-1][0]]
        for a in reversed(lev[:-1]): r=[r[i//2]%a[i] for i in range(len(a))]
        for k,(x,rr) in enumerate(zip(blk,r),k0):
            if x<2: continue
            m=x
            while m%p==0: m//=p
            g=math.gcd(m,int(rr))
            while g>1: m//=g; g=math.gcd(m,g)
            if m>=LP**NLP: continue
            if m!=1 and pow(m,p-1,M)!=1: continue          # a product of split primes is 1 modulo M after the power p-1
            two=None
            if m!=1 and not (m<LP and flint.fmpz(m).is_prime() and F.split(m)):
                if not flint.fmpz(m).is_prime():
                    fc=flint.fmpz(m).factor()
                    if 2<=len(fc)<=NLP and all(e==1 and int(q)<LP and F.split(int(q)) for q,e in fc): two=tuple(int(q) for q,e in fc)
                if two is None: continue
            if m==1 and math.gcd(x,int(rr)%x if False else int(P%flint.fmpz(x)))==1: continue      # no split prime at all
            b,rem=divmod(k,len(sg)*len(cs)); si,c=divmod(rem,len(cs))
            if NEW and old1[si] and oldc[c]: continue
            rels.append((int(cs[c]),[(int(i),int(a)) for i,a in zip(Is[b],sg[si])],x,(two if two else m) if m!=1 else None))
    tp+=time.time()-t
B=max(1,200000//(len(sg)*len(cs))); cur=[]
for I in supports():
    cur.append(I)
    if len(cur)==B: batch(cur); cur=[]
if cur: batch(cur)
pickle.dump(rels,open(out,"wb"))
print("k_{%d^%d}, weight %d, part %d of %d: %d elements in %.0fs (norms %.0fs, tests %.0fs); kept %d (full %d, one large prime %d)"%(p,nl,w,j0,J,n,time.time()-t0,tn,tp,len(rels),sum(1 for r in rels if r[3] is None),sum(1 for r in rels if isinstance(r[3],int)))+"; two large primes %d"%sum(1 for r in rels if isinstance(r[3],tuple)),flush=True)
