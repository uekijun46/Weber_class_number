# per (p, w): elements, process time, relations (from the merged pickle), relations by #LP, us/elt (search data only)
import sys, re, glob, gzip, pickle, collections
D = sys.argv[1]
el = collections.Counter(); tm = collections.Counter(); parts = collections.Counter(); stopped = collections.Counter()
for line in open(D + '/done.txt'):
    fn = line.split()[0]; m = re.match(r'p(\d+)_w(\d+)_(\d+)_(\d+)\.txt', fn)
    if not m: continue
    p, w = int(m.group(1)), int(m.group(2))
    if 'NO DONE' in line: parts[(p, w, 'nodone')] += 1; continue
    e = int(re.search(r'elements (\d+)', line).group(1)); t = float(re.search(r'time ([\d.]+)', line).group(1))
    el[(p, w)] += e; tm[(p, w)] += t; parts[(p, w)] += 1
    if 'stopped' in line: stopped[(p, w)] += 1
for f in sorted(glob.glob(D + '/rels_*.pkl*')):
    p = int(re.search(r'rels_p?(\d+)', f).group(1))
    R = pickle.load(gzip.open(f) if f.endswith('.gz') else open(f, 'rb'))
    lps = lambda lp: () if lp is None else ((lp,) if isinstance(lp, int) else tuple(lp))
    byw = collections.Counter(len(r[1]) for r in R)
    bywl = collections.Counter((len(r[1]), len(lps(r[3]))) for r in R)
    for w in sorted(set(k[1] for k in el if k[0] == p)):
        n = byw[w]; e = el[(p, w)]
        print(f"p={p} w={w}: parts {parts[(p,w)]} (stopped {stopped[(p,w)]}, no done line {parts[(p,w,'nodone')]}), elements {e:.3e}, "
              f"relations {n} (LP1/2/3: {bywl[(w,1)]}/{bywl[(w,2)]}/{bywl[(w,3)]}), yield {n/e if e else 0:.3g}, "
              f"{1e6*tm[(p,w)]/e if e else 0:.3f} us/elt (runner process time)")
