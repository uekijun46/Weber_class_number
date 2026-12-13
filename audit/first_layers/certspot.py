# Independent spot check of rows of the k_31 certificate: exact norm (numerical product, rounded) and
# admissibility (number of prime ideals above q containing alpha = exponent of q), using F_{q^f} from python-flint.
import random, sys, mpmath as mp, flint
mp.mp.dps=90
p=31; M=p*p; g=3
assert all(pow(g,(M-M//p)//r,M)!=1 for r in (2,3,5,31))  # g generates (Z/M)^x
H=[a for a in range(1,M) if a%p and pow(a,p-1,M)==1]; assert len(H)==p-1
z=mp.expj(2*mp.pi/M)
eta=[sum(mp.re(z**((pow(g,i,M)*a)%M)) for a in H) for i in range(p)]
T=set(int(l) for l in open('/home/claude/wcn/first_layers/k31_1/span_primes.txt') if l.strip() and l[0]!='#')
rows=[l for l in open('/home/claude/wcn/first_layers/k31_1/span_cert.txt') if l.strip() and l[0]!='#']
print('rows',len(rows))
random.seed(int(sys.argv[1]) if len(sys.argv)>1 else 1)
sample=random.sample(range(len(rows)), int(sys.argv[2]) if len(sys.argv)>2 else 200)
rhocache={}
def rho(q):
    if q in rhocache: return rhocache[q]
    f=1
    while pow(q,f,M)!=1: f+=1
    F=flint.fq_default_ctx(q,f)
    e=(q**f-1)//M
    while True:
        w=F.random_element()**e
        if not (w**p).is_one(): break
    r=[]
    for i in range(p):
        s=F.zero()
        for a in H: s+= w**((pow(g,i,M)*a)%M)
        lst=s.to_list(); assert all(c==0 for c in lst[1:]), "rho not in F_q"
        r.append(int(lst[0]) if lst else 0)
    rhocache[q]=r; return r
bad=0; stats=dict(rows=0,nterms=[])
for idx in sample:
    c,coef,fac=[s.strip() for s in rows[idx].split('|')]
    c=int(c); a={int(u.split(':')[0]):int(u.split(':')[1]) for u in coef.split()}
    fac={int(u.split('^')[0]):int(u.split('^')[1]) for u in fac.split()}
    Nm=mp.mpf(1)
    for j in range(p):
        Nm*= c+sum(v*eta[(i+j)%p] for i,v in a.items())
    Nr=int(mp.nint(abs(Nm)))
    assert abs(abs(Nm)-Nr)<mp.mpf('1e-20')
    prod=1
    for q,k in fac.items(): prod*=q**k
    ok = (Nr==prod) and all((q==p) or (q in T) for q in fac) and (3<=len(a)<=8) and (-2<=c<=2) and all(v in (-1,1) for v in a.values())
    for q,k in fac.items():
        if q==p: continue
        r=rho(q)
        J=[j for j in range(p) if (c+sum(v*r[(i+j)%p] for i,v in a.items()))%q==0]
        if len(J)!=k: ok=False
    if not ok: bad+=1; print('BAD row',idx,rows[idx][:120])
    stats['rows']+=1
print('checked',stats['rows'],'bad',bad)
