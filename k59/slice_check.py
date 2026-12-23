# re-count k53s candidates on a slice in Python (search side only): cofactor m < LP^NLP after removing p and split q < Y
import sys, math, itertools
sys.path.insert(0,'/home/claude/k59/search')
from field import Field
import flint
p,w,J,j0,maxsup=map(int,sys.argv[1:6])
F=Field(p,1); F.fixed(400); N=p
Y=10**6
pr=[q for q in range(2,Y) if flint.fmpz(q).is_prime() and pow(q,p-1,p*p)==1]
P=math.prod(pr)
def canon(I):
    for a in range(1,w):
        T=sorted((x-I[a])%N for x in I)
        if T<I: return False
    return True
ns=0; cand=0; nel=0
for t,comb in enumerate(itertools.combinations(range(1,N),w-1)):
    if t%J!=j0: continue
    I=[0]+list(comb)
    if not canon(I): continue
    if ns>=maxsup: break
    ns+=1
    for sg in itertools.product([-1,1],repeat=w-1):
        coef=[(0,1)]+[(I[k+1],sg[k]) for k in range(w-1)]
        for c in range(-6,7):
            nel+=1
            x=F.norm_fixed(c,coef)
            if x<=1: continue
            while x%p==0: x//=p
            g=math.gcd(x,P); found=g>1
            while g>1:
                x//=g; g=math.gcd(x,g)
            if x<10**30 and found: cand+=1
print(p,"supports",ns,"elements",nel,"candidates (m<1e30, some split prime)",cand)
