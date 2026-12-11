# Yield / filtering model for k53 relations (search data only; nothing here is rigorous).
#   python3 analyze.py [--LP x] [--NLP k] [--sim R1,R2,...] [--seed s] [--p p] [--wmin w] [--bands Y2] FILES.pkl ...
# (--wmin, --bands added on branch weekend/k59-plan: only relations of weight >= w; coverage of the bands from Y to Y2 in the model)
# 1. statistics of the relations (number of large primes, distinct large primes, repeats)
# 2. singleton removal on the actual data
# 3. scale-up model: synthetic relations with the same "shape" (number of primes per size band, from random templates)
#    but random prime identities (uniform among split primes of the band); singleton removal at scale R.
import sys, pickle, math, random, collections, glob
import numpy as np
args=sys.argv[1:]; opt={}
for k in ["--LP","--NLP","--sim","--seed","--Y","--p","--bands","--wmin"]:
    if k in args: i=args.index(k); opt[k]=args[i+1]; del args[i:i+2]
LPmax=float(opt.get("--LP",1e10)); NLPmax=int(opt.get("--NLP",3)); Y=int(float(opt.get("--Y",1e6)))
p=int(opt.get("--p",53)); M=p*p; COV=10**6; rnd=random.Random(int(opt.get("--seed",1)))
rels=[]
for fn in args:
    for f in sorted(glob.glob(fn)): rels+=pickle.load(open(f,"rb"))
lps=lambda lp:() if lp is None else ((lp,) if isinstance(lp,int) else tuple(lp))
rels=[r for r in rels if len(lps(r[3]))<=NLPmax and all(q<LPmax for q in lps(r[3]))]
if "--wmin" in opt: rels=[r for r in rels if len(r[1])>=int(opt["--wmin"])]   # weekend/k59-plan: templates of weight >= wmin
# factor the factor-base part
s=np.ones(Y,dtype=bool); s[:2]=False
for i in range(2,int(Y**.5)+1):
    if s[i]: s[i*i::i]=False
fb=[int(q) for q in np.nonzero(s)[0] if q!=p and pow(int(q),p-1,M)==1]
NCOV=sum(1 for q in fb if q<COV)
def primes_of(r):
    x=r[2]
    for q in lps(r[3]):
        assert x%q==0; x//=q
    while x%p==0: x//=p
    out=list(lps(r[3]))
    for q in fb:
        if x==1: break
        if x%q==0:
            out.append(q)
            while x%q==0: x//=q
    assert x==1, "unfactored part"
    return out
P=[primes_of(r) for r in rels]
cnt=collections.Counter(len(lps(r[3])) for r in rels)
lpc=collections.Counter(q for r in rels for q in lps(r[3]))
print("relations %d: by number of large primes %s"%(len(rels),dict(sorted(cnt.items()))))
print("distinct large primes %d, occurring >=2: %d, >=3: %d; large-prime incidences %d"%(len(lpc),sum(1 for v in lpc.values() if v>=2),sum(1 for v in lpc.values() if v>=3),sum(lpc.values())))
fbc=collections.Counter(q for ps in P for q in ps if q<Y)
print("factor-base primes hit: %d of %d (hit >= 2: %d); mean primes per relation %.2f"%(len(fbc),len(fb),sum(1 for v in fbc.values() if v>=2),np.mean([len(x) for x in P]) if P else 0))
def singleton(sets):
    alive=set(range(len(sets)))
    while True:
        c=collections.Counter(q for i in alive for q in sets[i])
        bad={i for i in alive if any(c[q]<2 for q in sets[i])}
        if not bad: break
        alive-=bad
    cols=set(q for i in alive for q in sets[i])
    # peeling: a relation with exactly one prime outside the set proves that prime too (exponent 1 assumed)
    T=set(cols); ch=True
    while ch:
        ch=False
        for i in range(len(sets)):
            out=[q for q in sets[i] if q not in T]
            if len(out)==1: T.add(out[0]); ch=True
    return len(alive),len(cols),sum(1 for q in cols if isinstance(q,int) and q<COV),sum(1 for q in T if isinstance(q,int) and q<COV)
