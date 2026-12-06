# M3: what goes wrong if the prime above q is NOT the same in every row (each row uses its own random choice among the
# p valid primes).  Field: conductor 163, degree 3, class number 4.  Consistent choice (as span_fast does): gcd 4.
import sys, random, io, contextlib
sys.path.insert(0,"/home/claude/audit_k53b/src")
from flint import fmpz_poly
import span_test, span_fast_ctl as sf
for (l,d,B,Y,h) in ((163,3,6,150,4),(313,3,6,150,7)):
    F=span_test.PrimeConductorField(l,d); F.n=1; N=F.N; A=sf.Ring(N)
    rels=span_test.relations(F,B,Y); Rc={}
    good=[]
    for c,coef,fac in rels:
        ok=True
        for q,k in fac:
            if q not in Rc: Rc[q]=sf.periods(F,q)
            if sum(1 for j in range(N) if (c+sum(a*Rc[q][(i+j)%N] for i,a in coef))%q==0)!=k: ok=False
        if ok: good.append((c,coef,fac))
    with contextlib.redirect_stdout(io.StringIO()): T,g=sf.prove(F,sf.relation_rows(F,good),0)
    res=[]
    for seed in range(8):
        rnd=random.Random(seed); rows=[]
        for c,coef,fac in good:
            row={}
            for q,k in fac:
                s=rnd.randrange(N); R=Rc[q][s:]+Rc[q][:s]          # another VALID prime above q, chosen per row
                J=[j for j in range(N) if (c+sum(a*R[(i+j)%N] for i,a in coef))%q==0]
                if len(J)!=k: raise SystemExit("unexpected")
                e=[0]*N
                for j in J: e[j]=1
                row[q]=A.red(fmpz_poly(e))
            row={q:v for q,v in row.items() if v!=A.zero}
            if row: rows.append(row)
        try:
            with contextlib.redirect_stdout(io.StringIO()): T2,g2=sf.prove(F,rows,0)
        except SystemExit as e: g2="exit"
        res.append(g2)
    print("conductor %d (h=%d): consistent prime: gcd %s; per-row random prime (8 seeds): gcds %s"%(l,h,g,res))
