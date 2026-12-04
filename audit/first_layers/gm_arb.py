# Rigorous (Arb ball arithmetic) enclosure of G_M via the Mellin integral, own implementation.
# G_M = 1/(2^p pi) Re [ int_0^T F(c+it) dt ] + tail,  |tail| <= (D/pi^p)^c (4c+3) Gamma(c+k)^p E_M(c) T^{2-kp}/(kp-2)/(2^p pi)
import sys, time
from flint import arb, acb, ctx
from sympy import primerange
ctx.prec=192
files={31:'/home/claude/wcn/first_layers/k31_1/span_primes.txt',37:'/home/claude/wcn/relations/k37_1/span_primes.txt',
41:'/home/claude/wcn/relations/k41_1/span_primes.txt',43:'/home/claude/wcn/relations/k43_1/span_primes.txt',47:'/home/claude/wcn/relations/k47_1/span_primes2.txt'}
p=int(sys.argv[1]); c=arb(sys.argv[2]); Tmax=8; k=8
T=[int(l) for l in open(files[p]) if l.strip() and l[0]!='#']
inert=[q for q in primerange(2,2000) if q!=p and pow(q,p-1,p*p)!=1]
lT=[arb(q).log() for q in T]; lI=[arb(q).log() for q in inert]; lp=arb(p).log()
a=2*(p-1)*lp - p*arb.pi().log()          # log(D/pi^p)
def logE(z):
    s = -(-(-2*z*lp).exp()).log1p()
    acc=acb(0)
    for l in lT: acc += (-(-2*z*l).exp()).log1p()
    s -= p*acc
    for l in lI: s -= (-(-2*p*z*l).exp()).log1p()
    return s
nev=[0]
def F(t, analytic):
    nev[0]+=1
    z = acb(c) + acb(0,1)*t
    if analytic and z.real.lower() < arb('0.05'):
        return acb('nan')
    return (z*a + p*z.lgamma() + logE(z)).exp()*(4*z-1)
t0=time.time()
I = acb.integral(F, 0, Tmax, rel_tol=arb(2)**-60)
G0 = I.real/(2**p*arb.pi())
cr=arb(c)
EMc = logE(acb(cr)).real.exp()
tail = (a*cr).exp()*(4*cr+3)*((cr+k).gamma())**p*EMc*arb(Tmax)**(2-k*p)/(k*p-2)/(2**p*arb.pi())
G = G0 + arb(0, tail.upper())
print('p',p,'c',c,'evals',nev[0],'time %.0fs'%(time.time()-t0))
print('  integral part', G0.str(20, radius=True))
print('  tail bound   ', tail.str(5))
print('  G_M in       ', G.str(20, radius=True), ' lower', G.lower().str(12))
