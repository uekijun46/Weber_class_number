# r_K = prod L(1,chi) (via log|1-zeta^a| formula, Washington Thm 4.9) and zeta_K(1.1) (via Hurwitz zeta)
# characters of order p mod p^2 built from the Fermat quotient a -> (a^{p-1}-1)/p mod p (kernel = H)
import mpmath as mp, sys
mp.mp.dps=40
def fq(a,p): return ((pow(a,p-1,p*p)-1)//p)%p
def run(p, s=mp.mpf('1.1')):
    M=p*p
    units=[a for a in range(1,M) if a%p]
    lam={a:fq(a,p) for a in units}
    # sanity: homomorphism, kernel size p-1
    assert sum(1 for a in units if lam[a]==0)==p-1
    lg={a:mp.log(abs(1-mp.expj(2*mp.pi*a/M))) for a in units}
    hz={a:mp.zeta(s, mp.mpf(a)/M) for a in units}
    rK=mp.mpf(1); LK=mp.mpf(1); Lone=[]
    for k in range(1,p):
        chi={a:mp.expj(2*mp.pi*k*lam[a]/p) for a in units}
        S=sum(chi[a]*lg[a] for a in units)
        L1=abs(S)/p            # |L(1,chi_bar)| = |S|/p   (|tau(chi)|=p, f=M)
        rK*=L1; Lone.append(L1)
        Ls=sum(chi[a]*hz[a] for a in units)*mp.power(M,-s)
        LK*=Ls
    zK=mp.zeta(s)*LK
    hR=mp.power(p,p-1)*rK/2**(p-1)
    return rK,hR,zK
if __name__=="__main__":
    for p in [int(a) for a in sys.argv[1:]]:
        rK,hR,zK=run(p)
        print(p,'r_K=',mp.nstr(rK,15),' hR=',mp.nstr(hR,15),' zeta_K(1.1)=',mp.nstr(zK,15),flush=True)