r,c,cov,cov2=singleton(P)
print("actual data after singleton removal: rows %d, cols %d, split primes < 1e6 covered %d of %d (with peeling %d)"%(r,c,cov,NCOV,cov2))
if "--sim" in opt and P:
    # band = quarter octave of q; number of split primes in a band ~ (b - a) / (log q (p - 1))
    band=lambda q:int(4*math.log2(q))
    fbband=collections.defaultdict(list)
    for q in fb: fbband[band(q)].append(q)
    def nsplit(b):
        a,bb=2**(b/4),2**((b+1)/4)
        return max(1,int((bb-a)/math.log((a+bb)/2)/(p-1)))
    shapes=[[band(q) for q in ps] for ps in P]
    nprng=np.random.default_rng(int(opt.get("--seed",1)))
    bands=sorted(set(b for sh in shapes for b in sh))
    def sim(R):
        # labels: q itself for real factor-base primes (q < Y, band fully below Y), else band*2^40 + random index
        idx=nprng.integers(0,len(shapes),R)
        rows=[]; cols=[]
        for r,t in enumerate(idx):
            for b in shapes[t]:
                if b in fbband and (2**((b+1)/4)<=Y or nprng.random()<len(fbband[b])/max(len(fbband[b]),nsplit(b))): lab=fbband[b][nprng.integers(len(fbband[b]))]
                else: lab=(b<<40)+int(nprng.integers(nsplit(b)))
                rows.append(r); cols.append(lab)
        rows=np.array(rows,dtype=np.int64); cols=np.array(cols,dtype=np.int64)
        u,ci=np.unique(cols,return_inverse=True)
        # drop duplicate (row, col) pairs
        key=np.unique(rows*len(u)+ci); rows=key//len(u); ci=key%len(u)
        alive=np.ones(R,dtype=bool)
        while True:
            m=alive[rows]; cnt=np.bincount(ci[m],minlength=len(u))
            badr=np.unique(rows[m & (cnt[ci]<2)])
            if len(badr)==0: break
            alive[badr]=False
        m=alive[rows]; incore=np.zeros(len(u),dtype=bool); incore[ci[m]]=True
        # peeling
        T=incore.copy()
        while True:
            outside=~T[ci]; per=np.bincount(rows[outside],minlength=R)
            sel=outside & (per[rows]==1)
            new_=np.unique(ci[sel]); new_=new_[~T[new_]]
            if len(new_)==0: break
            T[new_]=True
        small=(u<COV)
        cntall=np.bincount(ci,minlength=len(u)); big=(u>=COV)
        print("   [model R=%d: distinct primes >= 1e6: %d, occurring >= 2: %d]"%(R,int(big.sum()),int((big&(cntall>=2)).sum())))
        if "--bands" in opt:   # weekend/k59-plan: coverage of the model's labels (split primes) above Y, per quarter-octave band
            lb=u>>40; out=[]
            for bb in range(int(4*math.log2(Y)),int(4*math.log2(float(opt["--bands"])))+1):
                ns=nsplit(bb); k=int((incore&(lb==bb)&(u>=(1<<40))).sum())
                out.append("%.2e:%d/%d"%(2**(bb/4),k,ns))
            print("   [model R=%d: labels in the core per band (band start: in core / split primes in the band): %s]"%(R," ".join(out)))
        return int(alive.sum()),int(incore.sum()),int((incore&small).sum()),int((T&small).sum())
    for R in [int(float(v)) for v in opt["--sim"].split(",")]:
        r,c,cov,cov2=sim(R)
        print("model R=%d: after singleton removal rows %d, cols %d (excess %d), split primes < 1e6 covered %d of %d (with peeling %d)"%(R,r,c,r-c,cov,NCOV,cov2),flush=True)
