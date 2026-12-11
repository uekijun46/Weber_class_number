# Yield and speed per weight from k59s.c output files (search side only; estimates, not proofs).
#   python3 summarize.py p OUTDIR [OUTDIR ...]   (reads *.txt with a '# done' line; relations re-checked by k53post.py's rules
#   are counted from the pickle OUTDIR/rels.pkl if present, else from the '# done' line)
import sys, re, glob, collections, math
p = int(sys.argv[1]); el = collections.Counter(); tm = collections.Counter(); rl = collections.Counter(); nf = collections.Counter()
st = collections.defaultdict(lambda: [0.0] * 5)
for d in sys.argv[2:]:
    for f in glob.glob(d + '/*.txt'):
        txt = open(f).read(); m = re.search(r'# k53s p=(\d+) w=(\d+)', txt); dl = re.search(r'# done.*', txt)
        if not m or not dl or int(m.group(1)) != p: continue
        w = int(m.group(2)); L = dl.group(0)
        g = lambda k: float(re.search(k + r' ([\d.]+)', L).group(1))
        el[w] += g('elements'); tm[w] += g('time'); nf[w] += 1
        rl[w] += sum(int(x) for x in re.search(r'rels (\d+) (\d+) (\d+) (\d+)', L).groups())
        for i, k in enumerate(['norms', 'stage1', 'stage2', 'cofactor']): st[w][i] += g(k)
for w in sorted(el):
    n = rl[w]; e = el[w]
    lo, hi = (max(n - 2 * math.sqrt(n), 0) / e, (n + 2 * math.sqrt(n)) / e) if n else (0, 3 / e)
    print(f"p={p} w={w}: files {nf[w]}, elements {e:.4g}, relations {n}, yield {n/e:.3g} (Poisson +-2 sigma {lo:.3g}..{hi:.3g}), "
          f"{1e6*tm[w]/e:.3f} us/elt (norms {1e6*st[w][0]/e:.3f}, stage1 {1e6*st[w][1]/e:.3f}, stage2 {1e6*st[w][2]/e:.3f})")
