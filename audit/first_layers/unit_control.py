# Control for the unit test: cyclic cubic field of conductor 313 (class number 7 per the note; consistent failure for l=7 expected)
import random
from sympy import isprime, primitive_root
from flint import nmod_poly
from unit_test import dlog
def test_general(q, deg, l, nR=20, seed=1):
    g=primitive_root(q); H=[pow(g,deg*k,q) for k in range((q-1)//deg)]; u=g
    Phi=nmod_poly([1]*deg,l); rng=random.Random(seed); res=[]; R=1
    while len(res)<nR:
        R+=2*l*q
        if not isprime(R): continue
        z=pow(rng.randrange(2,R-1),(R-1)//q,R)
        if z==1: continue
        while True:
            w=pow(rng.randrange(2,R-1),(R-1)//l,R)
            if w!=1: break
        d=[]
        for j in range(deg):
            uj=pow(u,j,q); uj1=uj*u%q; num=den=1
            for a in H:
                num=num*(1-pow(z,uj1*a%q,R))%R; den=den*(1-pow(z,uj*a%q,R))%R
            d.append(dlog(pow(num*pow(den,R-2,R)%R,(R-1)//l,R),w,l,R))
        Dp=nmod_poly(d,l); res.append(Dp!=0 and Dp.gcd(Phi).degree()==0)
    return sum(res),len(res)
for l in (7,13,19,31):
    print('conductor 313 cubic, l=',l,' passes/tries =',test_general(313,3,l))
