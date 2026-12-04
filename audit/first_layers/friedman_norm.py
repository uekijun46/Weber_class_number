# Check of the normalization R = 4 * sum g_n(N(a)^2/D) for k_5 and k_7 (h=1): sum over all ideals via Mellin with zeta_K(2z)
import mpmath as mp
mp.mp.dps=25
def fq(a,p): return ((pow(a,p-1,p*p)-1)//p)%p
for p in (5,7):
    M=p*p; units=[a for a in range(1,M) if a%p]
    chis=[{a:mp.expj(2*mp.pi*k*fq(a,p)/p) for a in units} for k in range(1,p)]
    def zK(s):
        v=mp.zeta(s)
        for ch in chis: v*=mp.power(M,-s)*sum(ch[a]*mp.zeta(s,mp.mpf(a)/M) for a in units)
        return v
    n=p; lnD=2*(p-1)*mp.log(p); c=mp.mpf('0.75')
    F=lambda t: mp.re(mp.exp((c+1j*t)*(lnD-n*mp.log(mp.pi)) + n*mp.loggamma(c+1j*t))*(4*(c+1j*t)-1)*zK(2*(c+1j*t)))
    S=mp.quad(F,[0,0.5,1,2,4,8,16])/mp.pi/2**n
    rK=mp.mpf(1)
    for ch in chis: rK*=abs(sum(ch[a]*mp.log(abs(1-mp.expj(2*mp.pi*a/M))) for a in units))/p
    hR=mp.power(p,p-1)*rK/2**(p-1)
    print(p,'4*sum =',mp.nstr(4*S,15),' hR =',mp.nstr(hR,15))
