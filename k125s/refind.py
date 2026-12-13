# Re-find the relations of the old pipeline (k125/relations/data/*.pkl, span_search_c.py --lp3, LP 1e10, c in -2..2, a = +-1)
# with k125s.c: (1) production setting on the same supports; (2) the relations missed there are searched again on their
# supports in the exhaustive setting (T1 = 1e9, RHOCAP = RHOCAP2 = 1e6, no MFB) and must all be found.
#   python3 refind.py            (one core; writes val/refind_*.txt and prints a table)
import subprocess, pickle, os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
# file -> (w, Y, supports): ("rand", S, seed) as in k125/relations/run_slices*.sh, or a k125s PART
SL = {"w4_Y1e6_part0of10": (4, "1e6", "rr:10:0"),
      "w5_Y1e6": (5, "1e6", ("rand", 10000, 0)), "w5_Y1e7": (5, "1e7", ("rand", 10000, 0)),
      "w6_Y1e6": (6, "1e6", ("rand", 5000, 0)), "w6_Y1e7": (6, "1e7", ("rand", 5000, 0)),
      "w7_Y1e6": (7, "1e6", ("rand", 2500, 0)), "w7_Y1e7": (7, "1e7", ("rand", 2500, 0)),
      "w8_Y1e6": (8, "1e6", ("rand", 1250, 0)), "w8_Y1e7": (8, "1e7", ("rand", 1250, 0)),
      "w6_Y1e6_b": (6, "1e6", ("rand", 40000, 1)), "w6_Y1e7_b": (6, "1e7", ("rand", 40000, 1)),
      "w7_Y1e6_b": (7, "1e6", ("rand", 20000, 1)), "w7_Y1e7_b": (7, "1e7", ("rand", 20000, 1)),
      "w8_Y1e6_b": (8, "1e6", ("rand", 10000, 1)), "w8_Y1e7_b": (8, "1e7", ("rand", 10000, 1))}
def key(r):
    c, coef, x, lp = r
    lp = () if lp is None else ((lp,) if isinstance(lp, int) else tuple(sorted(lp)))
    return (c, tuple(sorted(coef)), x, lp)
def run(env, par, w, part, Y, B1, T1, out):
    e = dict(os.environ); e.update(env)
    o = subprocess.run(["taskset", "-c", "0", "./k125s", par, str(w), part, Y, "1e10", "3", "1", "2", B1, T1, out + ".txt"], env=e, capture_output=True, text=True, check=True).stdout.strip()
    subprocess.run(["python3", "k125post.py", "5", "3", Y, "1e10", "3", out + ".pkl", out + ".txt"], check=True, capture_output=True)
    return o, {key(r) for r in pickle.load(open(out + ".pkl", "rb"))}
tot = [0, 0, 0, 0]; bad = 0
for name, (w, Y, sup) in SL.items():
    old = {key(r) for r in pickle.load(open("data/%s.pkl" % name, "rb"))}
    par = "params125_%s.txt" % Y
    if isinstance(sup, tuple):
        sf = "val/refind_sup_%s.txt" % name
        subprocess.run(["python3", "gen_supports.py", "125", str(w), str(sup[1]), str(sup[2]), sf], check=True)
        part = "file:" + sf
    else: part = sup
    o, new = run({"MFB": "1e27"}, par, w, part, Y, "1e6", "140", "val/refind_%s" % name)
    miss = old - new
    # exhaustive re-run on the supports of the missed relations
    found2 = set()
    if miss:
        sf2 = "val/refind_miss_%s.txt" % name
        sups = sorted({tuple(i for i, a in r[1]) for r in miss})
        open(sf2, "w").write("".join(" ".join(map(str, I)) + "\n" for I in sups))
        o2, n2 = run({"RHOCAP": "1000000", "RHOCAP2": "1000000"}, par, w, "file:" + sf2, Y, "1e6", "1e9", "val/refind_ex_%s" % name)
        found2 = miss & n2
    ok = (miss - found2) == set()
    bad += not ok
    print("%-18s old %4d | production: found %4d (%.1f%%), new not in old %d | missed %d, found in exhaustive re-run %d -> %s"
          % (name, len(old), len(old & new), 100 * len(old & new) / max(1, len(old)), len(new - old), len(miss), len(found2), "OK" if ok else "NOT ALL FOUND"), flush=True)
    tot[0] += len(old); tot[1] += len(old & new); tot[2] += len(miss); tot[3] += len(found2)
print("total: old %d, production found %d (%.1f%%), missed %d, all missed found in the exhaustive re-run: %s" % (tot[0], tot[1], 100 * tot[1] / tot[0], tot[2], tot[2] == tot[3]))
sys.exit(1 if bad else 0)
