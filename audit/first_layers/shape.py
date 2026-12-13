# numerical sanity check of the shape of g_n (Theorem A.1 of Grantham-Smith is assumed in the note)
import mpmath as mp, sys
from gres import g, g_direct
mp.mp.dps=60
for n in [int(a) for a in sys.argv[1:]]:
    vals=[]; src=[]
    for k in range(-100,16):
        lx=mp.mpf(4*k)
        v,e=g(n,lx)
        if e > abs(v)*mp.mpf('1e-12'):
            c=max(mp.mpf(1)/3, mp.pi*mp.exp(lx/n)); v=g_direct(n,lx,c); src.append('d')
        else: src.append('r')
        vals.append((lx,v))
    signs=[mp.sign(v) for _,v in vals]
    changes=[(vals[i][0],vals[i+1][0]) for i in range(len(vals)-1) if signs[i]!=signs[i+1]]
    diffs=[mp.sign(b[1]-a[1]) for a,b in zip(vals,vals[1:])]
    turns=[vals[i+1][0] for i in range(len(diffs)-1) if diffs[i]!=diffs[i+1]]
    print(n,'sign changes at',changes,'monotonicity turns at',turns,'residue/direct:',''.join(src),'last',mp.nstr(vals[-1][1],5),flush=True)
