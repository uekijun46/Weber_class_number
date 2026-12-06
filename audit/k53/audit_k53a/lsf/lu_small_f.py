"""ell with order f >= 2 mod 53 and ell^f < B (the ell = 1 mod 53, f = 1, are done by luf.c), checked by
first_layers/lu1.py's check (Lemma U, n = 1).  ell = 53 is Iwasawa's theorem; ell = 2 has f = 52 and 2^52 > B for B < 4.5e15.
Usage: python3 lu_small_f.py B  (needs first_layers/lu1.py on the path, e.g. a worktree of the branch first-layers)."""
import sys
from flint import fmpz
from lu1 import check, order_mod
p = 53; B = float(sys.argv[1])
todo = []
ell = 3
while ell * ell < B:
    if ell != p and fmpz(ell).is_prime():
        f = order_mod(ell, p)
        if f >= 2 and ell ** f < B: todo.append((ell, f))
    ell += 2
print(f"B = {B:.4g}: 2^52 = {2**52} {'>= B' if 2**52 >= B else '< B: ell = 2 needs a separate argument'}; odd ell != 53 with f >= 2 and ell^f < B: {len(todo)}")
bad = [ell for ell, f in todo if check(p, ell) is None]
print("FAIL", bad if bad else "none")
sys.exit(1 if bad else 0)
