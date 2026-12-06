# Audit test 2b: the float64 path of step (c) has no guard on p.  For p - 1 > 64 the claimed bound
# (p-1) 2^16 2^31 < 2^53 fails.  Compare with the exact value for large p and entries just below 2^16.
import sys, random, io, contextlib
sys.path.insert(0,"/home/claude/audit_k53b/src"); sys.path.insert(0,"/home/claude/audit_k53b/tests")
from flint import fmpz_poly
import span_fast
from t_det import exact, D
rnd=random.Random(3)
for p in (67,131,257):
    F=D(); F.N=p; A=span_fast.Ring(p); cols=[1000,1001]; res=[]
    for t in range(3):
        rows=[{q:A.red(fmpz_poly([(2**16-1-rnd.randint(0,3)) for _ in range(p-1)])) for q in cols} for _ in range(2)]
        rows[1][1001]=A.red(fmpz_poly([(2**16-1)*(-1)**d for d in range(p-1)]))
        want=exact(rows,cols,p)
        with contextlib.redirect_stdout(io.StringIO()): T,g=span_fast.prove(F,[dict(r) for r in rows],10**9)
        res.append("equal" if g==want else "WRONG")
    print("p=%d: %s"%(p,res),flush=True)
