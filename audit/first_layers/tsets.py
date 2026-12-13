# independent check of T sets and Y0 (least split prime not in T)
from sympy import primerange, isprime
files={31:'/home/claude/wcn/first_layers/k31_1/span_primes.txt',37:'/home/claude/wcn/relations/k37_1/span_primes.txt',
41:'/home/claude/wcn/relations/k41_1/span_primes.txt',43:'/home/claude/wcn/relations/k43_1/span_primes.txt',47:'/home/claude/wcn/relations/k47_1/span_primes2.txt'}
for p,fn in files.items():
    T=[int(l) for l in open(fn) if l.strip() and not l.startswith('#')]
    M=p*p
    assert len(set(T))==len(T)
    bad=[q for q in T if not (q!=p and pow(q,p-1,M)==1 and isprime(q))]
    S=set(T)
    Y0=next(q for q in primerange(2,10**7) if q!=p and pow(q,p-1,M)==1 and q not in S)
    nsplit6=sum(1 for q in primerange(2,10**6) if q!=p and pow(q,p-1,M)==1)
    print(p,'|T|=',len(T),'bad',bad[:3],'min',sorted(T)[:3],'Y0',Y0,'#T<1e6',sum(1 for q in T if q<10**6),'#split<1e6',nsplit6,flush=True)
