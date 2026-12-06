# Check of the support partition of k125s.c (rank mode): for weight w, the union of the J parts (K125S_LIST=1) must be exactly
# the canonical supports of span_search_c.py (set of all I = (0,)+idx with canonical(I)), each exactly once; the rr mode
# must give exactly span_search_c.py's part j of J.   python3 check_partition.py w J [N]
import sys, itertools, subprocess, collections
w, J = int(sys.argv[1]), int(sys.argv[2]); N = int(sys.argv[3]) if len(sys.argv) > 3 else 125
def canonical(I):
    for a in I[1:]:
        if tuple(sorted((i - a) % N for i in I)) < I: return False
    return True
ref = [(0,) + idx for idx in itertools.combinations(range(1, N), w - 1) if canonical((0,) + idx)]
def run(part):
    o = subprocess.run(["./k125s", "params125_1e7.txt", str(w), part, "1e7", "1e10", "3", "1", "2", "1e5", "150", "/dev/null"],
                       env={"K125S_LIST": "1"}, capture_output=True, text=True, check=True)
    return [tuple(map(int, l.split())) for l in o.stdout.split("\n") if l.strip()]
allp = []; sizes = []
for j in range(J):
    s = run("rank:%d:%d" % (J, j)); sizes.append(len(s)); allp += s
c = collections.Counter(allp)
bad = 0
if set(c) != set(ref): bad += 1; print("rank: set differs", len(set(c) - set(ref)), len(set(ref) - set(c)))
if any(v != 1 for v in c.values()): bad += 1; print("rank: duplicates")
if sorted(allp) != allp: print("note: union not in lexicographic order")
print("w=%d J=%d: canonical supports %d, rank parts sizes min %d max %d, union ok=%s" % (w, J, len(ref), min(sizes), max(sizes), bad == 0))
for j in (0, J - 1):
    rr = run("rr:%d:%d" % (J, j))
    want = [(0,) + idx for t, idx in enumerate(itertools.combinations(range(1, N), w - 1)) if t % J == j and canonical((0,) + idx)]
    ok = rr == want; bad += not ok
    print("rr:%d:%d identical to span_search_c.py order: %s (%d)" % (J, j, ok, len(rr)))
sys.exit(1 if bad else 0)
