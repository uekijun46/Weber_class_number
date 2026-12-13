# Numerical check of Lemma 5.1: Reg(C) = 2^{p-1} h R (with hR from the class number formula), and eta = xi^2 with xi in K
import mpmath as mp, sys
from lvals import run
mp.mp.dps=50
for p in [int(a) for a in sys.argv[1:]]:
    M=p*p; u=1+p
    H=[a for a in range(1,M) if a%p and pow(a,p-1,M)==1]
    # phi(rho_b) = log|rho_b(pi)| = sum_{a in H} log|1-zeta^{ba}|, rho_j: zeta->zeta^{u^j}
    phi=[sum(mp.log(abs(2*mp.sin(mp.pi*((pow(u,j,M)*a)%M)/M))) for a in H) for j in range(p)]
    # units u_k = tau^k(pi)/pi, k=1..p-1 ; embeddings tau^m, m=1..p-1 ; log|tau^m(u_k)| = phi[k+m]-phi[m]
    B=mp.matrix(p-1,p-1)
    for k in range(1,p):
        for m in range(1,p):
            B[k-1,m-1]=phi[(k+m)%p]-phi[m]
    regC=abs(mp.det(B))
    rK,hR,_=run(p)
    print(p,'Reg(C)/(2^{p-1} hR) =',mp.nstr(regC/(2**(p-1)*hR),20))
    # xi = prod_{a in H/+-} sin(pi u a/M)/sin(pi a/M) ; check xi^2 = eta (real embedding zeta=e^{2pi i/M})
    Hh=[a for a in H if a< M//2]
    xi=mp.fprod(mp.sin(mp.pi*u*a/M)/mp.sin(mp.pi*a/M) for a in Hh)
    eta=mp.fprod(abs(mp.sin(mp.pi*u*a/M)/mp.sin(mp.pi*a/M)) for a in H)
    print('   xi^2/|eta| =',mp.nstr(xi**2/eta,20))
