#!/usr/bin/env python3
# Independent check (PARI/GP via cypari2) of step (c) values, directly from the matrix in a dump.
#   python3 pari_check.py DUMP b COMBINED [--inert k] [--res RESFILE --kk a,b,c] [--lines m]
# (1) --inert k: k primes l (near 2^61, decreasing) that are primitive roots mod N, so Phi_N is irreducible mod l and
#     A/lA = F_l[y]/(Phi_N) = F_{l^phi} (a field).  PARI computes det C in this field (matdet over t_FFELT) and its norm to
#     F_l; this is Nm(det C) mod l.  Compared with the exact |Nm det C| of the combined file (Nm > 0: Q(zeta_N) is CM).
#     Independent of det_np_n.py's method (no evaluation at roots of unity, other primes, other library).
# (2) --res: for the first m lines of a residue file of det_np_n.py, PARI evaluates the entries at Mod(w, l)^k
#     (k = us[kk]) and computes matdet for the listed kk; compared with the stored values.
import sys, os, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import cypari2
from det_np_n import Dump, need
pari = cypari2.Pari(); pari.allocatemem(3 * 10 ** 9)
args = sys.argv[1:]
def opt(name, default):
    if name in args: k = args.index(name); v = args[k + 1]; del args[k:k + 2]; return v
    return default
ninert = int(opt("--inert", "0")); resf = opt("--res", None); kks = [int(v) for v in opt("--kk", "0,1,99").split(",")]
nlines = int(opt("--lines", "2"))
D = Dump(args[0]); b = int(args[1]); L = D.L; N = L.N; M = D.block_mat(b); n = M.n
lines = open(args[2]).read().split("\n"); Dv = int(lines[1])
need(lines[0].split()[4] == D.h and int(lines[0].split()[6]) == b, "combined file of another dump/set")
# the matrix as a PARI matrix of polynomials in y
ent = {}
for t in range(len(M.rpos)): ent[(int(M.rpos[t]), int(M.cpos[t]))] = M.coeffs(t)
def polstr(co): return "Pol([%s],y)" % ",".join(str(c) for c in reversed(co)) if co else "0"
rowsstr = ";".join(",".join(polstr(ent.get((i, j), [])) for j in range(n)) for i in range(n))
P = pari("[%s]" % rowsstr) if n > 1 else pari("Mat(%s)" % polstr(ent.get((0, 0), [])))
print("dump %s set %d: n %d, |Nm det| has %d digits" % (D.h, b, n, len(str(Dv))), flush=True)
bad = 0
if ninert:
    l = 2 ** 61 + 1; done = 0
    while done < ninert:
        l -= 2
        if not pari("isprime(%d)" % l) or int(pari("znorder(Mod(%d,%d))" % (l, N))) != L.ph: continue
        t0 = time.time()
        g = pari("ffgen(Mod(1,%d)*polcyclo(%d,y),'y)" % (l, N))
        Pg = pari("(M,g)->apply(e->subst(e,'y,g),M)")(P, g)
        d = pari.matdet(Pg); nm = int(pari("(d)->lift(norm(d))")(d)) % l
        ok = nm == Dv % l; bad += not ok; done += 1
        print("  inert l = %d (order of l mod N = %d): PARI Nm(det) mod l = %d, |Nm det| mod l = %d: %s (%.1f s)"
              % (l, L.ph, nm, Dv % l, "EQUAL" if ok else "DIFFERENT", time.time() - t0), flush=True)
if resf:
    rl = open(resf).read().split("\n")[1:1 + nlines]
    for line in rl:
        parts = [int(v) for v in line.split()]; k, l, w, vals = parts[0], parts[1], parts[2], parts[3:]
        for kk in kks:
            z = pari("Mod(%d,%d)^%d" % (w, l, L.us[kk]))
            Pz = pari("(M,z)->apply(e->subst(e,'y,z),M)")(P, z)
            v = int(pari("(d)->lift(d)")(pari.matdet(Pz)))
            ok = v == vals[kk]; bad += not ok
            print("  aux index %d, l = %d, k = us[%d] = %d: PARI det = %d, residue file %d: %s" % (k, l, kk, L.us[kk], v, vals[kk], "EQUAL" if ok else "DIFFERENT"), flush=True)
print("PARI CHECK %s" % ("PASSED" if bad == 0 else "FAILED (%d differences)" % bad))
sys.exit(1 if bad else 0)
