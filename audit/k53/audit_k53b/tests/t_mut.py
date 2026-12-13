# Mutation tests of span_fast (copies; the audited file is not changed).
import sys, random, io, contextlib
sys.path.insert(0,"/home/claude/audit_k53b/src")
from flint import fmpz_poly, nmod_poly
import verify, span_fast
F=verify.K(37,1); N=F.N
cert="/home/claude/audit_k53b/data/k37_cert.txt"
def first_rows(n):
    out=[]
    for x in span_fast.read_cert(F,cert):
        out.append(x)
        if len(out)>=n: return out
orig=span_fast.periods
# M1: R_i -> R_(2i): not the image of a ring homomorphism
span_fast.periods=lambda F,q:(lambda R:[R[(2*i)%F.N] for i in range(F.N)])(orig(F,q))
try:
    with contextlib.redirect_stdout(io.StringIO()): span_fast.relation_rows(F,first_rows(300)); print("M1 (R_i -> R_2i): NOT rejected")
except SystemExit as e: print("M1 (R_i -> R_2i): rejected:",str(e)[:90])
# M1b: R from the wrong prime q' (periods of the next split prime, reduced mod q)
def wrongq(F,q):
    q2=q+1
    while not (verify.is_prime(q2) and F.split(q2)): q2+=1
    return [r%q for r in orig(F,q2)]
span_fast.periods=wrongq
try:
    with contextlib.redirect_stdout(io.StringIO()): span_fast.relation_rows(F,first_rows(300)); print("M1b (periods of another prime): NOT rejected")
except SystemExit as e: print("M1b (periods of another prime): rejected:",str(e)[:90])
span_fast.periods=orig
# M2: corrupted period polynomial Psi: the result must still be realized by an irreducible factor of Phi_M mod q
S,Phi,Psi=span_fast._pre(F); rnd=random.Random(5); bad=0; fb=0; tot=0
for trial in range(3):
    Pz=list(Psi); j=rnd.randrange(len(Pz)); Pz[j]+=rnd.choice([1,-1,37,10**6])
    span_fast._PRE[(F.p,F.n)]=(S,Phi,Pz)
    for q in (691,787,1013,1021,1069,1669,999999937 if F.split(999999937) else 1951):
        if not F.split(q): continue
        tot+=1
        called=[]
        oi=span_fast.periods_irred
        span_fast.periods_irred=lambda F,q:(called.append(q),oi(F,q))[1]
        R=span_fast.periods(F,q); span_fast.periods_irred=oi
        if called: fb+=1
        Phq=nmod_poly([int(v) for v in Phi.coeffs()],q)
        Sq=[nmod_poly([int(v) for v in s.coeffs()],q) for s in S]
        if not any(all((Sq[i]-R[i])%g==0 for i in range(N)) for g,e in Phq.factor()[1]): bad+=1
span_fast._PRE[(F.p,F.n)]=(S,Phi,Psi)
print("M2 (corrupted Psi): %d primes, %d used the fallback, %d results NOT realized by a prime"%(tot,fb,bad))
