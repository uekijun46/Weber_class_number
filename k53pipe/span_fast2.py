# span_fast2.py = span_fast.py (commit 4338050) + an option to stop after step (b) and write the remaining matrix
# (environment variable SPAN_DUMP=FILE).  Steps (a), (b) are unchanged; step (c) is then done by det_np.py.
#!/usr/bin/env python3
# Rigorous verifier, faster version of relations/span.py (same mathematics, same certificate format, same choices, so the
# same output on the same certificate).  Only exact integer arithmetic (python-flint).  span.py is kept unchanged.
#   python3 span_fast.py CERT [--core n] [--rows a,b] [--primes OUT] [--nogrh]
#
# The proof is the one written at the top of span.py (facts (1)-(4), steps (a)-(c)); what differs:
#  1. periods(F, q), the images R_i of eta_i in F_q.  With S_i(t) = sum_{e in g^i H} t^e: take m = gcd(Phi_M, S_0 - r) in
#     F_q[t], r a simple root mod q of the period polynomial prod_i (X - eta_i) (computed exactly by CRT; it is only used to
#     find r).  The program checks deg m >= 1, m | Phi_M and that every S_i is a constant c_i modulo m.  Then for any
#     irreducible factor m' of m, t -> t mod m' is a ring homomorphism Z[zeta] = Z[t]/(Phi_M) -> F_q[t]/(m') (a field) with
#     eta_i -> c_i, and its kernel is a prime ideal above q: this is fact (2) with R_i = c_i (m' need not be known, m need
#     not be irreducible).  Check: sum_i R_i = 0.  If no such m is found, periods_irred() is used: span.py's construction
#     (same m, same z), with Ben-Or's test as a prefilter before Rabin's test, and R_i = sum_k Tr(z^(g^i h_k)), h_k
#     representatives of H/<q> (q lies in H because q splits; Tr by Newton's identities).
#     The prime above q may differ from span.py's; then the column of q is multiplied by a unit x^s, which changes neither
#     the unit tests, the row/column lengths, the trace form Tr(e conj(e)) nor |Nm det|, so the printed results are equal.
#  2. step (b): span.py's pivot rule, with the columns in a heap keyed (len, q) and the rows for --rows in a heap keyed
#     (-len, i) (lazy deletion, compacted); the check after (a) builds set(T) once.
#     Option --units all: an entry e that is not +-x^j is also accepted as a pivot if it is a unit of A, i.e.
#     |Res(e, Phi_p)| = |Nm(e)| = 1; its inverse is computed by xgcd over Q and checked (integral, e * inverse = 1 in A).
#     Pivoting on any unit leaves A^T/L unchanged up to isomorphism (the argument of step (b) only uses that r[q] is a unit).
#     All unit pivots compete by span.py's cost tuple ((row length - 1)(column length - 1), q, i).
#  3. step (c): the same determinants.  If all entries are < 2^16 in absolute value, the evaluations sum_d e_d w^(kd) are
#     a float64 matrix product modulo primes l < 2^31 (l = 1 mod p; exact since every partial sum is an integer of
#     absolute value < (p-1) 2^16 2^31 < 2^53, which needs p <= 65: checked in the code); otherwise span.py's code with
#     l < 2^62.  Soundness also needs ONE prime ideal above each q for the whole run (the periods R are cached per q):
#     mixing different primes above q in different rows can give false passes (audit docs/audit_span_fast.md, item B3).  Only the printed number of
#     auxiliary primes differs from span.py.
import sys, math, heapq, time
if hasattr(sys,"set_int_max_str_digits"): sys.set_int_max_str_digits(0)
from flint import fmpz, fmpz_poly, fmpq_poly, nmod_poly, nmod_mat
from verify import K, need, is_prime, parse_coef, up, down
def rabin_irreducible(m,q,f):                         # Rabin's test for a monic polynomial m of degree f over F_q (as span.py)
    t=nmod_poly([0,1],q); fr=[t]
    for _ in range(f): fr.append(fr[-1].pow_mod(q,m))  # fr[k] = t^(q^k) mod m
    if (fr[f]-t)%m!=0: return False
    for r in range(2,f+1):
        if f%r==0 and is_prime(r) and (m.gcd((fr[f//r]-t)%m)).degree()!=0: return False
    return True
def benor_irreducible(m,q,f):                         # Ben-Or: irreducible iff gcd(t^(q^k) - t, m) = 1 for 1 <= k <= f/2
    t=nmod_poly([0,1],q); y=t
    for k in range(1,f//2+1):
        y=y.pow_mod(q,m)
        if m.gcd((y-t)%m).degree()!=0: return False
    return True
_PRE={}
def _pre(F):                                          # per field: S_i(t) = sum_{e in g^i H} t^e, Phi_M, and the period polynomial
    key=(F.p,F.n)
    if key not in _PRE:
        M,N=F.M,F.N
        S=[]
        for ex in F.exps:
            co=[0]*M
            for e in ex: co[e]=1
            S.append(fmpz_poly(co))
        Phi=fmpz_poly.cyclotomic(M)
        # Psi(X) = prod_i (X - eta_i) in Z[X], by the Chinese remainder theorem over the auxiliary primes of verify.K
        # (|coefficients| <= (1 + p - 1)^N); Psi is only used to FIND a value r below, the proof does not depend on it.
        bound=2*F.p**N+1; mod=1; co=[0]*(N+1); k=0
        while mod<=bound:
            if k==len(F.aux): F._add_aux()
            l,R=F.aux[k]; k+=1
            P=nmod_poly([1],l)
            for x in R: P=P*nmod_poly([-x%l,1],l)
            pc=[int(v) for v in P.coeffs()]
            inv=pow(mod,-1,l)
            co=[c+mod*((v-c)*inv%l) for c,v in zip(co,pc)]; mod*=l
        co=[c-mod if c>mod//2 else c for c in co]
        _PRE[key]=(S,Phi,co)
    return _PRE[key]
def periods(F,q):                                     # fact (2): R_i = phi(eta_i) in F_q
    # Let m be a non-constant divisor of Phi_M in F_q[t] such that every S_i(t) is a constant c_i modulo m.  For an
    # irreducible factor m' of m, t -> t mod m' defines a ring homomorphism Z[zeta] = Z[t]/(Phi_M) -> F_q[t]/(m') (a field)
    # with eta_i -> c_i; its kernel is a prime ideal above q, and phi: eta_i -> R_i = c_i is the map of fact (2) for the
    # prime of K below it.  (m' need not be known.)  m is found as gcd(Phi_M, S_0 - r) with a simple root r of the period
    # polynomial modulo q; if that fails, the construction of span.py is used (periods_irred).
    M,p=F.M,F.p; need(is_prime(q) and F.split(q),"%d is not a split prime"%q)
    S,Phi,Psi=_pre(F)
    rts=sorted(int(r) for r,e in nmod_poly(Psi,q).roots() if e==1)
    if rts:
        Phq=nmod_poly(Phi,q); S0=nmod_poly(S[0],q)%Phq
        m=Phq.gcd(S0-rts[0])
        if m.degree()>=1 and Phq%m==0:
            R=[]
            for co in S:
                c=nmod_poly(co,q)%m
                if c.degree()>0: R=None; break
                R.append(int(c[0]) if c.degree()==0 else 0)
            if R is not None:
                need(sum(R)%q==0,"%d: sum of the periods"%q); return R
    return periods_irred(F,q)
def periods_irred(F,q):                               # R_i = phi(eta_i) in F_q, construction of span.py (see the header)
    M,p=F.M,F.p; need(is_prime(q) and F.split(q),"%d is not a split prime"%q)
    rs=[r for r in range(2,M+1) if M%r==0 and is_prime(r)]
    f=1
    while pow(q,f,M)!=1: f+=1
    if f==1:                                          # F_q itself: as span.py
        z=None
        for a in range(2,400):
            y=pow(a,(q-1)//M,q)
            if all(pow(y,M//r,q)!=1 for r in rs): z=y; break
        need(z is not None and pow(z,M,q)==1,"%d: no element of order M found"%q)
        zp=[1]
        for _ in range(M-1): zp.append(zp[-1]*z%q)
        R=[sum(zp[e] for e in ex)%q for ex in F.exps]
        need(sum(R)%q==0,"%d: sum of the periods"%q); return R
    m=None; base=min(q,200)
    for k in range(1,20000):
        co=[]; v=k
        while v: co.append(v%base); v//=base
        if len(co)>f or co[0]==0: continue
        cand=nmod_poly(co+[0]*(f-len(co))+[1],q)
        if benor_irreducible(cand,q,f):
            need(rabin_irreducible(cand,q,f),"%d: Ben-Or and Rabin disagree"%q); m=cand; break
    need(m is not None,"%d: no irreducible polynomial found"%q)
    z=None
    for a in range(2,400):
        y=nmod_poly([a,1],q).pow_mod((q**f-1)//M,m)
        if all(y.pow_mod(M//r,m)!=1 for r in rs): z=y; break
    need(z is not None,"%d: no element of order M found"%q)
    need(z.pow_mod(M,m)==1,"%d: order of z"%q)
    # power sums of the roots of m (Newton): m = t^f + c_{f-1} t^{f-1} + ... + c_0
    cm=[int(v) for v in m.coeffs()]; cm+=[0]*(f+1-len(cm)); need(cm[f]==1,"monic")
    P=[f%q]
    for d in range(1,f):
        s=d*cm[f-d]
        for j in range(1,d): s+=cm[f-j]*P[d-j]
        P.append(-s%q)
    def tr(y):
        co=[int(v) for v in y.coeffs()]; return sum(a*b for a,b in zip(co,P))%q
    # representatives of H/<q>
    Q=set(pow(q,j,M) for j in range(f)); need(len(Q)==f,"order of q")
    reps=[]; cov=set()
    for h in F.H:
        if h not in cov: reps.append(h); cov|={h*x%M for x in Q}
    need(cov==set(F.H) and len(reps)*f==len(F.H),"%d: H/<q>"%q)
    g=F.g; R=[]
    for i in range(F.N):
        gi=pow(g,i,M)
        R.append(sum(tr(z.pow_mod(gi*h%M,m)) for h in reps)%q)
    need(sum(R)%q==0,"%d: sum of the periods"%q)
    return R
def read_cert(F,fn):                                  # as span.py
    p=F.p; first=True
    for line in open(fn):
        line=line.strip()
        if first:
            need(line.split()[:2]==["#","field"] and [int(v) for v in line.split()[2:4]]==[F.p,F.n],"field line"); first=False
        if not line or line.startswith("#"): continue
        cs_,coefs,facs=line.split("|"); c=int(cs_); coef=parse_coef(coefs)
        fac=[(int(t.split("^")[0]),int(t.split("^")[1])) for t in facs.split()]
        need(all(0<=i<F.N and a!=0 for i,a in coef) and len(set(i for i,a in coef))==len(coef),"coefficients: "+line)
        prod=1
        for r,e in fac:
            need(e>=1 and is_prime(r) and (r==p or F.split(r)),"factor %d is not p or a split prime: "%r+line); prod*=r**e
        need(len(set(r for r,e in fac))==len(fac) and F.norm(c,coef)==prod,"norm: "+line)
        yield c,coef,[(r,e) for r,e in fac if r!=p]
class Ring:                                           # A = Z[x]/(Phi_p), as span.py
    def __init__(self,p):
        self.p=p; self.Phi=fmpz_poly([1]*p); self.zero=fmpz_poly([])
    def red(self,a): return a%self.Phi
    def mono(self,j,sign=1): return self.red(fmpz_poly([0]*(j%self.p)+[sign]))
    def unit(self,a):
        co=[int(v) for v in a.coeffs()]; nz=[j for j,v in enumerate(co) if v]
        if len(nz)==1 and abs(co[nz[0]])==1: return co[nz[0]],nz[0]
        if len(co)==self.p-1 and (all(v==1 for v in co) or all(v==-1 for v in co)): return -co[0],self.p-1
        return None
    def inverse(self,a):                              # a^(-1) in A if a is a unit (|Nm a| = |Res(a, Phi_p)| = 1), else None
        if a==self.zero or abs(int(a.resultant(self.Phi)))!=1: return None
        g,s_,t_=fmpq_poly(a.coeffs()).xgcd(fmpq_poly(self.Phi.coeffs()))
        need(g==1,"xgcd of a unit")
        s_=s_%fmpq_poly(self.Phi.coeffs())
        need(s_.denom()==1,"inverse of a unit is integral")
        inv=self.red(fmpz_poly([int(v) for v in s_.numer().coeffs()]))
        need(self.red(inv*a)==fmpz_poly([1]),"inverse of a unit")
        return inv
def relation_rows(F,rels,timing=False):               # as span.py
    N=F.N; A=Ring(N); R={}; rows=[]; nrel=0; tp=0.0
    for c,coef,fac in rels:
        nrel+=1; row={}
        for q,k in fac:
            if q not in R:
                t0=time.time(); R[q]=periods(F,q); tp+=time.time()-t0
            Rq=R[q]; J=[j for j in range(N) if (c+sum(a*Rq[(i+j)%N] for i,a in coef))%q==0]
            need(len(J)==k,"the number of prime ideals above %d that contain the element is not the exponent of %d in the norm"%(q,q))
            e=[0]*N
            for j in J: e[j]=1
            row[q]=A.red(fmpz_poly(e))
        row={q:v for q,v in row.items() if v!=A.zero}
        if row: rows.append(row)
    print("relations verified (norms and prime ideal factorizations): %d; primes: %d"%(nrel,len(R)),flush=True)
    if timing: print("  [time in periods: %.1f s]"%tp,flush=True)
    return rows
UNITS="mono"                                          # "all": also pivot on units other than +-x^j (--units all)
PROGRESS=0                                            # print progress of step (b) to stderr every PROGRESS pivots (0: never)
def ppower(g,p):
    while g%p==0: g//=p
    return g==1
def prove(F,rows,core,cap=None):                      # as span.py; see the header for the heaps
    p=F.N; need(is_prime(p),"the degree must be prime"); A=Ring(p)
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
    T=sorted(col); need(T,"no primes left"); Tset=set(T)
    need(all(set(rows[i])<=Tset for i in alive),"a row contains a removed prime")
    print("(a) T: %d primes (smallest %d, largest %d); rows: %d"%(len(T),T[0],T[-1],len(alive)),flush=True)
    # heaps with lazy deletion: columns by (len, q); rows by (-len, i)
    ch_=[(len(s),q) for q,s in col.items()]; heapq.heapify(ch_)
    rh=[(-len(rows[i]),i) for i in alive]; heapq.heapify(rh)
    def colpush(q): heapq.heappush(ch_,(len(col[q]),q))
    def rowpush(i): heapq.heappush(rh,(-len(rows[i]),i))
    def drop(i):
        for q in rows[i]: col[q].discard(i); colpush(q)
        alive.discard(i)
    npiv=0; ngen=0; ucache={}; PT0=PT1=time.time()
    while len(col)>core:
        if cap is not None and len(alive)>cap[0]*len(col)+cap[1]:
            k=len(alive)-(cap[0]*len(col)+cap[1])
            while k>0:
                L,i=heapq.heappop(rh)
                if i in alive and -L==len(rows[i]): drop(i); k-=1
        # the columns in the order (len, q), as long as needed
        best=None; t=0; popped=[]; seen=set()
        while ch_:
            if t>=40 and best is not None: break
            L,q=heapq.heappop(ch_)
            if q not in col or len(col[q])!=L or q in seen: continue
            popped.append((L,q)); seen.add(q)
            for i in sorted(col[q]):
                u=A.unit(rows[i][q])
                if u is not None:
                    cost=((len(rows[i])-1)*(len(col[q])-1),q,i)
                    if best is None or cost<best[0]: best=(cost,u)
                elif UNITS=="all" and (best is None or (len(rows[i])-1)*(len(col[q])-1)<best[0][0]):
                    key=(i,q)
                    if key not in ucache: ucache[key]=A.inverse(rows[i][q]) is not None
                    if ucache[key]:
                        cost=((len(rows[i])-1)*(len(col[q])-1),q,i)
                        if best is None or cost<best[0]: best=(cost,None)
            t+=1
        for e in popped: heapq.heappush(ch_,e)
        if best is None: break
        (cost,q,i),u=best; r=rows[i]
        if u is None: inv=A.inverse(r[q]); need(inv is not None,"unit pivot"); ngen+=1
        else: sg,j=u; inv=A.mono(p-j,sg)
        need(A.red(r[q]*inv)==fmpz_poly([1]),"inverse of the pivot")
        for k in sorted(col[q]):
            if k==i: continue
            rk=rows[k]; fct=A.red(rk[q]*inv)
            for q2,x in r.items():
                if q2==q: continue
                y=rk.get(q2,A.zero)-A.red(fct*x)
                if y!=A.zero: rk[q2]=y; col[q2].add(k)
                elif q2 in rk: del rk[q2]; col[q2].discard(k)
                ucache.pop((k,q2),None)
            del rk[q]
            if not rk: alive.discard(k)
            else: rowpush(k)
        drop(i); del col[q]; npiv+=1                  # drop(i) pushes every column of the pivot row (the touched ones)
        if len(ch_)>4*len(col)+1000: ch_=[(len(s),q_) for q_,s in col.items()]; heapq.heapify(ch_)
        if len(rh)>4*len(alive)+1000: rh=[(-len(rows[k]),k) for k in alive]; heapq.heapify(rh)
        if PROGRESS and (npiv%PROGRESS==0 or time.time()-PT1>30):
            PT1=time.time()
            ne=sum(len(rows[k]) for k in alive)
            print("   [pivots %d: %d primes, %d rows, %d entries (%.1f per row), %.0f s]"%(npiv,len(col),len(alive),ne,ne/max(1,len(alive)),time.time()-PT0),file=sys.stderr,flush=True)
    cols=sorted(col); n=len(cols); cset=set(cols)
    need(all(set(rows[i])<=cset for i in alive),"a row contains a removed prime")
    print("(b) pivots: %d; remaining: %d primes, %d rows"%(npiv,n,len(alive)),flush=True)
    if ngen: print("(b) %d of the pivots are units other than +-x^j (--units all)"%ngen,flush=True)
    import os
    if os.environ.get("SPAN_DUMP"):                   # span_fast2.py only: write the remaining matrix (step (c) input) and stop
        import pickle
        tr=lambda e:(lambda co:p*sum(v*v for v in co)-sum(co)**2)([int(v) for v in e.coeffs()])
        cand=sorted(alive,key=lambda i:(sum(tr(e) for e in rows[i].values()),i))
        import numpy as np
        ci={q:j for j,q in enumerate(cols)}; R={}
        for i in alive:                               # compact: column indices and an int64 array of coefficients if they fit
            qs=sorted(rows[i]); co=[[int(v) for v in rows[i][q].coeffs()] for q in qs]
            mx=max((abs(v) for c in co for v in c),default=0)
            if mx<2**62:
                a=np.zeros((len(qs),p-1),dtype=np.int64)
                for k,c in enumerate(co): a[k,:len(c)]=c
            else: a=co
            R[i]=(np.array([ci[q] for q in qs],dtype=np.int32),a)
            del co
        dump={"p":p,"cols":cols,"cand":cand,"rows":R}
        pickle.dump(dump,open(os.environ["SPAN_DUMP"],"wb"),protocol=4)
        print("(c) not computed here: remaining matrix written to %s (span_fast2.py; determinants by det_np.py)"%os.environ["SPAN_DUMP"],flush=True)
        print("  T: %d primes, %d of them below 10^6"%(len(T),sum(1 for q in T if q<10**6)),flush=True)
        if os.environ.get("SPAN_PRIMES"):            # the list T of step (a) (audit item B3)
            open(os.environ["SPAN_PRIMES"],"w").write("# field %d 1: split primes of T (step (a) of span_fast2.py); principal if det_np.py PASSes on the dump\n"%p+"".join("%d\n"%q for q in T))
        return T,None
    g=0; nblocks=0
    if n>0:
        tr=lambda e:(lambda co:p*sum(v*v for v in co)-sum(co)**2)([int(v) for v in e.coeffs()])
        cand=sorted(alive,key=lambda i:(sum(tr(e) for e in rows[i].values()),i))
        l=(2**62//p)*p+1; ls=[]
        l31=(2**31//p)*p+1; ls31=[]
        def prime31(k):                                # as prime(k), below 2^31
            nonlocal l31
            while len(ls31)<=k:
                l31-=p
                while not is_prime(l31): l31-=p
                w=next(pow(a,(l31-1)//p,l31) for a in range(2,200) if pow(a,(l31-1)//p,l31)!=1)
                need(pow(w,p,l31)==1 and w!=1,"root of unity"); ls31.append((l31,w))
            return ls31[k]
        def prime(k):
            nonlocal l
            while len(ls)<=k:
                l-=p
                while not is_prime(l): l-=p
                w=next(pow(a,(l-1)//p,l) for a in range(2,200) if pow(a,(l-1)//p,l)!=1)
                need(pow(w,p,l)==1 and w!=1,"root of unity"); ls.append((l,w))
            return ls[k]
        if PROGRESS:
            mx=max((abs(int(v)) for i in alive for e in rows[i].values() for v in e.coeffs()),default=0)
            blk=cand[:n]; ts=[sum(tr(e) for e in rows[i].values()) for i in blk]
            dig=(sum(math.log10(max(t_,1)/(p-1)) for t_ in ts)*(p-1)/2) if min(ts)>0 else 0
            print("   [(c): n %d, rows %d, entries %d, max |coefficient| %d bits; first set: |Nm det| <= 10^%.0f, ~%d auxiliary primes < 2^31]"%(n,len(alive),sum(len(rows[i]) for i in alive),mx.bit_length(),dig,dig*3.33/30.9+1),file=sys.stderr,flush=True)
            PT2=time.time()
        for b in range(len(cand)//n):
            blk=cand[b*n:(b+1)*n]
            ent=[[[int(v) for v in rows[i].get(q,A.zero).coeffs()] for q in cols] for i in blk]
            ts=[sum(p*sum(v*v for v in e)-sum(e)**2 for e in rw) for rw in ent]
            if min(ts)==0: continue
            num=math.prod(ts)**(p-1); den=(p-1)**(n*(p-1)); bound=math.isqrt(num//den+1)+1
            flat=[(e[d] if d<len(e) else 0) for rw in ent for e in rw for d in range(p-1)]
            mod=1; res=0; k=0
            if (p-1)*2**16*2**31<2**53 and max(abs(v) for v in flat)<2**16:   # the bound needs p <= 65 (audit item B1)
                # Same CRT with primes l < 2^31 (l = 1 mod p): the evaluations sum_d e_d w^(kd) are computed as a float64
                # matrix product, exact because every partial sum is an integer of absolute value < (p-1) 2^16 2^31 < 2^53.
                import numpy as np
                Ef=np.array(flat,dtype=np.float64).reshape(n*n,p-1)
                while mod<=2*bound:
                    lq,w=prime31(k); k+=1
                    Vf=np.array([[pow(w,(e+1)*d,lq) for e in range(p-1)] for d in range(p-1)],dtype=np.float64)
                    EV=np.mod(Ef@Vf,lq).astype(np.int64); v=1
                    for e in range(p-1): v=v*int(nmod_mat(n,n,EV[:,e].tolist(),lq).det())%lq
                    res=res+mod*((v-res)*pow(mod,-1,lq)%lq); mod*=lq
                    if PROGRESS and k%20==0: print("   [(c) set %d: %d auxiliary primes, %.1f s each]"%(nblocks+1,k,(time.time()-PT2)/k),file=sys.stderr,flush=True)
            while mod<=2*bound:
                lq,w=prime(k); k+=1
                E=nmod_mat(n*n,p-1,flat,lq); V=nmod_mat(p-1,p-1,[pow(w,(e+1)*d,lq) for d in range(p-1) for e in range(p-1)],lq)
                EV=(E*V).entries(); v=1
                for e in range(p-1): v=v*int(nmod_mat(n,n,EV[e::p-1],lq).det())%lq
                res=res+mod*((v-res)*pow(mod,-1,lq)%lq); mod*=lq
            if res>mod//2: res-=mod
            D=abs(res); nblocks+=1; g=math.gcd(g,D)
            print("(c) set %d of %d rows: Nm(det) %s (%d auxiliary primes); gcd so far %s"%(nblocks,n,"= 0" if D==0 else "has %d digits"%len(str(D)),k,"= %d"%g if g<10**6 else "has %d digits"%len(str(g))),flush=True)
            if g!=0 and ppower(g,p): break
    return T,(g if n>0 else 1)
def main():
    args=sys.argv[1:]; fn=args[0]; opt={args[i]:args[i+1] for i in range(1,len(args)-1) if args[i].startswith("--")}
    hd=open(fn).readline().split(); need(hd[:2]==["#","field"] and int(hd[3])==1,"the certificate must begin with '# field p 1'")
    F=K(int(hd[2]),1); p=F.p
    global UNITS
    if opt.get("--units")=="all": UNITS="all"
    T,g=prove(F,relation_rows(F,read_cert(F,fn),"--timing" in args),int(opt.get("--core",120)),tuple(int(v) for v in opt.get("--rows","4,400").split(",")))
    if g is None: sys.exit(0)                        # SPAN_DUMP: step (c) is done separately
    need(g!=0 and ppower(g,p),"(c): the greatest common divisor of the indices is not a power of p")
    if g!=1: print("(c) the greatest common divisor is %d, a power of p; the conclusion uses that p does not divide the class number (Iwasawa)"%g)
    print("SPAN PASS  field k_%d: the prime ideals above the %d split primes of T are principal (%s)."%(p,len(T),"no hypothesis" if g==1 else "GRH is not used; Iwasawa's theorem is used"))
    print("  T: smallest %s, largest %d; %d of them below 10^6"%(T[:6],T[-1],sum(1 for q in T if q<10**6)))
    if "--primes" in opt: open(opt["--primes"],"w").write("# field %d 1: split primes whose prime ideals are principal (span.py %s)\n"%(p,fn)+"".join("%d\n"%q for q in T))
    if "--nogrh" in args: return
    from bound_grh import bound_grh
    from flint import arb
    hm=F.hmin(); best=None
    for c2 in range(8,29):
        c=arb(c2)/2; G_up,S_low,B,hb=bound_grh(F,T,c)
        if hb is not None and (best is None or hb<best[0]): best=(hb,c2/2,G_up,S_low,B)
    need(best is not None,"UNDER GRH: B <= 0 for every c")
    hb,c,G_up,S_low,B=best
    print("UNDER GRH (Miller, Lemma 5.2): c=%s: G(c) <= %s, prime sum >= %s, B >= %s, h < %s; least possible class number > 1: %d"%(c,up(G_up,10),down(S_low,10),down(B,7),up(hb,4),hm))
    print("VERDICT (under GRH): PASS  (h < %s < %d)"%(up(hb,4),hm) if hb<hm else "VERDICT (under GRH): bound not below %d"%hm)
if __name__=="__main__": main()
