# Sanity check of the reflection/Stickelberger criterion on fields with known class number:
# if ell | |A(chi)| (chi even) then S(chi) = sum_{0<a<F/2,(a,F)=1} chi(a)/a must vanish mod ell.
def primroot(m):
    fac=[]; x=m-1; q=2
    while q*q<=x:
        if x%q==0:
            fac.append(q)
            while x%q==0: x//=q
        q+=1
    if x>1: fac.append(x)
    g=2
    while any(pow(g,(m-1)//q,m)==1 for q in fac): g+=1
    return g
def S_values(m,d,ell):
    g=primroot(m); F=ell*m
    idx={}; x=1
    for j in range(m-1):
        idx[x]=j%d; x=x*g%m
    # roots of X^d-1 other than 1 in F_ell (need d | ell-1)
    out={}
    for xi in range(2,ell):
        if pow(xi,d,ell)==1 and all(pow(xi,e,ell)!=1 for e in range(1,d)):
            s=0
            for a in range(1,F//2+1):
                if a%m and a%ell:
                    s+=pow(xi,idx[a%m],ell)*pow(a,-1,ell)
            out[xi]=s%ell
    return out
for m,d,ell,note in [(229,2,3,"h=3"),(257,2,3,"h=3"),(401,2,5,"h=5"),(313,3,7,"h=7"),(877,3,7,"h=7"),
                     (5,2,3,"h=1"),(13,2,3,"h=1"),(163,3,7,"h=4"),(7,3,13,"h=1"),(29,2,5,"h=1")]:
    print(m,d,ell,note,S_values(m,d,ell))
print("frequency test, cubic fields, ell=7 and ell=13:")
from sympy import primerange
for ell in (7,13):
    z=t=0
    for m in primerange(7,700):
        if m%3==1 and m!=ell:
            v=S_values(m,3,ell)
            t+=len(v); z+=sum(1 for x in v.values() if x==0)
    print(ell,"zeros",z,"of",t,"expected about",round(t/ell,1))
