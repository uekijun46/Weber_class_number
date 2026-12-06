# Post-processing of k53s.c candidates (search only, NOT rigorous): same classification as span_search_c.py.
# Writes the pickle format read by span_export.py: list of (c, [(i, a), ...], |N|, lp) with lp None, int or tuple.
#   python3 k53post.py p Y LP NLP OUT.pkl CAND [CAND ...]
import sys, pickle, math, flint
p,Y,LP,NLP,out=int(sys.argv[1]),int(float(sys.argv[2])),int(float(sys.argv[3])),int(sys.argv[4]),sys.argv[5]
M=p*p; split=lambda q: q!=p and pow(q,p-1,M)==1
rels=[]; bad=0
for fn in sys.argv[6:]:
    for line in open(fn):
        if line.startswith("#"): continue
        fs=line.split("|"); cs,coefs,xs,ms=fs[:4]; lpl=[int(v) for v in fs[4].split()] if len(fs)>4 else None; c=int(cs); coef=[(int(t.split(":")[0]),int(t.split(":")[1])) for t in coefs.split()]
        x=int(xs,16); m=int(ms)
        # consistency: x = p^a * (factor-base part) * m with m free of primes < Y
        y=x
        while y%p==0: y//=p
        if y%m: bad+=1; continue
        if m>=LP**NLP: continue
        if lpl is not None:      # factored by k53s.c: check it
            if math.prod(lpl)!=m or len(set(lpl))!=len(lpl) or len(lpl)>NLP or not all(q<LP and split(q) and flint.fmpz(q).is_prime() for q in lpl): bad+=1; continue
            rels.append((c,coef,x,None if not lpl else (lpl[0] if len(lpl)==1 else tuple(lpl)))); continue
        if m!=1 and pow(m,p-1,M)!=1: continue
        two=None
        if m!=1 and not (m<LP and flint.fmpz(m).is_prime() and split(m)):
            if not flint.fmpz(m).is_prime():
                fc=flint.fmpz(m).factor()
                if 2<=len(fc)<=NLP and all(e==1 and int(q)<LP and split(int(q)) for q,e in fc): two=tuple(int(q) for q,e in fc)
            if two is None: continue
        rels.append((c,coef,x,(two if two else m) if m!=1 else None))
pickle.dump(rels,open(out,"wb"))
print("relations %d (no large prime %d, 1: %d, 2: %d, 3: %d); inconsistent lines %d"%(len(rels),sum(1 for r in rels if r[3] is None),
  sum(1 for r in rels if isinstance(r[3],int)),sum(1 for r in rels if isinstance(r[3],tuple) and len(r[3])==2),sum(1 for r in rels if isinstance(r[3],tuple) and len(r[3])==3),bad))
