#!/usr/bin/env python3
# Rigorous verifier for the layer K = k_{p^n} (p odd, n >= 1): prime ideals are principal, proved from many relations at once
# by linear algebra over Z[zeta_{p^n}].  This generalizes span.py (the case n = 1); for n = 1 it does the same computation.
# Only exact integer arithmetic (python-flint).  The part "the prime ideals above T are principal" uses no hypothesis beyond
# the class number 1 of the proper subfields k_{p^j}, j < n (stated in the output).  The bound of the class number at the end
# uses the generalized Riemann hypothesis and is printed separately.
#
# Notation as in verify.py: N = p^n, M = p^(n+1), eta_i (i mod N), alpha = c + sum_i a_i eta_i, tau: eta_i -> eta_(i+1)
# generates G = Gal(K/Q), s = tau^(-1).
# Facts used:
#   (0) Hypothesis H(n): h(k_{p^j}) = 1 for 1 <= j < n (empty for n = 1).
#   (1) A prime q != p splits completely in K iff q^(p-1) = 1 mod M.  The prime ideal P above p is principal (it is generated
#       by the norm of 1 - zeta_M).  Under H(n), every prime ideal above a prime r != p that does not split completely is
#       principal: its decomposition field D is a proper subfield, r O_D's primes are inert in K/D, so the prime is extended
#       from D, and h(D) = 1.
#   (2) For a split prime q, phi: O_K -> F_q, eta_i -> R_i is a ring homomorphism (span.periods), Q_q = ker(phi), and the N prime
#       ideals above q are s^j(Q_q) = ker(phi tau^j), j mod N.
#   (3) Let |N(alpha)| = p^a prod_q q^(k_q) prod_r r^(e_r), q split, r not split.  If for every split q exactly k_q of the N
#       values phi(tau^j(alpha)) vanish, say for j in J_q, then (alpha) = P^a (product of primes above the r) prod_q prod_{j in J_q}
#       s^j(Q_q).  By (1), under H(n):  sum_q (sum_{j in J_q} s^j) [Q_q] = 0  in the class group Cl of K.
#   (4) Cl is a module over Z[G].  Let H be the subgroup of order p of G; the element sum_{h in H} h acts as extension of ideals
#       composed with the norm to k_{p^(n-1)}, which is zero on classes under H(n) (for n = 1: the norm to Q).  In terms of
#       s = x, this element is Phi_N(x) = sum_{i<p} x^(i N/p).  So Cl is a module over A = Z[x]/(Phi_N) = Z[zeta_N].
#       If the vectors of (3) of elements whose norms contain only p, non-split primes and primes of T generate A^T, every prime
#       ideal above a prime of T is principal.
# How the program proves this: as in span.py, steps (a), (b), (c), with these changes for n > 1:
#   units +-x^j for j mod N (reduced modulo Phi_N); Nm is the norm of Q(zeta_N)/Q, computed modulo primes l = 1 mod N as
#   prod_{k in (Z/N)^*} det C(w^k), w of order N mod l; and  Nm(det C)^2 <= prod_i (t_i/phi(N))^phi(N), where t_i is the sum
#   over the entries e = sum_{a<phi(N)} c_a x^a of row i of  Tr(e conj(e)) = N sum_a c_a^2 - p^(n-1) sum_{r mod p^(n-1)} S_r^2,
#   S_r = sum_{a = r mod p^(n-1)} c_a  (from Tr(zeta^m) = phi(N), -p^(n-1), 0 as N | m, p^(n-1) || m, otherwise).
#   A gcd that is a power p^e: p does not divide h(K) (Iwasawa: K/Q is cyclic of p-power degree, exactly one prime ramifies,
#   and it is totally ramified), so the classes are trivial also in this case.
# Certificate lines:  "c | i:a i:a ... | r^e r^e ..."   with |N(c + sum a_i eta_i)| = prod r^e, each r prime: p, split, or not
#   split (then e must be a multiple of the residue degree of r).
#   python3 span_n.py CERT [--core n] [--rows a,b] [--primes OUT]
import sys, math
if hasattr(sys,"set_int_max_str_digits"): sys.set_int_max_str_digits(0)
from flint import fmpz, fmpz_poly, nmod_mat
from verify import K, need, is_prime, parse_coef, up, down
from flint import nmod_poly
from span import rabin_irreducible, ppower
import random as _random
_REC={"values":[],"blocks":[]}          # INSTRUMENTED COPY (ref_instr/): records T, pivots, the matrix after (b), sets, values
def periods(F,q):                                    # as span.periods; if no candidate t^f + (digits) is irreducible, random monic
    M=F.M; need(is_prime(q) and F.split(q),"%d is not a split prime"%q)       # polynomials (fixed seed) are tried; irreducibility
    rs=[r for r in range(2,M+1) if M%r==0 and is_prime(r)]                   # is always proved by Rabin's test
    f=1
    while pow(q,f,M)!=1: f+=1
    m=None
    if f==1: m=nmod_poly([0,1],q)
    else:
        base=min(q,200)
        for k in range(1,20000):
            co=[]; v=k
            while v: co.append(v%base); v//=base
            if len(co)>f or co[0]==0: continue
            cand=nmod_poly(co+[0]*(f-len(co))+[1],q)
            if rabin_irreducible(cand,q,f): m=cand; break
        rnd=_random.Random(q)
        for _ in range(20000 if m is None else 0):
            cand=nmod_poly([rnd.randrange(q) for _ in range(f)]+[1],q)
            if rabin_irreducible(cand,q,f): m=cand; break
    need(m is not None,"%d: no irreducible polynomial found"%q)
    z=None
    for a in range(2,400):
        y=nmod_poly([a,1],q).pow_mod((q**f-1)//M,m) if f>1 else nmod_poly([pow(a,(q-1)//M,q)],q)
        if all((y.pow_mod(M//r,m)!=1) if f>1 else (pow(int(y[0]),M//r,q)!=1) for r in rs): z=y; break
    need(z is not None,"%d: no element of order M found"%q)
    zp=[nmod_poly([1],q)]
    for _ in range(M): zp.append(zp[-1]*z%m if f>1 else nmod_poly([int(zp[-1][0])*int(z[0])%q],q))
    need(zp[M]==1 and all(zp[M//r]!=1 for r in rs),"%d: order of z"%q)
    R=[]
    for ex in F.exps:
        s=nmod_poly([0],q)
        for e in ex: s=s+zp[e]
        need(s.degree()<=0,"%d: a period is not in F_q"%q); R.append(int(s[0]))
    return R
def resdeg(F,r):                                     # residue degree of a prime r != p in K: order of r in (Z/M)^*/H
    f=1; x=pow(r,F.p-1,F.M); y=x
    while y!=1: y=y*x%F.M; f+=1
    return f
def read_cert(F,fn):
    p=F.p; first=True
    for line in open(fn):
        line=line.strip()
        if first:
            need(line.split()[:2]==["#","field"] and [int(v) for v in line.split()[2:4]]==[F.p,F.n],"field line"); first=False
        if not line or line.startswith("#"): continue
        cs_,coefs,facs=line.split("|"); c=int(cs_); coef=parse_coef(coefs)
        fac=[(int(t.split("^")[0]),int(t.split("^")[1])) for t in facs.split()]
        need(all(0<=i<F.N and a!=0 for i,a in coef) and len(set(i for i,a in coef))==len(coef),"coefficients: "+line)
        prod=1; out=[]
        for r,e in fac:
            need(e>=1 and is_prime(r),"factor %d: "%r+line); prod*=r**e
            if r==p: continue
            if F.split(r): out.append((r,e))
            else: need(F.n>1 and e%resdeg(F,r)==0,"non-split factor %d with an exponent that is not a multiple of its residue degree: "%r+line)
        need(len(set(r for r,e in fac))==len(fac) and F.norm(c,coef)==prod,"norm: "+line)
        yield c,coef,out
class Ring:                                          # A = Z[x]/(Phi_N), N = p^n; elements are fmpz_poly of degree < phi(N)
    def __init__(self,p,n):
        self.p,self.n=p,n; self.N=N=p**n; self.phi=(p-1)*p**(n-1); self.m=p**(n-1)
        self.Phi=fmpz_poly([1 if k%self.m==0 else 0 for k in range(N-self.m+1)]); self.zero=fmpz_poly([])
        need(self.Phi.degree()==self.phi,"Phi")
        self.units={}
        for j in range(N):
            for sg in (1,-1):
                v=self.red(fmpz_poly([0]*j+[sg])); self.units[tuple(int(t) for t in v.coeffs())]=(sg,j)
        need(len(self.units)==2*N,"units")
    def red(self,a): return a%self.Phi
    def mono(self,j,sign=1): return self.red(fmpz_poly([0]*(j%self.N)+[sign]))
    def unit(self,a): return self.units.get(tuple(int(t) for t in a.coeffs()))
    def tr(self,e):                                  # Tr(e conj(e)) of Q(zeta_N)/Q
        co=[int(v) for v in e.coeffs()]; S=[0]*self.m
        for a,v in enumerate(co): S[a%self.m]+=v
        return self.N*sum(v*v for v in co)-self.m*sum(v*v for v in S)
def ring_of(N):                                     # A for the degree N = p^n of K over Q
    p=next(r for r in range(2,N+1) if N%r==0); n=0; m=N
    while m%p==0: m//=p; n+=1
    need(m==1 and is_prime(p),"the degree must be a prime power"); return Ring(p,n)
def relation_rows(F,rels):
    N=F.N; A=ring_of(N); R={}; rows=[]; nrel=0
    for c,coef,fac in rels:
        nrel+=1; row={}
        for q,k in fac:
            if q not in R: R[q]=periods(F,q)
            Rq=R[q]; J=[j for j in range(N) if (c+sum(a*Rq[(i+j)%N] for i,a in coef))%q==0]
            need(len(J)==k,"the number of prime ideals above %d that contain the element is not the exponent of %d in the norm"%(q,q))
            e=[0]*N
            for j in J: e[j]=1
            row[q]=A.red(fmpz_poly(e))
        row={q:v for q,v in row.items() if v!=A.zero}
        if row: rows.append(row)
    print("relations verified (norms and prime ideal factorizations): %d; split primes: %d"%(nrel,len(R)),flush=True)
    return rows
def prove(F,rows,core,cap=None,opt_sets=6):
    A=ring_of(F.N); N=A.N; ph=A.phi; p=A.p      # p: the prime with N = p^n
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
    T=sorted(col); need(T,"no primes left")
    need(all(set(rows[i])<=set(T) for i in alive),"a row contains a removed prime")
    print("(a) T: %d primes (smallest %d, largest %d); rows: %d"%(len(T),T[0],T[-1],len(alive)),flush=True)
    def drop(i):
        for q in rows[i]: col[q].discard(i)
        alive.discard(i)
    npiv=0
    while len(col)>core:
        if cap is not None and len(alive)>cap[0]*len(col)+cap[1]:
            for i in sorted(alive,key=lambda i:(-len(rows[i]),i))[:len(alive)-(cap[0]*len(col)+cap[1])]: drop(i)
        best=None; order=sorted(col,key=lambda q:(len(col[q]),q))
        for t,q in enumerate(order):
            if t>=40 and best is not None: break
            for i in sorted(col[q]):
                u=A.unit(rows[i][q])
                if u is not None:
                    cost=((len(rows[i])-1)*(len(col[q])-1),q,i)
                    if best is None or cost<best[0]: best=(cost,u)
        if best is None: break
        (cost,q,i),(sg,j)=best; r=rows[i]; inv=A.mono(N-j,sg)
        need(A.red(r[q]*inv)==fmpz_poly([1]),"inverse of the pivot")
        for k in sorted(col[q]):
            if k==i: continue
            rk=rows[k]; fct=A.red(rk[q]*inv)
            for q2,x in r.items():
                if q2==q: continue
                y=rk.get(q2,A.zero)-A.red(fct*x)
                if y!=A.zero: rk[q2]=y; col[q2].add(k)
                elif q2 in rk: del rk[q2]; col[q2].discard(k)
            del rk[q]
            if not rk: alive.discard(k)
        drop(i); del col[q]; npiv+=1
    cols=sorted(col); n=len(cols)
    need(all(set(rows[i])<=set(cols) for i in alive),"a row contains a removed prime")
    print("(b) pivots: %d; remaining: %d primes, %d rows"%(npiv,n,len(alive)),flush=True)
    _REC.update(T=T,npiv=npiv,cols=cols,alive=sorted(alive),rows_after_b={i:{q:[int(v) for v in rows[i][q].coeffs()] for q in rows[i]} for i in alive})
    g=0; nblocks=0
    if n>0:
        cand=sorted(alive,key=lambda i:(sum(A.tr(e) for e in rows[i].values()),i))
        us=[k for k in range(1,N) if k%p]; need(len(us)==ph,"units mod N")
        l=(2**62//N)*N+1; ls=[]
        def prime(k):                                 # the k-th auxiliary prime l = 1 mod N with an element w of order N
            nonlocal l
            while len(ls)<=k:
                l-=N
                while not is_prime(l): l-=N
                w=next(pow(a,(l-1)//N,l) for a in range(2,500) if pow(pow(a,(l-1)//N,l),N//p,l)!=1)
                need(pow(w,N,l)==1 and pow(w,N//p,l)!=1,"root of unity"); ls.append((l,w))
            return ls[k]
        # choice of the sets of n rows (a heuristic; any choice is valid): rows that are independent modulo a prime above l0 of A,
        # taken greedily in the order of cand; each later set uses rows not used before
        l0=next(v for v in range(N*1000+1,10**9,N) if is_prime(v))
        w0=next(pow(a,(l0-1)//N,l0) for a in range(2,l0) if pow(pow(a,(l0-1)//N,l0),N//p,l0)!=1)
        pw=[pow(w0,d,l0) for d in range(ph)]; ci={q:t for t,q in enumerate(cols)}
        def image(i):
            v=[0]*n
            for q,e in rows[i].items(): v[ci[q]]=sum(int(c)*pw[d] for d,c in enumerate(e.coeffs()))%l0
            return v
        unused=list(cand); blocks=[]
        while len(blocks)<int(opt_sets) and len(unused)>=n:
            basis={}; chosen=[]; rest=[]
            for i in unused:
                if len(chosen)==n: rest.append(i); continue
                v=image(i)
                for piv in sorted(basis):
                    if v[piv]:
                        f=v[piv]; bv=basis[piv]; v=[(x-f*y)%l0 for x,y in zip(v,bv)]
                piv=next((t for t in range(n) if v[t]),None)
                if piv is None: rest.append(i); continue
                inv=pow(v[piv],-1,l0); bn=[x*inv%l0 for x in v]
                for pv,bv in basis.items():                  # keep the basis in reduced echelon form
                    if bv[piv]: f=bv[piv]; basis[pv]=[(x-f*y)%l0 for x,y in zip(bv,bn)]
                basis[piv]=bn; chosen.append(i)
            if len(chosen)<n: break
            blocks.append(chosen); unused=rest
        print("(c) %d sets of %d rows that are independent modulo a prime above %d"%(len(blocks),n,l0),flush=True)
        _REC["all_blocks"]=[list(b) for b in blocks]; _REC["cand"]=list(cand)
        for blk in blocks:
            ts=[sum(A.tr(rows[i].get(q,A.zero)) for q in cols) for i in blk]
            if min(ts)==0: continue
            num=math.prod(ts)**ph; den=ph**(n*ph); bound=math.isqrt(num//den+1)+1          # |Nm(det C)| <= bound
            ent=[[[int(v) for v in rows[i].get(q,A.zero).coeffs()] for q in cols] for i in blk]
            flat=[(e[d] if d<len(e) else 0) for rw in ent for e in rw for d in range(ph)]
            mod=1; res=0; k=0
            while mod<=2*bound:
                lq,w=prime(k); k+=1
                E=nmod_mat(n*n,ph,flat,lq); V=nmod_mat(ph,ph,[pow(w,u*d,lq) for d in range(ph) for u in us],lq)
                EV=(E*V).entries(); v=1
                for e in range(ph): v=v*int(nmod_mat(n,n,EV[e::ph],lq).det())%lq
                res=res+mod*((v-res)*pow(mod,-1,lq)%lq); mod*=lq
            if res>mod//2: res-=mod
            D=abs(res); nblocks+=1; g=math.gcd(g,D)
            _REC["values"].append(D); _REC["blocks"].append(list(blk))
            print("(c) set %d of %d rows: Nm(det) %s (%d auxiliary primes); gcd so far %s"%(nblocks,n,"= 0" if D==0 else "has %d digits"%len(str(D)),k,"= %d"%g if g<10**6 else "has %d digits"%len(str(g))),flush=True)
            if g!=0 and ppower(g,p): break
    return T,(g if n>0 else 1)
def main():
    args=sys.argv[1:]; fn=args[0]; opt={args[i]:args[i+1] for i in range(1,len(args)-1) if args[i].startswith("--")}
    hd=open(fn).readline().split(); need(hd[:2]==["#","field"],"the certificate must begin with '# field p n'")
    F=K(int(hd[2]),int(hd[3])); p,nn=F.p,F.n
    T,g=prove(F,relation_rows(F,read_cert(F,fn)),int(opt.get("--core",120)),tuple(int(v) for v in opt.get("--rows","4,400").split(",")))
    need(g!=0 and ppower(g,p),"(c): the greatest common divisor of the indices is not a power of p")
    if g!=1: print("(c) the greatest common divisor is %d, a power of p; the conclusion uses that p does not divide the class number (Iwasawa)"%g)
    hyp="no hypothesis" if nn==1 else "assuming h(k_{%d^j}) = 1 for j < %d"%(p,nn)
    print("SPAN PASS  field k_{%d^%d}: the prime ideals above the %d split primes of T are principal (%s%s)."%(p,nn,len(T),hyp,"" if g==1 else "; Iwasawa's theorem is used"))
    print("  T: smallest %s, largest %d; %d of them below 10^6"%(T[:6],T[-1],sum(1 for q in T if q<10**6)))
    if "--primes" in opt: open(opt["--primes"],"w").write("# field %d %d: split primes whose prime ideals are principal (span_n.py %s)\n"%(p,nn,fn)+"".join("%d\n"%q for q in T))
    from bound_grh import bound_grh
    from flint import arb
    hm=F.hmin(); best=None
    for c2 in range(8,41):
        c=arb(c2)/2; G_up,S_low,B,hb=bound_grh(F,T,c)
        if hb is not None and (best is None or hb<best[0]): best=(hb,c2/2,G_up,S_low,B)
    need(best is not None,"UNDER GRH: B <= 0 for every c")
    hb,c,G_up,S_low,B=best
    print("UNDER GRH (Miller, Lemma 5.2): c=%s: G(c) <= %s, prime sum >= %s, B >= %s, h < %s; least possible class number > 1: %d"%(c,up(G_up,10),down(S_low,10),down(B,7),up(hb,4),hm))
    print("VERDICT (under GRH): PASS  (h < %s < %d)"%(up(hb,4),hm) if hb<hm else "VERDICT (under GRH): bound not below %d"%hm)
if __name__=="__main__":
    import atexit, json, os
    atexit.register(lambda: open(os.environ.get("SPAN_REC","span_rec.json"),"w").write(json.dumps({k:(v if k!="rows_after_b" else {str(i):{str(q):c for q,c in r.items()} for i,r in v.items()}) for k,v in _REC.items()})))
    main()
