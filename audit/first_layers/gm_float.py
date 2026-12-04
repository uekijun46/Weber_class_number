# Non-rigorous double-precision evaluation of G_M = sum_{a in M} g_p(N(a)^2/D) via the Mellin integral
# G_M = 1/(2^p pi) Re int_0^inf (pi^p/D)^{-z} (4z-1) Gamma(z)^p E_M(z) dt,  z = c+it
# E_M(z) = (1-p^{-2z})^{-1} prod_{q in T} (1-q^{-2z})^{-p} prod_{q<2000 inert} (1-q^{-2pz})^{-1}
import numpy as np, sys
from scipy.special import loggamma
from scipy.integrate import quad
from sympy import primerange
files={31:'/home/claude/wcn/first_layers/k31_1/span_primes.txt',37:'/home/claude/wcn/relations/k37_1/span_primes.txt',
41:'/home/claude/wcn/relations/k41_1/span_primes.txt',43:'/home/claude/wcn/relations/k43_1/span_primes.txt',47:'/home/claude/wcn/relations/k47_1/span_primes2.txt'}
def setup(p):
    T=np.array([int(l) for l in open(files[p]) if l.strip() and l[0]!='#'],dtype=float)
    inert=np.array([q for q in primerange(2,2000) if q!=p and pow(q,p-1,p*p)!=1],dtype=float)
    return np.log(T), np.log(inert)
def make(p,c):
    lT,lI=setup(p)
    lnD=2*(p-1)*np.log(p); a=lnD-p*np.log(np.pi)   # log(D/pi^p)
    def logE(z):
        return -np.log1p(-np.exp(-2*z*np.log(p))) - p*np.sum(np.log1p(-np.exp(-2*z*lT))) - np.sum(np.log1p(-np.exp(-2*p*z*lI)))
    def f(t):
        z=c+1j*t
        return (np.exp(z*a + p*loggamma(z) + logE(z))*(4*z-1)).real
    return f
def GM(p,c,T=8.0):
    f=make(p,c)
    pts=np.linspace(0,T,161)
    tot=0.0
    for u,v in zip(pts[:-1],pts[1:]):
        r,e=quad(f,u,v,limit=200,epsabs=0,epsrel=1e-13)
        tot+=r
    return tot/(2**p*np.pi)
if __name__=="__main__":
    p=int(sys.argv[1])
    for c in [float(x) for x in sys.argv[2:]]:
        print(p,c,'%.12e'%GM(p,c),flush=True)
