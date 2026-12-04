# all rows of the k_31 certificate: form constraints (c in [-2,2], a_i in {-1,1}, 3..8 nonzero), primes in T or 31, distinctness
T=set(int(l) for l in open('/home/claude/wcn/first_layers/k31_1/span_primes.txt') if l.strip() and l[0]!='#')
rows=[l for l in open('/home/claude/wcn/first_layers/k31_1/span_cert.txt') if l.strip() and l[0]!='#']
from collections import Counter
cnt=Counter(); bad=0; seen=set(); used=set()
for l in rows:
    c,co,fa=[s.strip() for s in l.split('|')]
    c=int(c); a=[(int(u.split(':')[0]),int(u.split(':')[1])) for u in co.split()]
    f=[(int(u.split('^')[0]),int(u.split('^')[1])) for u in fa.split()]
    ok = -2<=c<=2 and 3<=len(a)<=8 and all(v in (-1,1) and 0<=i<31 for i,v in a) and len(set(i for i,_ in a))==len(a)
    ok = ok and all(q==31 or q in T for q,_ in f)
    if not ok: bad+=1
    cnt[len(a)]+=1; seen.add((c,tuple(a))); used.update(q for q,_ in f if q!=31)
print('rows',len(rows),'bad',bad,'distinct',len(seen),'nonzero-count distribution',sorted(cnt.items()),'primes of T used',len(used),'of',len(T))
