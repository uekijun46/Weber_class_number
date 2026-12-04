# zero of g_p(N^2/D), positivity at N1, and the bound A for the negative part (sigma=0.55)
import mpmath as mp, sys
from gres import g, residue
mp.mp.dps=80
data={31:(1000849,9.5),37:(347609,14.125),41:(597133,17.5),43:(359129,19.375),47:(1000793,23)}
sigma=mp.mpf('0.55')
for p in [int(a) for a in sys.argv[1:]] or data:
    Y0,l1=data[p]; lnD=2*(p-1)*mp.log(p)
    G=lambda lgN: g(p, 2*lgN*mp.log(10)-lnD)   # g(N^2/D) with N=10^lgN
    # zero: bisection on log10 N
    lo,hi=mp.log10(Y0),mp.mpf(40)
    assert G(lo)[0]<0
    f=lambda u: G(u)[0]
    # find sign change scanning
    u=lo
    while f(u)<0: u+=mp.mpf(1)/16
    z=mp.findroot(f,(u-mp.mpf(1)/16,u),solver='bisect') if False else mp.findroot(f,u)
    v1,e1=G(mp.mpf(l1))
    # A bound with grid step 1/64 (as in the note) and with step 1/1024
    out=[]
    for step in (mp.mpf(1)/64, mp.mpf(1)/1024):
        A=mp.mpf(0); Atrue=mp.mpf(0)
        x=mp.log10(Y0)
        while x < l1:
            xn=min(x+step, mp.mpf(l1))
            v,e=G(x)
            if v-e<0:   # possibly negative: bound |g| <= |v|+e
                A=max(A,(abs(min(v,0))+e)*mp.mpf(10)**(2*sigma*xn))
                Atrue=max(Atrue,abs(min(v,0))*mp.mpf(10)**(2*sigma*x))
            x=xn
        out.append((A,Atrue))
    print(p,'log10 zero N0=',mp.nstr(z,10),' g(N1^2/D)=',mp.nstr(v1,8),'+-',mp.nstr(e1,3),
          ' A(1/64)=',mp.nstr(out[0][0],8),' A(1/1024)=',mp.nstr(out[1][0],8),' sup on grid=',mp.nstr(out[1][1],8),flush=True)
