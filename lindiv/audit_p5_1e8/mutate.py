#!/usr/bin/env python3
"""Negative tests of check_lines.py (mode struct): each mutation of a valid file must be reported.
usage: mutate.py FILE A B TMPDIR      (FILE: a valid certificate file for the primes of [A, B), a few thousand lines)
"""
import sys, subprocess, os, random
import mylib as L

fn, A, B, tmp = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
here = os.path.dirname(os.path.abspath(__file__))
orig = open(fn).read().split("\n")[:-1]
rng = random.Random(5)

def run(lines):
    p = os.path.join(tmp, "mut.txt")
    open(p, "w").write("".join(x + "\n" for x in lines))
    r = subprocess.run([sys.executable, os.path.join(here, "check_lines.py"), p, A, B, "struct"], capture_output=True, text=True)
    return r.returncode, r.stdout

def fields(ln):
    t = ln.split(" "); k = t.index("|")
    return t[:k], t[k + 1:]

def join(a, b):
    return " ".join(a + ["|"] + b)

def other_prime_same_form(ell, nc, R):
    k = (R - 1) // (2 * ell * 5 ** nc) + 1
    while not L.pocklington(2 * ell * 5 ** nc * k + 1, ell, nc):
        k += 1
    return 2 * ell * 5 ** nc * k + 1

def composite_same_form(ell, nc, R):
    k = (R - 1) // (2 * ell * 5 ** nc) + 1
    while L.pocklington(2 * ell * 5 ** nc * k + 1, ell, nc):
        k += 1
    return 2 * ell * 5 ** nc * k + 1

muts = []
i = 100
a, b = fields(orig[i])
def M(name, f, expect_fail=True):
    muts.append((name, f, expect_fail))
M("unchanged file", lambda o: o, False)
M("a line removed", lambda o: o[:50] + o[51:])
M("a line duplicated", lambda o: o[:50] + [o[50]] + o[50:])
M("two lines swapped", lambda o: o[:50] + [o[51], o[50]] + o[52:])
M("a composite ell inserted", lambda o: o[:50] + [o[50].replace(o[50].split()[0], str(int(o[50].split()[0]) + 2), 1) if not L.is_prime_small(int(o[50].split()[0]) + 2) else o[50]] + o[50:])
M("s changed", lambda o: o[:i] + [join([a[0], str(int(a[1]) + 1)] + a[2:], b)] + o[i + 1:])
M("f changed", lambda o: o[:i] + [join(a[:2] + ["3"] + a[3:], b)] + o[i + 1:])
M("nold + 1 (one more configuration copied)", lambda o: o[:i] + [join(a[:3] + [str(int(a[3]) + 1)] + a[4:], b + [b[-1]])] + o[i + 1:])
M("nold - 1 (last configuration dropped)", lambda o: o[:i] + [join(a[:3] + [str(int(a[3]) - 1)] + a[4:], b[:-1])] + o[i + 1:])
M("nc + 1 without changing R and the configurations", lambda o: o[:i] + [join(a[:4] + [str(int(a[4]) + 1)] + a[5:], b)] + o[i + 1:])
M("nc + 1, first configuration dropped, R unchanged (congruence must fail or hold by accident)", lambda o: o[:i] + [join(a[:4] + [str(int(a[4]) + 1)] + a[5:], b[1:])] + o[i + 1:], None)
M("nc - 1, first configuration repeated (layer nc - 1 has no valid configuration)", lambda o: o[:i] + [join(a[:4] + [str(int(a[4]) - 1)] + a[5:], [b[0]] + b)] + o[i + 1:])
M("a configuration dropped", lambda o: o[:i] + [join(a, b[1:])] + o[i + 1:])
M("R replaced by a composite of the same form", lambda o: o[:i] + [join(a[:5] + [str(composite_same_form(int(a[0]), int(a[4]), int(a[5])))] + a[6:], b)] + o[i + 1:])
M("R + 2 ell (wrong congruence)", lambda o: o[:i] + [join(a[:5] + [str(int(a[5]) + 2 * int(a[0]))] + a[6:], b)] + o[i + 1:])
M("R replaced by another prime of the same form (NOT detectable by struct; the unit condition is a separate check)", lambda o: o[:i] + [join(a[:5] + [str(other_prime_same_form(int(a[0]), int(a[4]), int(a[5])))] + a[6:], b)] + o[i + 1:], False)
M("exceptional layer nc added", lambda o: o[:i] + [join(a + [f"{a[4]}:{a[5]}"], b)] + o[i + 1:])
M("exceptional layer with a composite R'", lambda o: o[:i] + [join(a + [f"1:{composite_same_form(int(a[0]), int(a[4]), int(a[5]))}"], b)] + o[i + 1:])
M("leading zero", lambda o: o[:i] + [join(a[:4] + ["0" + a[4]] + a[5:], b)] + o[i + 1:])
M("double space", lambda o: o[:i] + [o[i].replace(" ", "  ", 1)] + o[i + 1:])
for j in range(len(b)):
    d, r0, K = (int(x) for x in b[j].split(":"))
    def mk(j=j, nd=None, nr=None, nK=None):
        d, r0, K = (int(x) for x in b[j].split(":"))
        c = f"{d if nd is None else nd}:{r0 if nr is None else nr}:{K if nK is None else nK}"
        return lambda o: o[:i] + [join(a, b[:j] + [c] + b[j + 1:])] + o[i + 1:]
    if j < 3:
        M(f"configuration {j}: K + 2", mk(nK=K + 2), None)
        M(f"configuration {j}: K - 1", mk(nK=K - 1))
        M(f"configuration {j}: rho0 + 1", mk(nr=r0 + 1), None)
        M(f"configuration {j}: d + 1", mk(nd=d + 1), None)
        M(f"configuration {j}: d * ell", mk(nd=d * int(a[0])))
    else:
        M(f"configuration {j}: K = 1", mk(nK=1))
if len(b) >= 2:
    M("configurations 0 and 1 exchanged", lambda o: o[:i] + [join(a, [b[1], b[0]] + b[2:])] + o[i + 1:], None)
bad = 0; und = 0
for name, f, expect in muts:
    rc, out = run(f(list(orig)))
    prob = out.split("PROBLEMS:")[1].strip()[:110] if "PROBLEMS:" in out else ""
    if expect is None:
        tag = "reported" if rc else "accepted (the mutated value happens to satisfy the conditions)"
        und += (rc == 0)
    else:
        good = (rc != 0) == expect
        bad += (not good)
        tag = ("reported" if rc else "accepted") + ("" if good else "   <-- UNEXPECTED")
    print(f"{name}: {tag} {prob}")
print(f"MUTATIONS: {len(muts)}; unexpected outcomes {bad}; mutations of a configuration that are still valid configurations: {und}")
