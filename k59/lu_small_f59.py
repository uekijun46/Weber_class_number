"""ell with order f >= 2 mod 59 and ell^f < B (the ell = 1 mod 59, f = 1, are done by k53/luf.c with p = 59), checked by
first_layers/lu1.py's check (Lemma U, n = 1).  ell = 59 is Iwasawa's theorem; ell = 2 has f = 58 and 2^58 > B.
Usage (from the repository root): python3 k59/lu_small_f59.py B      (B = upper bound of h(k_59), e.g. 7.6823019622e10)
Failures are reported with SystemExit(1), not with assert."""
import sys
sys.path.insert(0, 'first_layers')
from lu1 import check, order_mod
from flint import fmpz
p = 59; B = float(sys.argv[1])
if 2 ** order_mod(2, p) < B: raise SystemExit('ell = 2 needs a separate argument')
todo = []
l = 3
while l * l < B:
    if l != p and fmpz(l).is_prime():
        f = order_mod(l, p)
        if f >= 2 and l ** f < B: todo.append((l, f))
    l += 2
print(f"B = {B:.11g}: 2^{order_mod(2, p)} >= B; odd ell != {p} with f >= 2 and ell^f < B: {len(todo)}, f in {sorted(set(f for _, f in todo))}, largest {max(x for x, _ in todo)}")
bad = [x for x, f in todo if check(p, x) is None]
print("ALL PASS" if not bad else f"FAIL {bad}")
if bad: raise SystemExit(1)
