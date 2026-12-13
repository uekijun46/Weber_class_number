#!/usr/bin/env python3
# Dense FAKE matrices over A (k_{p^n}) written as span_fast_n dumps (test input for det_np_n.py):
#   python3 make_dense_dump.py p n n_cols nrows bits OUT [seed] [bigbits]
# every entry random with coefficients in [-2^bits, 2^bits]; if bigbits is given, a few coefficients get that many bits.
import sys, random
sys.path.insert(0, "/home/claude/weber_class_number/k125v")
import span_fast_n as S
from span_n import ring_of
from verify import K
from flint import fmpz_poly
p, nl, nc, nr, bits, out = [int(v) for v in sys.argv[1:6]] + [sys.argv[6]]
seed = int(sys.argv[7]) if len(sys.argv) > 7 else 1; bigbits = int(sys.argv[8]) if len(sys.argv) > 8 else None
rnd = random.Random(seed); F = K(p, nl); A = ring_of(F.N)
rows = []
for r in range(nr):
    row = {}
    for c in range(nc):
        co = [rnd.randint(-2 ** bits, 2 ** bits) for _ in range(A.phi)]
        if bigbits and rnd.random() < 0.02: co[rnd.randrange(A.phi)] = rnd.choice((1, -1)) * rnd.getrandbits(bigbits)
        row[10 ** 9 + c] = fmpz_poly(co)
    rows.append(row)
T, alive, cols, npiv = S.prove_ab(F, rows, nc, (1000000, 0))
cand, blocks, l0 = S.choose_sets(F, rows, alive, cols, 2)
sha = S.write_dump(out, F, rows, alive, cols, cand, blocks, T, dict(cert="FAKE dense", cert_sha256="FAKE", pivots=npiv, core=nc, rows_opt=[1000000, 0], l0=l0))
print(out, sha, len(cols), len(blocks))
