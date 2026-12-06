// Lemma U (lindiv/README.md, Section 2) for the layer n = 3 of the cyclotomic Z_5-extension, k_{5^3} (degree 125),
// for the primes ell = 1 mod 125 (order f = 1 modulo 125, so r = min(n, s) = 3, tau = sigma).  Audited 2026-12-07 (docs/audit_k125b.md).
//   R = 1 mod 2*ell*5^4 prime (Pocklington: R - 1 = t * F, F = 2*ell*625, F^2 > R, prime factors 2, 5, ell of F),
//   z in F_R of order 625 (first x = 2, 3, ... with z = x^((R-1)/625) of order 625; same rule as luf.c / units2.py with n0 = n + 1),
//   D_j = prod_{delta in mu_4 mod 625} (1 - z^{6^j delta}),  u_j = D_{j+1} / D_j = sigma^j(eta_3) mod r,
//   v_j = u_j^((R-1)/ell) = omega^{d_j}  (0 <= j < 125).
// Phi_125 splits into linear factors over F_ell (theta of order 125), so
//   gcd(sum_j d_j X^j, Phi_125) = 1  <=>  W_k := prod_j v_j^{theta^{kj} mod ell} != 1  for all k in (Z/125)^x.
// The 100 values W_k are computed by a radix-5 decimation-in-time DFT "in the exponent" (about 1,280 exponentiations by
// exponents < ell instead of 12,400 for Horner in every k).
// If the test passes, ell does not divide h(k_{5^3}) / h(k_{5^2}).
// Usage: ./luf3 lo hi [list]   -- every prime ell with lo <= ell < hi, ell = 1 mod 125.  "list": "ell R tries checksum" per ell,
//   checksum = sum over k in (Z/125)^x of W_k (as integers in [0, R)) mod 2^64 (for comparison with an independent program).
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
typedef unsigned __int128 u128;
#define NN 125
#define MM 625
#define TRIES 20
static inline uint64_t mulm(uint64_t a, uint64_t b, uint64_t m) { return (uint64_t)((u128)a * b % m); }
static uint64_t powm(uint64_t a, uint64_t e, uint64_t m) { uint64_t r = 1 % m; a %= m; while (e) { if (e & 1) r = mulm(r, a, m); a = mulm(a, a, m); e >>= 1; } return r; }
static uint64_t gcdu(uint64_t a, uint64_t b) { while (b) { uint64_t t = a % b; a = b; b = t; } return a; }

// Montgomery arithmetic modulo odd R < 2^63
static uint64_t MR, MRinv, MR2;   // MRinv = -R^{-1} mod 2^64, MR2 = 2^128 mod R
static inline uint64_t redc(u128 T) {
    uint64_t m = (uint64_t)T * MRinv;
    u128 t = (T + (u128)m * MR) >> 64;
    uint64_t r = (uint64_t)t;
    return r >= MR ? r - MR : r;
}
static inline uint64_t mmul(uint64_t a, uint64_t b) { return redc((u128)a * b); }
static void mont_setup(uint64_t R) {
    if (R >> 63) { fprintf(stderr, "R >= 2^63\n"); exit(2); }   // audit (k125b) B3: Montgomery needs R < 2^63
    MR = R; uint64_t inv = R;                  // Newton: inv = R^{-1} mod 2^64
    for (int i = 0; i < 6; i++) inv *= 2 - R * inv;
    MRinv = -inv;
    uint64_t r1 = (uint64_t)(((u128)1 << 64) % R); MR2 = mulm(r1, r1, R);
}
static inline uint64_t tomont(uint64_t a) { return mmul(a % MR, MR2); }
static inline uint64_t frommont(uint64_t a) { return redc(a); }
static uint64_t ONE;                       // 1 in Montgomery form
static uint64_t mpow(uint64_t a, uint64_t e) { uint64_t r = ONE; while (e) { if (e & 1) r = mmul(r, a); a = mmul(a, a); e >>= 1; } return r; }

