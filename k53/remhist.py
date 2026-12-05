import pickle,sys,math
rels=[]
for fn in sys.argv[1:]: rels+=pickle.load(open(fn,"rb"))
from field import Field
import flint
p=53
def rem(x,B1):
    y=x
    while y%p==0: y//=p
    fc=flint.fmpz(y).factor()
    return math.log2(y)-sum(e*math.log2(int(q)) for q,e in fc if int(q)<B1)
for B1 in [1e4,3e4,1e5,3e5]:
    rs=sorted(rem(r[2],B1) for r in rels)
    n=len(rs); print("B1=%g: n=%d rem bits quantiles: max %.1f, 99%% %.1f, 95%% %.1f, 90%% %.1f, 50%% %.1f"%(B1,n,rs[-1],rs[int(.99*n)],rs[int(.95*n)],rs[int(.9*n)],rs[n//2]))
