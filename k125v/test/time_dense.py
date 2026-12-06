#!/usr/bin/env python3
# TIMING ONLY: step (c) of det_np_n.py on a FAKE dense n x n matrix over A = Z[x]/(Phi_125) (k_{5^3}).
#   python3 time_dense.py n [--bits b] [--density d] [--primes k]
# Entries: with probability d a random polynomial of degree < 100 with coefficients uniform in [-2^(b-1), 2^(b-1)], else 0.
# Prints: bounds (norm mode, elem mode) and the numbers of auxiliary primes l < 2^47 they need; time per auxiliary prime
# (evaluation, matrix construction, determinants); time of the elem-mode finish (interpolation, CRT, resultant) for a
# polynomial of the bound's size; peak RSS.
import sys, os, time, resource, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import numpy as np
from flint import nmod_mat, fmpz_poly
import det_np_n as D
args = sys.argv[1:]; opt = {}
for k in ["--bits", "--density", "--primes"]:
    if k in args: i = args.index(k); opt[k] = args[i + 1]; del args[i:i + 2]
n = int(args[0]); bits = int(opt.get("--bits", 20)); dens = float(opt.get("--density", 1.0)); kp = int(opt.get("--primes", 2))
rss = lambda: resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024
L = D.Layer(5, 3); ph = L.ph; rng = np.random.default_rng(1)
mask = rng.random((n, n)) < dens; rp, cp = np.nonzero(mask)
co = rng.integers(-2 ** (bits - 1), 2 ** (bits - 1), size=(len(rp), ph), dtype=np.int64)
M = D.Mat(n, ph, rp, cp, co64=co)
print("n %d, nonzero entries %d (density %.2f), coefficients %d bits; maxrss %.0f MB" % (n, len(rp), dens, bits, rss()), flush=True)
t0 = time.time(); Bn, Bc = D.bounds(L, M); t1 = time.time()
Kn, Kc = L.nprimes(Bn), L.nprimes(Bc)
print("bounds (%.1f s): norm mode %d bits -> %d primes; elem mode %d bits -> %d primes (ratio %.0f)" % (t1 - t0, Bn.bit_length(), Kn, Bc.bit_length(), Kc, Kn / Kc), flush=True)
for k in range(kp):
    l, w = L.aux(k); t0 = time.time()
    ev = D.eval_entries(L, M, l, w, list(range(25))); t1 = time.time()
    Dm = np.zeros((25, n, n), dtype=np.int64); Dm[:, M.rpos, M.cpos] = ev.T
    mats = [nmod_mat(n, n, Dm[j].ravel().tolist(), l) for j in range(5)]; t2 = time.time()
    dets = [m.det() for m in mats]; t3 = time.time()
    print("aux prime %d: evaluation of 25 of the 100 points %.2f s; 5 matrices built %.2f s; 5 dets %.2f s" % (k, t1 - t0, t2 - t1, t3 - t2), flush=True)
    del ev, Dm, mats
    t0 = time.time(); vals = D.residues(L, M, l, w); t1 = time.time()
    print("aux prime %d: residues() total %.1f s (all 100 points); maxrss %.0f MB" % (k, t1 - t0, rss()), flush=True)
# elem-mode finish for a polynomial of the bound's size
cb = Bc.bit_length(); rnd = random.Random(1)
t0 = time.time(); co = [rnd.getrandbits(cb) - (1 << (cb - 1)) for _ in range(ph)]
res = {}
ls = [L.aux(k)[0] for k in range(Kc)]
cm = [[c % l for c in co] for l in ls]; t1 = time.time()
cr = D.crt_vec(cm, ls); t2 = time.time()
r = fmpz_poly(co).resultant(L.Phi); t3 = time.time()
print("elem finish for %d-bit coefficients: CRT of %d primes x 100 coefficients %.1f s; resultant %.1f s (|Nm| %d bits)" % (cb, Kc, t2 - t1, t3 - t2, abs(r).bit_length()), flush=True)
print("maxrss %.0f MB" % rss())