static int pocklington(uint64_t R, uint64_t ell, uint64_t F) {
    if ((u128)F * F <= R) return 0;
    uint64_t qs[3] = {2, ell, 5}; int done[3] = {0, 0, 0};
    for (uint64_t a = 2; a < 200; a++) {
        if (powm(a, R - 1, R) != 1) return 0;
        for (int i = 0; i < 3; i++) if (!done[i]) {
            uint64_t x = powm(a, (R - 1) / qs[i], R);
            uint64_t d = gcdu((x + R - 1) % R, R);
            if (d == 1) done[i] = 1;
            else if (d != R) return 0;
        }
        if (done[0] && done[1] && done[2]) return 1;
    }
    return 0;
}

static int Delta[4];
static uint64_t ell_g, thpow[NN];          // thpow[e] = theta^e mod ell
// exponent DFT: out[k] = prod_j in[j]^{theta_N^{k j}}, theta_N = theta^{125/N}; stride s in the input; Montgomery form
static long nexp;
static void edft(const uint64_t *in, int s, int N, uint64_t *out, int coprime_only) {
    if (N == 1) { out[0] = in[0]; return; }
    int Nq = N / 5; uint64_t Y[5][25];
    for (int j0 = 0; j0 < 5; j0++) edft(in + j0 * s, 5 * s, Nq, Y[j0], 0);
    int step = NN / N;                      // theta_N^{e} = theta^{step*e}
    for (int k = 0; k < N; k++) {
        if (coprime_only && k % 5 == 0) { out[k] = 0; continue; }
        uint64_t w = Y[0][k % Nq];
        for (int j0 = 1; j0 < 5; j0++) {
            int e = (int)(((long)step * k * j0) % NN);
            uint64_t b = Y[j0][k % Nq];
            w = mmul(w, e == 0 ? b : mpow(b, thpow[e]));
            if (e) nexp++;
        }
        out[k] = w;
    }
}

// returns 1 if W_k != 1 for all k in (Z/125)^x; *cs = checksum
static int testR(uint64_t R, uint64_t ell, uint64_t *cs) {
    uint64_t z = 0;
    for (uint64_t x = 2; x < 100000; x++) { z = powm(x, (R - 1) / MM, R); if (powm(z, MM / 5, R) != 1) break; z = 0; }
    if (!z) return 0;
    mont_setup(R); ONE = tomont(1);
    static uint64_t zp[MM];
    zp[0] = ONE; uint64_t zm = tomont(z); for (int e = 1; e < MM; e++) zp[e] = mmul(zp[e - 1], zm);
    uint64_t D[NN + 1], E[NN + 1], v[NN], pre[NN + 2];
    int gj = 1;
    uint64_t oneR = ONE;
    for (int j = 0; j < NN; j++) {
        uint64_t d = ONE;
        for (int i = 0; i < 4; i++) { uint64_t t = zp[(long)gj * Delta[i] % MM]; uint64_t f = oneR >= t ? oneR - t : oneR + MR - t; d = mmul(d, f); }
        if (d == 0) return 0;
        D[j] = d; gj = gj * 6 % MM;
    }
    if (gj != 1) { fprintf(stderr, "6^125 != 1 mod 625\n"); exit(2); }
    D[NN] = D[0];
    uint64_t Ex = (R - 1) / ell;
    for (int j = 0; j <= NN; j++) E[j] = mpow(D[j], Ex);
    // batch inversion of E[0..NN-1]
    pre[0] = ONE; for (int j = 0; j < NN; j++) pre[j + 1] = mmul(pre[j], E[j]);
    uint64_t inv = mpow(pre[NN], R - 2);
    for (int j = NN - 1; j >= 0; j--) { uint64_t ij = mmul(inv, pre[j]); inv = mmul(inv, E[j]); v[j] = mmul(E[j + 1], ij); }
    uint64_t W[NN];
    edft(v, 1, NN, W, 1);
    uint64_t c = 0; int ok = 1;
    for (int k = 1; k < NN; k++) if (k % 5) { uint64_t x = frommont(W[k]); c += x; if (x == 1) ok = 0; }
    *cs = c;
    return ok;
}

