import pickle, cypari2
pari = cypari2.Pari(); pari.allocatemem(10**9); pari('read("/tmp/claude-0/audit59/chk/rc.gp")')
R = pickle.load(open('/tmp/claude-0/audit59/rels_merged.pkl', 'rb'))
E = pari('perq(53)'); found = {}; tried = 0
for r in R:
    c, co, Nabs = r[0], r[1], r[2]
    if Nabs % 53**2 or Nabs % 53**3 == 0: continue
    I = pari(str([i for i, a in co])); A = pari(str([a for i, a in co]))
    k = int(pari('cnt')(c, I, A, E)); tried += 1
    found[k] = found.get(k, 0) + 1
    if tried >= 300: break
print("relations with 53^2 || N:", tried, "number of conjugates in one prime above 53 ->", found)
