import cypari2
pari = cypari2.Pari(); pari.allocatemem(10**9)
for q in range(11, 4000):
    if q % 5 != 1 or not pari.isprime(q): continue
    h = int(pari('my(f=polsubcyclo(%d,5)); if(type(f)=="t_VEC", f=f[1]); bnfinit(f,1).no' % q))
    if h > 1: print(q, h, pari.factor(h), flush=True)
