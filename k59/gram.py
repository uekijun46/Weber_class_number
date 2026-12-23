from field import Field
import sys; p=int(sys.argv[1]); F=Field(p,1); M=F.M
def T(e):
    e%=M
    if e==0: return M-p      # phi(M)=2756
    if e%p==0: return -p
    return 0
G=[]
for d in range(p):
    s=sum(T(x+y) for x in F.exps[0] for y in F.exps[d])
    assert s%(p-1)==0; G.append(s//(p-1))
print(G)
