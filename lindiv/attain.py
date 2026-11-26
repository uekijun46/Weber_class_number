# every tuple (x mod ell, [x<5^n/2], iota*x mod ell, [..]) attained at n = n0 ?
import sys
ell=int(sys.argv[1]); n=int(sys.argv[2]); p=5; pn=p**n
iota=[d for d in (pow(a,p**n,pn) for a in range(1,p)) if d%p==2][0]
seen=set()
for x in range(1,pn,p):
    y=iota*x%pn
    seen.add((x%ell,2*x<pn,y%ell,2*y<pn))
print(f"ell={ell} n={n}: tuples attained {len(seen)} of {(2*ell)**2}")
