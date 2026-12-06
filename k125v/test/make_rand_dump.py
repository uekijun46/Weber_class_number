#!/usr/bin/env python3
# A dump (span_fast_n.write_dump) from FAKE random rows over A = Z[x]/(Phi_N) (k_{p^n}), for tests of det_np_n.py:
#   python3 make_rand_dump.py p n OUT.npz [--C c] [--R r] [--B b] [--core k] [--sets s] [--seed s]
import sys, os, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from flint import fmpz_poly
import span_fast_n as S
from span_n import ring_of
from verify import K
args = sys.argv[1:]; opt = {}
for k in ["--C", "--R", "--B", "--core", "--sets", "--seed", "--kmax"]:
    if k in args: i = args.index(k); opt[k] = int(args[i + 1]); del args[i:i + 2]
p, nl, out = int(args[0]), int(args[1]), args[2]
C = opt.get("--C", 24); R = opt.get("--R", 4 * C); B = opt.get("--B", 1000); core = opt.get("--core", 8)
F = K(p, nl); A = ring_of(F.N); N = A.N; rnd = random.Random(opt.get("--seed", 3)); rows = []
for r in range(R):
    row = {}
    for q in rnd.sample(range(C), rnd.randint(1, min(C, opt.get("--kmax", 5)))):
        e = A.mono(rnd.randrange(N), rnd.choice((1, -1))) if rnd.random() < 0.4 else A.red(fmpz_poly([rnd.randint(-B, B) for _ in range(rnd.randint(1, N))]))
        if e != A.zero: row[10 ** 9 + q] = e
    if row: rows.append(row)
T, alive, cols, npiv = S.prove_ab(F, rows, core, (1000000, 0))
cand, blocks, l0 = S.choose_sets(F, rows, alive, cols, opt.get("--sets", 3))
sha = S.write_dump(out, F, rows, alive, cols, cand, blocks, T, dict(cert="FAKE random rows", cert_sha256="FAKE", pivots=npiv, core=core, rows_opt=[1000000, 0], l0=l0))
print("dump %s: %d columns, %d sets, sha256 %s" % (out, len(cols), len(blocks), sha))
