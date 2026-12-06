# The supports of span_search_c.py --rand S (part index j0 = seed), in the same order, one per line, for k125s file:PATH.
#   python3 gen_supports.py N w S j0 OUT
import sys, random
N, w, S, j0, out = int(sys.argv[1]), int(sys.argv[2]), int(float(sys.argv[3])), int(sys.argv[4]), sys.argv[5]
def canonical(I):
    for a in I[1:]:
        if tuple(sorted((i - a) % N for i in I)) < I: return False
    return True
rg = random.Random(1000003 * j0 + w); got = set(); L = []
while len(got) < S:
    I = (0,) + tuple(sorted(rg.sample(range(1, N), w - 1)))
    if I not in got and canonical(I): got.add(I); L.append(I)
open(out, "w").write("".join(" ".join(map(str, I)) + "\n" for I in L))
