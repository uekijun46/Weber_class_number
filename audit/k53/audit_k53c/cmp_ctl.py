# compare span_fast_ctl.py step (c) data (blk, ent, D) with span_fast2 dump + det_np.block + det_np combine results
import sys, pickle, glob
sys.path.insert(0, "/home/claude/audit_k53c/src")
import det_np
if hasattr(sys, "set_int_max_str_digits"): sys.set_int_max_str_digits(0)
ctl = pickle.load(open(sys.argv[1], "rb")); dump = sys.argv[2]
p, cols, cand, rows, n = det_np.load(dump)
ok = True
def chk(c, m):
    global ok
    if not c: ok = False; print("MISMATCH:", m)
chk(ctl["cols"] == cols, "cols"); chk(ctl["cand"] == cand, "cand order")
for (b, blk, ent, D, k) in ctl["sets"]:
    blk2, ent2, ts2 = det_np.block(p, cols, cand, rows, n, b)
    chk(blk == blk2, "set %d rows" % b); chk(ent == ent2, "set %d entries" % b)
    fs = glob.glob("nmdet_*_set%d.txt" % b)
    if fs:
        D2 = int(open(fs[0]).read().split()[2]); chk(D == D2, "set %d value" % b)
        print("set %d: rows, entries equal; Nm det equal: %s (%s digits)" % (b, D == D2, len(str(D))))
print("ALL EQUAL" if ok else "DIFFERENCES")
