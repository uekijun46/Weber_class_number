# sanity test (search side only): distribution of log2|N| and Y-smoothness for random weight-w elements, exact-ish norms
import sys, random, math
sys.path.insert(0,'/home/claude/k59/search')
from field import Field
import flint
p=int(sys.argv[1]); w=int(sys.argv[2]); n=int(sys.argv[3])
F=Field(p,1); F._E=None; F.fixed(400)
rnd=random.Random(7)
Y=10**6
pr=[q for q in range(2,Y) if flint.fmpz(q).is_prime() and pow(q,p-1,p*p)==1]
P=1
for q in pr: P*=q
lg=[]; sm=0; sm3=0
for t in range(n):
    I=[0]+sorted(rnd.sample(range(1,p),w-1))
    coef=[(I[0],1)]+[(i,rnd.choice([-1,1])) for i in I[1:]]
    c=rnd.randint(-6,6)
    N=F.norm_fixed(c,coef)
    if N<=1: continue
    lg.append(math.log2(N))
    x=N
    while x%p==0: x//=p
    g=math.gcd(x,P)
    while g>1:
        x//=g; g=math.gcd(x,g)
    if x<1e30: sm+=1
    if x==1: sm3+=1
lg.sort()
print(p,w,"n",len(lg),"log2|N| median %.1f mean %.1f p10 %.1f p90 %.1f"%(lg[len(lg)//2],sum(lg)/len(lg),lg[len(lg)//10],lg[9*len(lg)//10]),"cofactor<1e30:",sm,"fully smooth:",sm3)
