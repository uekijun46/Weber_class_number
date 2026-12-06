# Unit tests of det_np.residue against an exact pure-Python computation (no numpy, no float).
import sys, random
sys.path.insert(0, "/home/claude/audit_k53c/src")
import det_np
from flint import nmod_mat
random.seed(1)

def exact_residue(p, n, ent, l, w):
    v = 1
    for e in range(1, p):
        we = pow(w, e, l)
        M = []
        for rw in ent:
            for c in rw:
                s = 0
                for d, cd in enumerate(c): s += cd * pow(we, d, l)
                M.append(s % l)
        v = v * int(nmod_mat(n, n, M, l).det()) % l
    return v

def run(p, n, gen, label, K=3):
    ent = [[gen(p) for _ in range(n)] for _ in range(n)]
    for rw in ent:
        for c in rw:
            while c and c[-1] == 0: c.pop()
    A3, mx = det_np.coeff_array(p, ent, n)
    ls = det_np.primes31(p, K)
    bad = 0
    for l, w in ls:
        a = det_np.residue(p, n, A3, ent, l, w); b = exact_residue(p, n, ent, l, w)
        bad += (a != b)
    print("%-55s p=%d n=%d path=%s: %d/%d residues differ" % (label, p, n, "int64" if A3 is not None else "python", bad, K))

# worst case for the float path: every reduced entry = l-1 (coefficient -1) and powers near l
run(53, 3, lambda p: [-1] * (p - 1), "p=53, all coefficients -1 (max reduced entry)")
run(53, 3, lambda p: [random.randrange(-2**62 + 1, 2**62) for _ in range(p - 1)], "p=53, coefficients up to 2^62 (int64 path)")
run(53, 3, lambda p: [random.randrange(-2**200, 2**200) for _ in range(p - 1)], "p=53, coefficients up to 2^200 (python path)")
run(53, 3, lambda p: [random.choice([0, 0, 1, -1, 2]) for _ in range(p - 1)], "p=53, small coefficients")
run(67, 3, lambda p: [-1] * (p - 1), "p=67 (beyond the p<=65 limit), coefficients -1")
run(131, 3, lambda p: [-1] * (p - 1), "p=131, coefficients -1")
run(131, 3, lambda p: [random.randrange(-2**40, 2**40) for _ in range(p - 1)], "p=131, random coefficients")
run(257, 3, lambda p: [-1] * (p - 1), "p=257, coefficients -1")
run(521, 3, lambda p: [-1] * (p - 1), "p=521, coefficients -1")
run(521, 3, lambda p: [random.randrange(-2**40, 2**40) for _ in range(p - 1)], "p=521, random coefficients")
