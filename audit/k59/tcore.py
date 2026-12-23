# T of step (a) recomputed from cert.txt by the auditor's own code (iterated removal of primes in <= 1 row), the
# SHA-256 of primes.txt as span_fast2.py writes it, and the split primes below 10^6 (PARI) missing from T.
import sys, hashlib, cypari2
rows = []; big = 0
for l in open(sys.argv[1]):
    if l.startswith('#'): continue
    s = set()
    for t in l.split('|')[2].split():
        q, k = map(int, t.split('^'))
        if q == 59: continue
        if k >= 59: big += 1          # an entry with all 59 conjugates would be 0 in Z[x]/(Phi_59)
        s.add(q)
    rows.append(s)
col = {}
for i, s in enumerate(rows):
    for q in s: col.setdefault(q, set()).add(i)
alive = set(range(len(rows))); ch = True
while ch:
    ch = False
    for q in [q for q, s in col.items() if len(s) <= 1]:
        for i in col.pop(q):
            for q2 in rows[i]:
                if q2 != q and q2 in col: col[q2].discard(i)
            alive.discard(i)
        ch = True
T = sorted(col)
txt = "# field 59 1: split primes of T (step (a) of span_fast2.py); principal if det_np.py PASSes on the dump\n" + "".join("%d\n" % q for q in T)
print("rows", len(rows), "exponent >= 59:", big, "; T", len(T), "smallest", T[0], "largest", T[-1], "rows left", len(alive))
print("sha256(primes.txt)", hashlib.sha256(txt.encode()).hexdigest())
sp = [int(x) for x in cypari2.Pari()('my(S=[]); forprime(q=2,10^6, if(q!=59 && Mod(q,59^2)^58==1, S=concat(S,q))); S')]
Ts = set(T); miss = [q for q in sp if q not in Ts]
print("split primes below 10^6:", len(sp), "; missing from T:", miss if miss else "none")
