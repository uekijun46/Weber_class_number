# TEST VARIANT of span_export_n.py: no merging of equal ideals, no singleton/pair removal (step (a) of the verifier does it)
# Export (untrusted search data -> certificate for span_n.py) for the layer k_{p^n}.  Input: output files of span_search_n.py.
# Keeps the relations all of whose primes occur in at least two kept relations, and drops relations in which a prime ideal
# occurs with exponent > 1.   python3 span_export_n.py p n OUT FILE [FILE ...] [--Y bound of the factor base]
import sys, pickle, random
from field import Field
args=sys.argv[1:]; Y=10**6
if "--Y" in args: k=args.index("--Y"); Y=int(float(args[k+1])); del args[k:k+2]
p,nl,out=int(args[0]),int(args[1]),args[2]; F=Field(p,nl); N=F.N; rnd=random.Random(1)
rels=[]
for fn in sorted(args[3:]): rels+=pickle.load(open(fn,"rb"))
def factor(x,lp,primes):
    fac={}
    for r in [p]+list(lps(lp)):
        while x%r==0: x//=r; fac[r]=fac.get(r,0)+1
    for q in primes:
        if x==1: break
        while x%q==0: x//=q; fac[q]=fac.get(q,0)+1
    for q in ns:
        if x==1: break
        while x%q==0: x//=q; fac[q]=fac.get(q,0)+1
    return fac if x==1 else None
import flint
fb=[q for q in range(2,Y) if F.split(q) and flint.fmpz(q).is_prime()]
ns=[q for q in range(2,10**6) if q!=p and not F.split(q) and flint.fmpz(q).is_prime() and (q<1000 or pow(q,p-1,p*p)==1)] if nl>1 else []
lps=lambda lp:() if lp is None else ((lp,) if isinstance(lp,int) else tuple(lp))     # the large primes of a relation
cnt={}
for r in rels:
    for l in lps(r[3]): cnt[l]=cnt.get(l,0)+1
Rq={}; rows=[]; seenI=set()
for c,coef,x,lp in rels:
    if any(cnt[l]<2 for l in lps(lp)): continue
    fac=factor(x,lp,fb)
    if fac is None: continue
    ok=True; pat=[]
    for q,k in fac.items():
        if q==p or not F.split(q): continue
        if q not in Rq: Rq[q]=F.periods_mod(q,rnd)
        R=Rq[q]; J=[j for j in range(N) if (c+sum(a*R[(i+j)%N] for i,a in coef))%q==0]
        if len(J)!=k: ok=False; break
        pat.append((q,J))
    if not ok or not pat: continue
    # one relation for each ideal up to the Galois group (unit multiples and conjugates give the same row up to a unit of A)
    key=min(tuple(sorted((q,tuple(sorted((j-t)%N for j in J))) for q,J in pat)) for t in range(N))
    seenI.add(key); rows.append((c,coef,fac))
alive=set(range(len(rows))); ch=False
while ch:
    occ={}
    for i in alive:
        for q in rows[i][2]:
            if q!=p and F.split(q): occ[q]=occ.get(q,0)+1
    bad={i for i in alive if any(q!=p and F.split(q) and occ[q]<2 for q in rows[i][2])}; ch=bool(bad); alive-=bad
# Two primes that occur in the same two relations and in no other relation give only a submodule of index p (the two entries
# form a 2 x 2 matrix whose determinant is a unit times 1 - x^m).  Such relations are removed, and the first step is repeated.
ch=False
while ch:
    sup={}
    for i in alive:
        for q in rows[i][2]:
            if q!=p and F.split(q): sup.setdefault(q,[]).append(i)
    grp={}
    for q,s in sup.items():
        if len(s)==2: grp.setdefault(tuple(s),[]).append(q)
    bad={i for s,qs in grp.items() if len(qs)>=2 for i in s}; alive-=bad; ch=bool(bad)
    while True:
        occ={}
        for i in alive:
            for q in rows[i][2]:
                if q!=p and F.split(q): occ[q]=occ.get(q,0)+1
        bad={i for i in alive if any(q!=p and F.split(q) and occ[q]<2 for q in rows[i][2])}
        if not bad: break
        alive-=bad; ch=True
with open(out,"w") as f:
    f.write("# field %d %d\n# relations for span_n.py: c | i:a ... | factorization of |N(c + sum a_i eta_i)|\n"%(p,nl))
    for i in sorted(alive):
        c,coef,fac=rows[i]
        f.write("%d | %s | %s\n"%(c," ".join("%d:%d"%(i_,a) for i_,a in coef)," ".join("%d^%d"%(q,k) for q,k in sorted(fac.items()))))
print("relations read %d, distinct ideals up to the Galois group %d, written %d"%(len(rels),len(rows),len(alive)))
