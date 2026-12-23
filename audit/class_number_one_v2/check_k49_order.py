"""Order of the list of relations of k_{7^2} (Prop 4.4 (3)): file order, and existence of a valid order.
Printed, not asserted."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from check_relations import parse, ROOT
fn = os.path.join(ROOT, 'relations/cert_k7_2.txt')
rows = [parse(l) for l in open(fn) if not (l.startswith('#') or l.startswith('L ') or not l.strip())]
M, p = 343, 7
split = lambda r: r != p and pow(r, p - 1, M) == 1
settled = {19}; bad = 0
for q, c, a, f in rows:
    if any(r not in settled for r in f if r != q and split(r)): bad += 1
    settled.add(q)
print("file order: violations", bad, "; first q", rows[0][0], "last q", rows[-1][0])
# fixed point
settled = {19}; todo = list(rows); changed = True
while changed:
    changed = False; rest = []
    for q, c, a, f in todo:
        if all(r in settled for r in f if r != q and split(r)):
            settled.add(q); changed = True
        else:
            rest.append((q, c, a, f))
    todo = rest
print("rows that cannot be settled in any order:", len(todo))
print("max q in list:", max(r[0] for r in rows), " settled count incl. 19:", len(settled))
