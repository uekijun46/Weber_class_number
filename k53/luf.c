// Lemma U (lindiv/README.md, Section 2) for the first layer k_p, for the primes ell = 1 mod p (order f = 1), in C.
// Same test as first_layers/lu1.py (branch first-layers), written without discrete logarithms:
//   R = 1 mod 2*ell*p^2 prime (proved by Pocklington: R - 1 = t * 2*ell*p^2 with 2*ell*p^2 > sqrt(R)),
//   z in F_R of order p^2 (first x = 2, 3, ... with x^((R-1)/p^2) of order p^2, as lu1.py),
//   u_j = sigma^j(eta) mod r = prod_{delta in mu_{p-1}} (1 - z^{g^{j+1} delta}) / (1 - z^{g^j delta}),  g = 1 + p,
//   v_j = u_j^((R-1)/ell) = omega^{d_j}.
// Since ell = 1 mod p, Phi_p(X) = prod_{k=1}^{p-1} (X - theta^k) over F_ell (theta of order p), so
//   gcd(sum_j d_j X^j, Phi_p) = 1  <=>  sum_j d_j theta^{kj} != 0 mod ell for k = 1..p-1
//                                  <=>  W_k := prod_j v_j^{theta^{kj} mod ell} != 1 for k = 1..p-1   (v_j has order | ell).
// If this holds, ell does not divide h(k_p).  The R are tried in the order of lu1.py (t = 1, 2, ...), at most TRIES primes.
// Usage: ./luf p lo hi [list]   -- every prime ell with lo <= ell < hi, ell = 1 mod p; "list" prints "ell R tries" per ell.
// Output: counts, the primes ell for which no R passed (FAIL), a checksum (sum of R mod 2^64).  Exit code 1 if any FAIL.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
typedef unsigned __int128 u128;
static inline uint64_t mulm(uint64_t a, uint64_t b, uint64_t m) { return (uint64_t)((u128)a * b % m); }
static uint64_t powm(uint64_t a, uint64_t e, uint64_t m) { uint64_t r = 1 % m; a %= m; while (e) { if (e & 1) r = mulm(r, a, m); a = mulm(a, a, m); e >>= 1; } return r; }
static uint64_t gcdu(uint64_t a, uint64_t b) { while (b) { uint64_t t = a % b; a = b; b = t; } return a; }
#define TRIES 20
#define MAXP 128
static int p, m, g, Delta[MAXP];

// Pocklington: R - 1 = t * F, F = 2 * ell * p^2 with the prime factors 2, ell, p, and F^2 > R.  Returns 1 if R is proved prime,
// 0 if R is composite or not proved (then the caller moves on; this only costs a candidate).
static int pocklington(uint64_t R, uint64_t ell, uint64_t F) {
    if ((u128)F * F <= R) return 0;
    uint64_t qs[3] = {2, ell, (uint64_t)p}; int done[3] = {0, 0, 0};
    for (uint64_t a = 2; a < 200; a++) {
        if (powm(a, R - 1, R) != 1) return 0;           // composite
        for (int i = 0; i < 3; i++) if (!done[i]) {
            uint64_t x = powm(a, (R - 1) / qs[i], R);
            uint64_t d = gcdu((x + R - 1) % R, R);
            if (d == 1) done[i] = 1;
            else if (d != R) return 0;                    // nontrivial factor
        }
        if (done[0] && done[1] && done[2]) return 1;
    }
    return 0;
}

// the test for one prime R; returns 1 if W_k != 1 for all k = 1..p-1
static int testR(uint64_t R, uint64_t ell, const uint64_t *tk) {
    uint64_t z = 0;
    for (uint64_t x = 2; x < 1000; x++) { z = powm(x, (R - 1) / m, R); if (powm(z, m / p, R) != 1) break; z = 0; }
    if (!z) return 0;
    static uint64_t zp[MAXP * MAXP];
    zp[0] = 1; for (int e = 1; e < m; e++) zp[e] = mulm(zp[e - 1], z, R);
    uint64_t D[MAXP + 1] = {0}, Ex = (R - 1) / ell, E[MAXP + 1], v[MAXP];
    int gj = 1;
    for (int j = 0; j < p; j++) {           // D_j = prod_delta (1 - z^{g^j delta}); u_j = D_{j+1} / D_j, D_p = D_0
        uint64_t d = 1;
        for (int i = 0; i < p - 1; i++) d = mulm(d, (1 + R - zp[(long)gj * Delta[i] % m]) % R, R);
        if (d == 0) return 0;
        D[j] = d; gj = gj * g % m;
    }
    if (gj != 1) { fprintf(stderr, "g^p != 1 mod p^2\n"); exit(2); }
    D[p] = D[0];
    for (int j = 0; j <= p; j++) E[j] = powm(D[j], Ex, R);
    for (int j = 0; j < p; j++) v[j] = mulm(E[j + 1], powm(E[j], R - 2, R), R);
    for (int k = 1; k < p; k++) {            // W_k = prod_j v_j^{theta^{kj}} by Horner in the exponent
        uint64_t w = v[p - 1];
        for (int j = p - 2; j >= 0; j--) w = mulm(powm(w, tk[k], R), v[j], R);
        if (w == 1) return 0;
    }
    return 1;
}

