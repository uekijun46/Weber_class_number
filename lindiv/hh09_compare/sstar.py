# Compute S and S* of Horie-Horie, Tohoku 61 (2009) p.551-552, for F = fixed field of the
# subgroup of order f of (Z/p^s)^x inside Q(zeta_{p^s}) (nu = s).
import sys, cypari2
pari = cypari2.Pari(); pari.allocatemem(2*10**9)
def sstar(p, s, f):
    P = p**s; phi = P - P//p
    # generator of subgroup of order f
    g = int(pari(f"znprimroot({P})").lift()); h = pow(g, phi//f, P)
    x = pari('x'); Phi = pari(f"polcyclo({P})")
    # matrix of sigma_h - I on power basis zeta^i, i<phi
    cols = []
    for i in range(phi):
        r = pari(f"lift(Mod(x^{(h*i)%P}, polcyclo({P})))")
        v = [int(r.polcoef(j)) for j in range(phi)]
        v[i] -= 1
        cols.append(v)
    M = pari.matrix(phi, phi, [cols[j][i] for i in range(phi) for j in range(phi)])
    K = pari.matkerint(M)   # columns: Z-basis of invariants
    ncol = len(K)  # number of columns
    basis = [[int(K[c][i]) for i in range(phi)] for c in range(ncol)]
    assert_deg = (phi//f == ncol)
    S = sorted({i for b in basis for i in range(phi) if b[i] != 0})
    q = P//p  # p^{nu-1}
    Sst = set()
    for b in basis:
        c = [0]*P
        for m in range(phi):
            c[m] += b[m]
            c[(m+q) % P] -= b[m]
        Sst |= {w for w in range(P) if c[w] != 0}
    # sanity: Z[zeta]^H has rank phi/f and contains 1
    return assert_deg, S, sorted(Sst)
if __name__ == '__main__':
    todo = [(3,2,2),(5,1,1),(5,1,2),(5,1,4),(7,1,1),(7,1,2),(7,1,3),(7,1,6)]
    todo += [(p,1,f) for p in (11,13) for f in range(1,p) if (p-1)%f==0]
    todo += [(p,2,f) for p in (5,7,11,13) for f in range(1,p) if (p-1)%f==0]
    todo += [(5,3,f) for f in (1,2,4)]
    for p,s,f in todo:
        ok,S,Ss = sstar(p,s,f)
        print(p,s,f,'rank_ok' if ok else 'RANK_MISMATCH','|S|=',len(S),'|S*|=',len(Ss),'p^s=',p**s,'p+1-f=',p+1-f, ('S*='+str(Ss)) if len(Ss)<=12 else '', flush=True)
