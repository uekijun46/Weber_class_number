# Make a copy of the k_37 dump with ONE coefficient of one entry of a row of set 1 changed by +1.
import sys, pickle, numpy as np
d = pickle.load(open(sys.argv[1], "rb"))
p, cols, cand, rows = d["p"], d["cols"], d["cand"], d["rows"]
n = len(cols); i = cand[1 * n + 7]          # 8th row of set 1
idx, a = rows[i]
a = a.copy(); a[0, 0] += 1; rows[i] = (idx, a)
pickle.dump(d, open(sys.argv[2], "wb"), protocol=4)
print("changed row", i, "column index", int(idx[0]))
