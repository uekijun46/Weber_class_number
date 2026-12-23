# Which split primes of k_53 are in the k_53 certificate (cert_k53_163976.txt from branch k53-data, gzipped as cert53.txt.gz
# in the current directory): search bookkeeping for docs/k59_plan.md section 6, not part of any proof.
import gzip, flint
P=set()
for l in gzip.open('cert53.txt.gz','rt'):
    if l.startswith('#'): continue
    for t in l.split('|')[2].split(): P.add(int(t.split('^')[0]))
P.discard(53)
print('primes in cert', len(P))
M=53*53
def split_upto(a,b):
    return [q for q in range(a|1,b,2) if pow(q,52,M)==1 and flint.fmpz(q).is_prime()]
for a,b in [(1,10**6),(10**6,2*10**6),(2*10**6,3*10**6),(3*10**6,5*10**6),(5*10**6,10**7),(10**7,3*10**7)]:
    S=split_upto(max(a,3),b); c=sum(1 for q in S if q in P)
    print(f"[{a:.0e},{b:.0e}): split {len(S)}, in cert {c} ({100*c/len(S):.1f}%)")
q=3
miss=[]
for q in split_upto(5*10**6, 10**7):
    if q not in P: miss.append(q)
print('smallest missing split primes:', miss[:5], 'count below 1e7', len(miss))
