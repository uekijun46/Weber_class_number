# Audit test 1: the values R returned by span_fast.periods come from a genuine ring map Z[zeta_M] -> F_q[t]/(m'),
# m' an irreducible factor of Phi_M mod q (found here by flint's factor, independent of span_fast), i.e.
# S_i(t) = R_i mod m' for all i.  Also: R is a cyclic rotation of span.py's R; Phi from fmpz_poly.cyclotomic = Phi_p(x^p).
import sys, random
sys.path.insert(0,"/home/claude/audit_k53b/src")
from flint import fmpz_poly, nmod_poly
import verify, span, span_fast
def check(p,nq,seed,cmp_span=True):
    F=verify.K(p,1); M=F.M; rnd=random.Random(seed)
    Phi=fmpz_poly.cyclotomic(M)
    ok_phi = Phi==fmpz_poly([1 if e%p==0 else 0 for e in range(p*(p-1)+1)])
    if not ok_phi: print("FAIL Phi",p); return False
    # random split primes in several ranges
    qs=set()
    for lo in (10**3,10**6,10**9):
        cnt=0
        while cnt<nq:
            q=rnd.randrange(lo,10*lo)
            if verify.is_prime(q) and F.split(q): qs.add(q); cnt+=1
    bad=0; nrot=0
    for q in sorted(qs):
        R=span_fast.periods(F,q)
        Phq=nmod_poly([int(v) for v in Phi.coeffs()],q)
        facs=[g for g,e in Phq.factor()[1]]
        S=[nmod_poly([1 if e in set(ex) else 0 for e in range(M)],q) for ex in F.exps]
        hit=[g for g in facs if all((S[i]-R[i])%g==0 for i in range(F.N))]
        if not hit: bad+=1; print("FAIL: no irreducible factor of Phi_M mod %d realizes R"%q)
        if cmp_span:
            R0=span.periods(F,q)
            if any(R==R0[s:]+R0[:s] for s in range(F.N)): nrot+=1
            else: bad+=1; print("FAIL: not a rotation", q)
    print("p=%d: %d primes, %d failures, %d rotations of span.py"%(p,len(qs),bad,nrot))
    return bad==0
ok=True
for p,nq in ((37,4),(47,3),(53,3)):
    ok&=check(p,nq,p)
print("ALL OK" if ok else "SOME FAILED")
