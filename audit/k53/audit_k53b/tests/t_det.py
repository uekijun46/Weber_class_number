# Audit test 2: step (c) of span_fast.prove (float64 path and integer path) against an exact, independent value:
# |Nm(det C)| = |det_Z(regular representation of C)| (fmpz_mat.det).  Entries: small, near +-(2^16-1) (float path at the
# edge), and >= 2^16 (integer path).  core >= number of columns, so step (b) does nothing.
import sys, random
sys.path.insert(0,"/home/claude/audit_k53b/src")
from flint import fmpz_poly, fmpz_mat
import span_fast, span
class D: pass
def regmat(e,p):                       # matrix of multiplication by e on Z[x]/Phi_p, basis 1..x^(p-2)
    Phi=fmpz_poly([1]*p); cols=[]
    for j in range(p-1):
        v=(e*fmpz_poly([0]*j+[1]))%Phi; co=[int(c) for c in v.coeffs()]; co+= [0]*(p-1-len(co)); cols.append(co)
    return [[cols[j][i] for j in range(p-1)] for i in range(p-1)]
def exact(rows,cols,p):
    n=len(cols); d=p-1; big=[[0]*(n*d) for _ in range(n*d)]
    for a,r in enumerate(rows):
        for b,q in enumerate(cols):
            m=regmat(r.get(q,fmpz_poly([])),p)
            for i in range(d):
                for j in range(d): big[b*d+i][a*d+j]=m[i][j]
    return abs(int(fmpz_mat(big).det()))
def run(mod,p,n,B,rnd,quiet=True):
    F=D(); F.N=p; A=mod.Ring(p); cols=list(range(1000,1000+n))
    rows=[{q:A.red(fmpz_poly([rnd.randint(-B,B) for _ in range(p-1)])) for q in cols} for _ in range(n)]
    want=exact(rows,cols,p)
    import io,contextlib
    buf=io.StringIO()
    with contextlib.redirect_stdout(buf):
        try: T,g=mod.prove(F,[dict(r) for r in rows],10**9)
        except SystemExit as e: g=("exit",str(e))
    return want,g,buf.getvalue()
rnd=random.Random(7); bad=0; tot=0
for p in (5,7,37,53):
    for n in (2,3):
        if p>=37 and n>2: continue
        for B in (3,2**16-1,2**16,2**40):
            for t in range(3 if p<37 else 2):
                want,g,txt=run(span_fast,p,n,B,rnd); tot+=1
                path="float" if B<2**16 else "int"
                if g!=want and not (want==0 and g==0):
                    bad+=1; print("MISMATCH p=%d n=%d B=%d (%s): exact %s, span_fast %s"%(p,n,B,path,want,g)); print(txt)
print("t_det: %d cases, %d mismatches"%(tot,bad))
# explicit adversarial: every entry = +-(2^16-1) with alternating signs (max partial sums), p=53
p=53; F=D(); F.N=p; A=span_fast.Ring(p)
for sgn in (1,-1):
    rows=[{1000:A.red(fmpz_poly([sgn*(2**16-1)]*(p-2)+[0])),1001:A.red(fmpz_poly([(2**16-1)*(-1)**d for d in range(p-1)]))},
          {1000:A.red(fmpz_poly([(2**16-1)*(-1)**(d//2) for d in range(p-1)])),1001:A.red(fmpz_poly([-(2**16-1)]*(p-1)))}]
    want=exact(rows,[1000,1001],p)
    import io,contextlib
    with contextlib.redirect_stdout(io.StringIO()): T,g=span_fast.prove(F,[dict(r) for r in rows],10**9)
    with contextlib.redirect_stdout(io.StringIO()): T,g2=span.prove(F,[dict(r) for r in rows],10**9)
    print("extreme entries sign %d: exact %d digits, span_fast %s, span.py %s"%(sgn,len(str(want)),"equal" if g==want else "DIFFERENT","equal" if g2==want else "DIFFERENT"))