int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "usage: luf3 lo hi [list]\n"); return 2; }
    char *e1, *e2; uint64_t lo = strtoull(argv[1], &e1, 10), hi = strtoull(argv[2], &e2, 10); int list = argc > 3;
    // audit (k125b) B2, B3: reject non-numeric arguments, empty ranges and ranges where R could reach 2^63
    if (*e1 || *e2 || lo >= hi || hi > 1000000000000ULL) { fprintf(stderr, "bad range (need integers lo < hi <= 1e12)\n"); return 2; }
    { int nd = 0; for (int a = 1; a < 5; a++) { int x = 1; for (int e = 0; e < 125; e++) x = x * a % MM; Delta[nd++] = x; }
      for (int i = 0; i < 4; i++) for (int k = 0; k < i; k++) if (Delta[i] == Delta[k]) { fprintf(stderr, "Delta\n"); return 2; }
      for (int i = 0; i < 4; i++) { long x = 1; for (int e = 0; e < 4; e++) x = x * Delta[i] % MM; if (x != 1) { fprintf(stderr, "Delta4\n"); return 2; } } }
    uint64_t sq = (uint64_t)sqrtl((long double)hi) + 2;
    char *small = calloc(sq + 1, 1); uint64_t *bp = malloc(sizeof(uint64_t) * (sq + 1)); long nbp = 0;
    for (uint64_t i = 2; i <= sq; i++) if (!small[i]) { bp[nbp++] = i; for (uint64_t j = i * i; j <= sq; j += i) small[j] = 1; }
    const uint64_t SEG = 1 << 22; char *seg = malloc(SEG);
    long nell = 0, nfail = 0, hist[TRIES + 2] = {0}; uint64_t csum = 0;
    for (uint64_t a = lo; a < hi; a += SEG) {
        uint64_t b = a + SEG < hi ? a + SEG : hi; memset(seg, 0, b - a);
        for (long i = 0; i < nbp; i++) { uint64_t q = bp[i]; if (q * q >= b) break;
            uint64_t s = (a + q - 1) / q * q; if (s < q * q) s = q * q; for (uint64_t x = s; x < b; x += q) seg[x - a] = 1; }
        uint64_t first = a + ((1 + 250 - a % 250) % 250);       // ell = 1 mod 250
        for (uint64_t ell = first; ell < b; ell += 250) {
            if (seg[ell - a] || ell < 2) continue;
            nell++; ell_g = ell;
            uint64_t theta = 0;
            for (uint64_t y = 2; y < ell; y++) { theta = powm(y, (ell - 1) / NN, ell); if (powm(theta, 25, ell) != 1) break; }
            thpow[0] = 1; for (int e = 1; e < NN; e++) thpow[e] = mulm(thpow[e - 1], theta, ell);
            if (mulm(thpow[NN - 1], theta, ell) != 1) { fprintf(stderr, "theta\n"); return 2; }
            uint64_t F = 2 * ell * (uint64_t)MM, R = F + 1, cs = 0; int used = 0, ok = 0;
            while (used < TRIES) {
                if (pocklington(R, ell, F)) { used++; if (testR(R, ell, &cs)) { ok = 1; break; } }
                R += F;
                if (R / F >= F) break;
            }
            if (ok) { hist[used]++; csum += R; if (list) printf("%llu %llu %d %llu\n", (unsigned long long)ell, (unsigned long long)R, used, (unsigned long long)cs); }
            else { nfail++; printf("FAIL %llu\n", (unsigned long long)ell); }
        }
    }
    printf("# luf3 n=3 [%llu, %llu): ell = 1 mod 125 checked %ld, FAIL %ld, checksum(sum R mod 2^64) %llu, exps %ld; tries:",
           (unsigned long long)lo, (unsigned long long)hi, nell, nfail, (unsigned long long)csum, nexp);
    for (int i = 1; i <= TRIES; i++) if (hist[i]) printf(" %d:%ld", i, hist[i]);
    printf("\n");
    return (nfail || nell == 0) ? 1 : 0;   // audit (k125b) B2: an empty run is not a pass
}
