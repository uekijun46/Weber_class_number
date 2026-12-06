"""Rigorous psi-kernel Grantham-Smith bound.

Usage:
  python3 bound.py 47 FILE  "a0,a1,a2"  [l10far]      # k_p with split primes from FILE (certificate)
  python3 bound.py 53 1e6   "a0,a1"     [l10far]      # k_p, hypothesis: all split primes < Y principal
psi(u) = a0 + a1 u^2 + a2 u^4 + ...  (rationals, e.g. "3845/1000,-96/5,3129/100").

h < hR psi(1) / (4 (G_M^psi - NEG)),
NEG <= zeta_K(2 sigma) sup_{Y0 <= N < N_far} max(0,-g) N^{2 sigma} + zeta_K(2 sigma') sup_{N >= N_far} |g| N^{2 sigma'}.
"""
import sys, os, math, time, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as Fr
from flint import arb, ctx
from gpsi import P_from_psi, psi_at1
from field import FieldKp, read_primes, split_primes_below
from scan import Scanner, sup_weighted, LN10

SIGMAS = [Fr(x, 1000) for x in (502, 505, 510, 515, 520, 530, 550, 600, 700, 800, 1000)]
SIGMAS_FAR = [Fr(x, 1000) for x in (510, 550, 600, 700, 800, 1000, 1250, 1500)]


def main():
    p = int(sys.argv[1]); src = sys.argv[2]
    acoef = [Fr(x) for x in sys.argv[3].split(',')]
    l10far = float(sys.argv[4]) if len(sys.argv) > 4 else None
    step10 = float(Fr(os.environ.get('STEP10', '1/64')))
    t0 = time.time()
    if p == 125:
        from field125 import FieldK125
        Y = int(float(src)); F = FieldK125(Y)
        desc = (f"k_(5^3), HYPOTHESIS: all prime ideals above the {len(F.S)} split primes < {Y} principal; "
                f"f=5 primes < 1e5: {len(F.F5)}, f=25 primes < 1e4: {len(F.F25)} (principal since h(k_5)=h(k_25)=1)")
    elif os.path.exists(src):
        S = read_primes(src); desc = f"split primes from {src} ({len(S)})"
        F = FieldKp(p, S)
    else:
        Y = int(float(src)); S = split_primes_below(p, Y); desc = f"HYPOTHESIS: all {len(S)} split primes < {Y} principal"
        F = FieldKp(p, S)
    P = P_from_psi(acoef)
    psi1 = psi_at1(acoef)
    print(f"{desc}; Y0 = {F.Y0}; inert < 2000: {len(F.inert)}")
    print(f"psi(u) = " + " + ".join(f"({a})u^{2*k}" for k, a in enumerate(acoef)) + f";  psi(1) = {psi1} = {float(psi1):.6g}")
    print(f"P(z) = (4z-1)psi(2z) coefficients: {[str(c) for c in P]}")
    if not psi1 > 0: raise SystemExit("FAIL: psi(1) <= 0")
    ctx.prec = 160
    print(f"hR = {F.hR.str(15)}", flush=True)
    # far end: where |g| N^{2 sigma'} is negligible (default: saddle c = 1.6)
    from scipy.special import digamma
    if l10far is None:
        l10far = (F.n * digamma(1.6) - F.n * math.log(math.pi) + float(F.logD.mid())) / 2 / LN10
    sc = Scanner(F, P)
    a10 = (math.log(F.Y0) - 1e-6) / LN10   # a0 < log Y0
    t1 = time.time()
    recs, st = sc.scan(a10, l10far, step10=step10)
    b_far = recs[-1][0] if recs else None
    ell_far = l10far * LN10  # exact double used as the scan's right end
    print(f"scan [10^{a10:.4f}, 10^{l10far:.3f}] in log10 N, step {step10:.5g}: {st}, {time.time()-t1:.0f}s", flush=True)
    # sign profile summary
    negs = [(b, x) for b, x in recs if x > 0]
    if negs:
        print(f"intervals with possible negative values: {len(negs)}, right ends from 10^{negs[0][0]/LN10:.4f} to 10^{negs[-1][0]/LN10:.4f}")
    G = None
    # G_M
    c = F.c_saddle_M(P); c = Fr(round(c * 1024), 1024)
    t1 = time.time()
    if os.environ.get('SKIPG'):
        G = arb(float(os.environ['SKIPG']))  # NOT rigorous: only for exploring psi
        print("WARNING: G_M taken from SKIPG (not rigorous)")
    else:
        G = F.G_M(P, arb(c.numerator) / c.denominator)
    print(f"G_M^psi = {G.str(12)}  (line c = {float(c)}, {time.time()-t1:.0f}s)", flush=True)
    # neg (finite range)
    best = None
    for s in SIGMAS:
        sa = arb(s.numerator) / s.denominator
        v = (sup_weighted(recs, sa) * F.zetaK(2 * sa)).upper()
        if best is None or v < best[0]: best = (arb(v), s)
    neg1, s1 = best
    sa = arb(s1.numerator) / s1.denominator
    top = sorted(((float(((x * (2 * sa * arb(b)).exp()).log()).mid()) / LN10, b / LN10) for b, x in recs if x > 0), reverse=True)
    # show the largest contributions in distinct regions (separated by 0.5 decade)
    shown = []
    for v, l in top:
        if all(abs(l - l2) > 0.5 for _, l2 in shown): shown.append((v, l))
        if len(shown) >= 5: break
    print("largest weighted negative parts (log10 value, log10 N):", [(round(v, 3), round(l, 3)) for v, l in shown])
    json.dump([(b, float(x.mid()) if x > 0 else 0.0) for b, x in recs], open(os.environ.get('RECS', '/dev/null'), 'w'))
    # far range
    bestf = None
    ellf = arb(ell_far)
    for s in SIGMAS_FAR:
        sa = arb(s.numerator) / s.denominator
        cr = sc.crude(P, ell_far, cmin=s)  # s a Fraction: c >= sigma' exactly
        v = (cr * (2 * sa * ellf).exp() * F.zetaK(2 * sa)).upper()
        if bestf is None or v < bestf[0]: bestf = (arb(v), s)
    neg2, s2 = bestf
    neg = neg1 + neg2
    print(f"NEG <= {neg1.str(6)} (finite range, sigma = {s1}) + {neg2.str(6)} (N >= 10^{l10far:.3f}, sigma' = {s2})")
    psi1a = arb(psi1.numerator) / psi1.denominator
    Rlow = 4 * (G - neg) / psi1a
    print(f"R >= {Rlow.lower()}   (G/psi(1) = {(G/psi1a).str(8)}, NEG/G = {(neg/G).str(4)})")
    if not Rlow > 0: raise SystemExit("FAIL: lower bound for R is not positive")
    hb = (F.hR / Rlow).upper()
    print(f"h < {arb(hb).str(10)}   (log10 = {float(arb(hb).log().mid())/LN10:.4f})")
    print(f"total time {time.time()-t0:.0f}s")


if __name__ == '__main__':
    main()
