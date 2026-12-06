# N11: rows whose relabelling i -> -i keeps |N|.  Compare the prime-ideal patterns J_q (with span_fast.periods) of the
# original and the relabelled element: is the new pattern the old one shifted by a common s (a Galois conjugate)?
import sys
sys.path.insert(0,"/home/claude/audit_k53b/src")
import verify, span_fast
F=verify.K(37,1); N=F.N; out=[]; Rc={}
src="/home/claude/audit_k53b/data/k37_cert.txt"; lines=open(src).read().splitlines()
head=[l for l in lines if l.startswith("#")]; body=[l for l in lines if l and not l.startswith("#")]
def J(c,coef,q):
    if q not in Rc: Rc[q]=span_fast.periods(F,q)
    R=Rc[q]; return frozenset(j for j in range(N) if (c+sum(a*R[(i+j)%N] for i,a in coef))%q==0)
found=[]
for t,(c,coef,fac) in enumerate(span_fast.read_cert(F,src)):
    co=sorted(((-i)%N,a) for i,a in coef)
    if F.norm(c,co)!=F.norm(c,coef): continue
    J0={q:J(c,coef,q) for q,k in fac}; J1={q:J(c,co,q) for q,k in fac}
    sizes_ok=all(len(J1[q])==k for q,k in fac)
    shifts=[s for s in range(N) if all(J1[q]==frozenset((j-s)%N for j in J0[q]) for q,k in fac)]
    found.append((t,sizes_ok,shifts)); 
    if len(found)>=12: break
for t,ok,sh in found: print("row %d: pattern sizes = exponents: %s; common shift (Galois conjugate): %s"%(t,ok,sh))
# write N11: the first relabelled row whose pattern is NOT a common shift, replacing the original, placed first
for t,ok,sh in found:
    if not sh:
        c,coef,fac=list(span_fast.read_cert(F,src))[t]
        co=sorted(((-i)%N,a) for i,a in coef)
        row="%d | %s | %s"%(c," ".join("%d:%d"%x for x in co)," ".join("%d^%d"%x for x in sorted(fac)))
        open("/home/claude/audit_k53b/neg/N11_mirror.txt","w").write("\n".join(head+[row]+body[:t]+body[t+1:])+"\n")
        print("N11 written from row",t,":",row[:120]); break
