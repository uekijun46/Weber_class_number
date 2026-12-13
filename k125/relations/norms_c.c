// Search helper (NOT rigorous; its output is checked by span_n.py): norms of small elements c + sum_t a_t eta_(i_t) of k_{p^n},
// computed modulo K primes l < 2^31 with known images R[k][i] of eta_i, and combined by the Chinese remainder theorem into the
// residue of the norm modulo prod l (as 32-bit limbs, little endian).  The caller takes the symmetric residue.
//   gcc -O3 -march=native -shared -fPIC -o norms_c.so norms_c.c
#include <stdint.h>
#include <string.h>
typedef unsigned __int128 u128;
static inline uint32_t mulmod(uint32_t a, uint32_t b, uint32_t l, uint64_t mu) {   // mu = floor(2^64 / l)
    uint64_t x = (uint64_t)a * b;
    uint64_t q = (uint64_t)(((u128)x * mu) >> 64);
    uint64_t r = x - q * l;
    while (r >= l) r -= l;
    return (uint32_t)r;
}
// supp: S x w, coef: P x w, cs: C values; inv[k] = (prod_{i<k} l_i)^(-1) mod l_k; Lk: K x NL limbs of prod_{i<k} l_i
// out: (S*P*C) x NL limbs
void norms(int N, int K, const uint32_t *l, const uint64_t *mu, const uint32_t *R, int S, int w, const int32_t *supp,
           int P, const int32_t *coef, int C, const int32_t *cs, const uint32_t *inv, int NL, const uint32_t *Lk,
           const uint32_t *Lkmod /* K x K: (prod_{i<j} l_i) mod l_k */, uint32_t *out) {
    uint32_t v[4096];
    uint32_t res[64 * 64];          // residues per (c, k)
    for (int s = 0; s < S; s++) {
        const int32_t *I = supp + (size_t)s * w;
        for (int pp = 0; pp < P; pp++) {
            const int32_t *a = coef + (size_t)pp * w;
            for (int k = 0; k < K; k++) {
                uint32_t lk = l[k]; const uint32_t *Rk = R + (size_t)k * N;
                for (int j = 0; j < N; j++) {
                    int64_t t = 0;
                    for (int u = 0; u < w; u++) { int idx = I[u] + j; if (idx >= N) idx -= N; t += (int64_t)a[u] * Rk[idx]; }
                    uint64_t x = (uint64_t)(t + (int64_t)64 * lk);          // |t| < 64 l for |a_u| <= 8 and w <= 8
                    uint64_t q = (uint64_t)(((u128)x * mu[k]) >> 64); uint64_t r = x - q * lk;
                    while (r >= lk) r -= lk;
                    v[j] = (uint32_t)r;
                }
                uint32_t ccs[64], pr[64][4];
                for (int c = 0; c < C; c++) { int64_t cc = cs[c] % (int64_t)lk; if (cc < 0) cc += lk; ccs[c] = (uint32_t)cc;
                    pr[c][0] = pr[c][1] = pr[c][2] = pr[c][3] = 1; }
                int j = 0;
                for (; j + 4 <= N; j += 4)                   // independent chains (latency)
                    for (int c = 0; c < C; c++)
                        for (int u = 0; u < 4; u++) { uint32_t x = v[j + u] + ccs[c]; if (x >= lk) x -= lk; pr[c][u] = mulmod(pr[c][u], x, lk, mu[k]); }
                for (; j < N; j++)
                    for (int c = 0; c < C; c++) { uint32_t x = v[j] + ccs[c]; if (x >= lk) x -= lk; pr[c][0] = mulmod(pr[c][0], x, lk, mu[k]); }
                for (int c = 0; c < C; c++)
                    res[c * K + k] = mulmod(mulmod(pr[c][0], pr[c][1], lk, mu[k]), mulmod(pr[c][2], pr[c][3], lk, mu[k]), lk, mu[k]);
            }
            for (int c = 0; c < C; c++) {
                // Garner: digits d_k with value = sum_k d_k * prod_{i<k} l_i
                uint32_t d[64];
                for (int k = 0; k < K; k++) {
                    uint32_t lk = l[k];
                    // value of sum_{i<k} d_i prod_{j<i} l_j modulo l_k
                    uint32_t acc = 0;
                    for (int i = 0; i < k; i++) { acc += mulmod(d[i] % lk, Lkmod[(size_t)k * K + i], lk, mu[k]); if (acc >= lk) acc -= lk; }
                    uint32_t r = res[c * K + k]; uint32_t diff = r >= acc ? r - acc : r + lk - acc;
                    d[k] = mulmod(diff, inv[k], lk, mu[k]);
                }
                uint64_t limb[80]; memset(limb, 0, sizeof(uint64_t) * NL);
                for (int k = 0; k < K; k++) {
                    const uint32_t *L = Lk + (size_t)k * NL; uint64_t carry = 0;
                    for (int t = 0; t < NL; t++) {
                        u128 x = (u128)L[t] * d[k] + limb[t] + carry;
                        limb[t] = (uint64_t)(x & 0xffffffffu); carry = (uint64_t)(x >> 32);
                    }
                }
                uint32_t *o = out + ((size_t)(s * P + pp) * C + c) * NL;
                for (int t = 0; t < NL; t++) o[t] = (uint32_t)limb[t];
            }
        }
    }
}
