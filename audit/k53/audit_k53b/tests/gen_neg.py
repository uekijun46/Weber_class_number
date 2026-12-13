# Corrupted k_37 certificates for the negative tests.  The corrupted / inserted row is placed FIRST so that a rejection in
# the relation check happens before the periods of the other primes are computed.
import sys, random
sys.path.insert(0,"/home/claude/audit_k53b/src")
from flint import fmpz_poly
import verify
F=verify.K(37,1); p=F.p; M=F.M; N=F.N
src="/home/claude/audit_k53b/data/k37_cert.txt"; D="/home/claude/audit_k53b/neg/"
lines=open(src).read().splitlines(); head=[l for l in lines if l.startswith("#")]; body=[l for l in lines if l and not l.startswith("#")]
def parse(l):
    c,co,fa=l.split("|"); return int(c),verify.parse_coef(co),[(int(t.split("^")[0]),int(t.split("^")[1])) for t in fa.split()]
def fmt(c,coef,fac): return "%d | %s | %s"%(c," ".join("%d:%d"%(i,a) for i,a in coef)," ".join("%d^%d"%(q,k) for q,k in sorted(fac)))
def toG(c,coef):                                      # element of the group ring Z[t]/(t^M - 1)
    b=[0]*M; b[0]=c
    for i,a in coef:
        for e in F.exps[i]: b[e]+=a
    return b
def fromG(b):
    for ex in F.exps:
        if len(set(b[e] for e in ex))!=1: raise ValueError("not H-invariant")
    if len(set(b[p*k] for k in range(1,p)))!=1: raise ValueError("not invariant on p Z")
    c=b[0]-b[p]; return c,[(i,b[F.exps[i][0]]) for i in range(N) if b[F.exps[i][0]]]
def mul(x,y):
    P=fmpz_poly(toG(*x))*fmpz_poly(toG(*y)); co=[int(v) for v in P.coeffs()]; b=[0]*M
    for e,v in enumerate(co): b[e%M]+=v
    return fromG(b)
def shift(coef,s): return sorted(((i+s)%N,a) for i,a in coef)
def write(name,rows):
    open(D+name,"w").write("\n".join(head+rows)+"\n")
rnd=random.Random(2026)
c0,coef0,fac0=parse(body[0])
# N1: one coefficient changed
co=list(coef0); co[0]=(co[0][0],co[0][1]+1); write("N1_coef.txt",[fmt(c0,co,fac0)]+body[1:])
# N2: one prime of the factorization replaced by another split prime with the same exponent
q,k=[t for t in fac0 if t[0]!=p][0]; q2=q+1
while not (verify.is_prime(q2) and F.split(q2)): q2+=1
write("N2_prime.txt",[fmt(c0,coef0,[(q2 if r==q else r,e) for r,e in fac0])]+body[1:])
# N3: beta^2 (valuation 2 at ONE prime above q; norm factorization correct) inserted first
for l in body:
    c,coef,fac=parse(l)
    if any(k==1 and q!=p for q,k in fac): break
b2=mul((c,coef),(c,coef)); fac2=[(q,2*k) for q,k in fac]
ok=F.norm(*b2)==__import__("math").prod(q**k for q,k in fac2)
print("N3 beta^2: norm consistent:",ok, "row:",fmt(*b2,fac2)[:100])
write("N3_square.txt",[fmt(*b2,fac2)]+body)
# P3: beta * tau(beta): two DIFFERENT primes above each q (valid relation) - positive control
bt=mul((c,coef),(c,shift(coef,1))); okp=F.norm(*bt)==__import__("math").prod(q**k for q,k in fac2)
print("P3 beta*tau(beta): norm consistent:",okp)
write("P3_beta_taubeta.txt",[fmt(*bt,fac2)]+body)
# N6: every row replaced by its conjugate tau^s(alpha), s random per row (valid; changes WHICH prime contains alpha)
rows6=[]
for l in body:
    c,coef,fac=parse(l); rows6.append(fmt(c,shift(coef,rnd.randrange(N)),fac))
write("N6_conjugates.txt",rows6)
# N7: header of another field
write("N7_header.txt",[l for l in body]); s=open(D+"N7_header.txt").read().replace("# field 37 1","# field 41 1",1); open(D+"N7_header.txt","w").write(s)
# N8: drop all rows containing the smallest prime of T (691) but one
keep=[]; seen=False
for l in body:
    c,coef,fac=parse(l)
    if any(q==691 for q,k in fac):
        if seen: continue
        seen=True
    keep.append(l)
print("N8: rows",len(keep),"of",len(body)); write("N8_drop691.txt",keep)
# N9: drop 25 % of the rows at random
keep=[l for l in body if rnd.random()>=0.25]; print("N9: rows",len(keep)); write("N9_drop25.txt",keep)
# N10: an element of norm +-1 times beta: a coefficient change keeping the norm? (alpha -> -alpha): valid
c,coef,fac=parse(body[0]); write("N10_negate.txt",[fmt(-c,[(i,-a) for i,a in coef],fac)]+body[1:])
