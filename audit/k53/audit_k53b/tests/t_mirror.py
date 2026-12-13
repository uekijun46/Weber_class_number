# Does the non-Galois relabelling i -> -i (or i -> a i) of the coefficients preserve the norm?  If yes for some row, the
# relabelled row is a corruption that keeps the norm but changes which primes contain the element.
import sys
sys.path.insert(0,"/home/claude/audit_k53b/src")
import verify, span_fast
F=verify.K(37,1); N=F.N; same=0; tot=0; ex=None
for c,coef,fac in span_fast.read_cert(F,"/home/claude/audit_k53b/data/k37_cert.txt"):
    tot+=1
    for a_ in (-1,2,6):
        co=sorted(((a_*i)%N,a) for i,a in coef)
        if F.norm(c,co)==F.norm(c,coef): same+=1; ex=ex or (c,co,fac,a_)
    if tot>=400: break
print("rows tried %d, relabellings with the same norm: %d; example: %s"%(tot,same,str(ex)[:200]))
