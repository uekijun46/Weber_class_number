# Independent evaluation of g_n(x) = 2^{-n} (1/2 pi i) int (pi^n x)^{-z} (4z-1) Gamma(z)^n dz
# via residue at z=0 plus a bound for the integral on Re z = -1/2.  (mpmath, high precision)
import mpmath as mp
mp.mp.dps = 80
_cache = {}
def gamma_series(n, N):
    # coefficients of n*log Gamma(1+z) up to z^N
    key=(n,N)
    if key in _cache: return _cache[key]
    c=[mp.mpf(0)]*(N+1)
    if N>=1: c[1] = -n*mp.euler
    for k in range(2,N+1):
        c[k] = n*(-1)**k*mp.zeta(k)/k
    _cache[key]=c
    return c
def exp_series(a, N):
    # exp of power series a (a[0]=0) up to z^N: b' = a' b
    b=[mp.mpf(0)]*(N+1); b[0]=mp.mpf(1)
    for m in range(1,N+1):
        s=mp.mpf(0)
        for k in range(1,m+1):
            s += k*a[k]*b[m-k]
        b[m]=s/m
    return b
def residue(n, logx):
    # coefficient of z^{n-1} in e^{Lz}(4z-1)Gamma(1+z)^n, L = -log(pi^n x)
    L = -(n*mp.log(mp.pi) + logx)
    a = list(gamma_series(n, n-1)); a[1] = a[1] + L
    b = exp_series(a, n-1)
    return 4*b[n-2] - b[n-1]
_rb={}
def rem_bound_const(n):
    if n in _rb: return _rb[n]
    f=lambda t: mp.sqrt(9+16*t*t)*(mp.pi/((mp.mpf(1)/4+t*t)*mp.cosh(mp.pi*t)))**(mp.mpf(n)/2)
    I = 2*mp.quad(f,[0,1,3,10,mp.inf])
    _rb[n]=I/(2*mp.pi)
    return _rb[n]
def g(n, logx):
    """returns (value, error bound) for g_n(x), x = exp(logx)"""
    r = residue(n, logx)/2**n
    err = rem_bound_const(n)*mp.exp((n*mp.log(mp.pi)+logx)/2)/2**n
    return r, err
def g_direct(n, logx, c=mp.mpf(1)/3):
    # direct numerical integral on Re z = c (non-rigorous)
    lx = n*mp.log(mp.pi)+logx
    f=lambda t: mp.re(mp.exp(-(c+1j*t)*lx + n*mp.loggamma(c+1j*t))*(4*(c+1j*t)-1))
    I = mp.quad(f, mp.linspace(0,6,25)+[mp.inf])
    return I/mp.pi/2**n
if __name__=="__main__":
    for n in (5,31,37):
        for lx in (-150,-60,-20,-5,0,2):
            v,e=g(n,mp.mpf(lx))
            print(n,lx,mp.nstr(v,15),mp.nstr(e,3),mp.nstr(g_direct(n,mp.mpf(lx)),15))