int main(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "usage: luf p lo hi [list]\n"); return 2; }
    p = atoi(argv[1]); uint64_t lo = strtoull(argv[2], 0, 10), hi = strtoull(argv[3], 0, 10); int list = argc > 4;
    if (p < 3 || p >= MAXP) return 2;
    m = p * p; g = 1 + p;
    { int nd = 0; char seen[MAXP * MAXP] = {0};           // mu_{p-1} = {a^p mod p^2 : 0 < a < p}
      for (int a = 1; a < p; a++) { int x = 1; for (int e = 0; e < p; e++) x = x * a % m; if (!seen[x]) { seen[x] = 1; Delta[nd++] = x; } }
      if (nd != p - 1) { fprintf(stderr, "Delta\n"); return 2; } }
    // segmented sieve over [lo, hi)
    uint64_t sq = (uint64_t)sqrtl((long double)hi) + 2;
    char *small = calloc(sq + 1, 1); uint64_t *bp = malloc(sizeof(uint64_t) * (sq + 1)); long nbp = 0;
    for (uint64_t i = 2; i <= sq; i++) if (!small[i]) { bp[nbp++] = i; for (uint64_t j = i * i; j <= sq; j += i) small[j] = 1; }
    const uint64_t SEG = 1 << 22; char *seg = malloc(SEG);
    long nell = 0, nfail = 0, hist[TRIES + 2] = {0}; uint64_t csum = 0;
    for (uint64_t a = lo; a < hi; a += SEG) {
        uint64_t b = a + SEG < hi ? a + SEG : hi; memset(seg, 0, b - a);
        for (long i = 0; i < nbp; i++) { uint64_t q = bp[i]; if (q * q >= b) break;
            uint64_t s = (a + q - 1) / q * q; if (s < q * q) s = q * q; for (uint64_t x = s; x < b; x += q) seg[x - a] = 1; }
        for (uint64_t ell = a; ell < b; ell++) {
            if (seg[ell - a] || ell < 2 || ell % (2 * (uint64_t)p) != 1) continue;
            nell++;
            uint64_t theta = 0;
            for (uint64_t y = 2; y < ell; y++) { theta = powm(y, (ell - 1) / p, ell); if (theta != 1) break; }
            uint64_t tk[MAXP]; tk[0] = 1; for (int k = 1; k < p; k++) tk[k] = mulm(tk[k - 1], theta, ell);
            if (mulm(tk[p - 1], theta, ell) != 1) { fprintf(stderr, "theta\n"); return 2; }
            uint64_t F = 2 * ell * (uint64_t)m, R = F + 1; int used = 0, ok = 0;
            while (used < TRIES) {
                if (pocklington(R, ell, F)) { used++; if (testR(R, ell, tk)) { ok = 1; break; } }
                R += F;
                if (R / F >= F) break;
            }
            if (ok) { hist[used]++; csum += R; if (list) printf("%llu %llu %d\n", (unsigned long long)ell, (unsigned long long)R, used); }
            else { nfail++; printf("FAIL %llu\n", (unsigned long long)ell); }
        }
    }
    printf("# luf p=%d [%llu, %llu): ell = 1 mod %d checked %ld, FAIL %ld, checksum(sum R mod 2^64) %llu; tries:",
           p, (unsigned long long)lo, (unsigned long long)hi, p, nell, nfail, (unsigned long long)csum);
    for (int i = 1; i <= TRIES; i++) if (hist[i]) printf(" %d:%ld", i, hist[i]);
    printf("\n");
    return nfail ? 1 : 0;
}
