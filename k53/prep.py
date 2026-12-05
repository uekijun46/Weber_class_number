# Precomputation for k53s.c (search only, not rigorous): aux primes l = 1 mod M (< 2^31), images of eta_i mod l, factor base.
#   python3 prep.py p Ymax OUT
import sys, random, numpy as np, flint
from field import Field
p,Ymax,out=int(sys.argv[1]),int(float(sys.argv[2])),sys.argv[3]
F=Field(p,1); N=F.N; M=F.M; rnd=random.Random(12345)
ls=[]; l=(2**31//M)*M+1
while len(ls)<20:
    l-=M
    if flint.fmpz(l).is_prime(): ls.append(l)
s=np.ones(Ymax,dtype=bool); s[:2]=False
for i in range(2,int(Ymax**.5)+1):
    if s[i]: s[i*i::i]=False
pr=np.nonzero(s)[0]
fb=[int(q) for q in pr if q!=p and pow(int(q),p-1,M)==1]
with open(out,"w") as f:
    f.write("%d %d %d %d %d\n"%(p,N,M,len(ls),len(fb)))
    for l in ls: f.write("%d %s\n"%(l," ".join(map(str,F.periods_mod(l,rnd)))))
    f.write(" ".join(map(str,fb))+"\n")
print("aux primes",len(ls),"factor base",len(fb),"below",Ymax,"; below 1e6:",sum(1 for q in fb if q<10**6))
