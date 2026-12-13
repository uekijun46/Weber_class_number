# fexport's composition: S(S(F) & P) == S(F & P), and LP-core superset step, on random hypergraphs (labels >= 1000 = "large").
import sys, random, numpy as np
sys.path.insert(0,"/home/claude/audit_k53b/src")
from k53fast import core_smax, core_singleton
rnd=random.Random(3); bad=0; nonempty=0
for t in range(2000):
    n=rnd.randrange(2,200); nl=rnd.randrange(2,120)
    sets=[sorted(set(rnd.randrange(nl)+(1000 if rnd.random()<0.4 else 0) for _ in range(rnd.randrange(1,5)))) for _ in range(n)]
    if rnd.random()<0.5:
        for _ in range(rnd.randrange(1,4)):
            a,b=rnd.sample(range(n),2); x,y=5000+2*t,5001+2*t; sets[a]+= [x,y]; sets[b]+=[x,y]
    P=np.array([rnd.random()<0.9 for _ in range(n)])
    Fa=np.array([rnd.random()<0.9 for _ in range(n)])                       # "factors"
    # span_export: S(F & P);  fexport: LP-core -> S(F & LPcore) -> check on S only -> S(S1 & P)
    want=core_smax(sets,Fa&P)
    lab=[[q for q in s if q>=1000] for s in sets]
    lpc=core_singleton(lab)                                              # computed on all rows (count filter (1) only)
    S1=core_smax(sets,Fa&lpc); got=core_smax(sets,S1&P)
    if not np.array_equal(want,got): bad+=1
    nonempty+=bool(want.any())
print("t_core_compose: 2000 cases (%d nonempty), %d mismatches"%(nonempty,bad))
