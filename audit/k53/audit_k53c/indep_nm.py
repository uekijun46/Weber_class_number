# Independent computation of Nm(det) for one set of rows: PARI, Gaussian elimination over the FIELD
# F_l[x]/(Phi_p) = F_{l^(p-1)} for primes l that are INERT in Q(zeta_p) (l mod p a primitive root),
# then norm to F_l (= Res(det, Phi_p) mod l = Nm(det) mod l); CRT until the modulus exceeds 2*bound.
# Different primes (inert, ~2^62, not = 1 mod p), different algorithm (no evaluation at roots of unity, no float64).
#   python3 indep_nm.py CTL.pkl SETPOS        (CTL.pkl from span_fast_ctl.py: blk, ent, D per set)
import sys, math, pickle, time
import cypari2
pari = cypari2.Pari(); pari.allocatemem(2*10**9)
if hasattr(sys, "set_int_max_str_digits"): sys.set_int_max_str_digits(0)
from flint import fmpz

def primroot_mod(l, p):
    r = l % p
    if r == 0: return False
    return all(pow(r, (p - 1) // q, p) != 1 for q in [q for q in range(2, p) if (p - 1) % q == 0 and fmpz(q).is_prime()])

def main():
    d = pickle.load(open(sys.argv[1], "rb")); pos = int(sys.argv[2]); p = int(sys.argv[3])
    b, blk, ent, D, k = d["sets"][pos]
    n = len(ent)
    ts = [sum(p * sum(v * v for v in e) - sum(e) ** 2 for e in rw) for rw in ent]
    num = math.prod(ts) ** (p - 1); den = (p - 1) ** (n * (p - 1)); bound = math.isqrt(num // den + 1) + 1
    # matrix of integer polynomials in PARI
    rowsP = []
    for rw in ent:
        rowsP.append([pari("Pol(%s,'x)" % (list(reversed(e)) if e else [0])) if e else pari(0) for e in rw])
    M = pari.matrix(n, n, [x for r in rowsP for x in r])
    Phi = pari("polcyclo(%d,'x)" % p)
    mod = 1; r = 0; l = 2 ** 62; cnt = 0; t0 = time.time()
    while mod <= 2 * bound:
        l -= 1
        while not (fmpz(l).is_prime() and primroot_mod(l, p)): l -= 1
        g = pari.ffgen(pari("Mod(1,%d)" % l) * Phi, "a")
        Ml = pari.subst(M, "x", g)
        dt = pari.matdet(Ml)
        v = int(pari.lift(pari.norm(dt))) if dt != 0 else 0
        # norm(dt) is in F_l: as an FFELT it may be a polynomial of degree 0
        r = r + mod * ((v - r) * pow(mod, -1, l) % l); mod *= l; cnt += 1
    if r > mod // 2: r -= mod
    print("set index b=%d: independent Nm(det) %s (%d inert primes, %.1f s); det_np/span_fast value D %s; equal: %s"
          % (b, "= 0" if r == 0 else "has %d digits" % len(str(abs(r))), cnt, time.time() - t0,
             "= 0" if D == 0 else "has %d digits" % len(str(D)), r == D))
    return r

if __name__ == "__main__":
    main()
