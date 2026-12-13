from field import Field
F=Field(53,1); M=F.M; p=53
def T(e):
    e%=M
    if e==0: return M-p      # phi(M)=2756
    if e%p==0: return -p
    return 0
G=[]
for d in range(53):
    s=sum(T(x+y) for x in F.exps[0] for y in F.exps[d])
    assert s%52==0; G.append(s//52)
print(G)
