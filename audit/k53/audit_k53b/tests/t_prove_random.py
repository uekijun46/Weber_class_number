# Audit test 3: span_fast.prove on random small matrices over A = Z[x]/Phi_p against the exact index of the row module.
# Claim to test: if prove returns g != 0, then [A^T : L] divides g, where T and L are after step (a).
# Entries: 0, +-x^j, non-monomial units (cyclotomic units), non-units.  UNITS = mono and all; core 0, 1, 2; caps.
import sys, random, io, contextlib, math
sys.path.insert(0,"/home/claude/audit_k53b/src")
from flint import fmpz_poly, fmpz_mat
import span_fast, span
class D: pass
def regmat(e,p):
    Phi=fmpz_poly([1]*p); cols=[]
    for j in range(p-1):
        v=(e*fmpz_poly([0]*j+[1]))%Phi; co=[int(c) for c in v.coeffs()]; co+=[0]*(p-1-len(co)); cols.append(co)
    return cols                                  # cols[j] = coefficients of e*x^j
def index(rows,T,p):
    d=p-1; gens=[]
    for r in rows:
        blocks=[regmat(r.get(q,fmpz_poly([])),p) for q in T]
        for j in range(d): gens.append([v for b in blocks for v in b[j]])
    if not gens: return 0
    Hm=fmpz_mat(gens).hnf(); n=len(T)*d; prod=1
    for i in range(n):
        if i>=Hm.nrows() or Hm[i,i]==0: return 0
        prod*=int(Hm[i,i])
    return abs(prod)
def step_a(rows):
    col={}
    for i,r in enumerate(rows):
        for q in r: col.setdefault(q,set()).add(i)
    alive=set(range(len(rows))); ch=True
    while ch:
        ch=False
        for q in sorted(q for q,s in col.items() if len(s)<=1):
            for i in col.pop(q):
                for q2 in rows[i]:
                    if q2!=q: col[q2].discard(i)
                alive.discard(i)
            ch=True
    return sorted(col),[rows[i] for i in sorted(alive)]
def rand_entry(A,p,rnd):
    t=rnd.random()
    if t<0.35: return None
    if t<0.65: return A.mono(rnd.randrange(p),rnd.choice([1,-1]))
    if t<0.8:                                   # cyclotomic unit (1-x^a)/(1-x) times x^j
        a=rnd.randrange(2,p); u=fmpz_poly([1]*a)
        return A.red(u*A.mono(rnd.randrange(p),rnd.choice([1,-1])))
    return A.red(fmpz_poly([rnd.randint(-2,2) for _ in range(p-1)]))
rnd=random.Random(11); stats={"cases":0,"pass":0,"unsound":0,"g0":0,"exit":0,"lt":0,"genpiv":0,"idx_not_ppower":0}
for case in range(600):
    p=rnd.choice([3,5,7]); A=span_fast.Ring(p); nT=rnd.randint(2,6); nr=rnd.randint(nT,nT+5)
    Q=list(range(101,101+nT)); rows=[]
    for _ in range(nr):
        r={}
        for q in Q:
            e=rand_entry(A,p,rnd)
            if e is not None and e!=A.zero: r[q]=e
        if r: rows.append(r)
    if not rows: continue
    T,alive=step_a(rows)
    if not T: continue
    idx=index(alive,T,p)
    for mode in ("mono","all"):
        for core,cap in ((0,None),(1,None),(2,(1,0)),(0,(1,1))):
            span_fast.UNITS=mode; F=D(); F.N=p; stats["cases"]+=1
            try:
                buf=io.StringIO()
                with contextlib.redirect_stdout(buf): T2,g=span_fast.prove(F,[dict(r) for r in rows],core,cap)
                if "units other than" in buf.getvalue(): stats["genpiv"]+=1
                if idx and not span_fast.ppower(idx,p): stats["idx_not_ppower"]+=1
            except SystemExit as e: stats["exit"]+=1; continue
            if T2!=T: print("T differs"); stats["unsound"]+=1
            if g==0: stats["g0"]+=1; continue
            if idx==0 or g%idx!=0: stats["unsound"]+=1; print("UNSOUND p=%d mode=%s core=%d cap=%s: index %d, g %d"%(p,mode,core,cap,idx,g))
            else:
                stats["pass"]+=1
                if g!=idx: stats["lt"]+=1
span_fast.UNITS="mono"
print("t_prove_random:",stats)
