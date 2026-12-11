// k59s.c -- k53s.c (k59-feas version, with TLIMIT) plus two changes for k_59 (branch weekend/k59-plan; search only, NOT rigorous):
//   (a) the exact double-precision divisibility test without the 16-bit split is used for every prime q with
//       floor(q/2) * (1 + sum_k (l_k - 1)) < 2^53 (k53s.c: only q < 2^20 and K <= 8).  For K = 9 this covers q < ~9.3e5,
//       so stage 1 (q < B1 = 1e5) no longer takes the split path.  Results are unchanged (the test is exact in both paths).
//   (b) a second way to give the part: J = "S" and j0 = "i1,i2,...,i_(w-1)" (a combination of 1..N-1); the walk starts at that
//       combination and stops after `maxsupports` canonical supports (argument 13, required in this mode).  The starts and
//       counts of balanced parts come from kparts.c, so no part walks the combinations before its start.
// Original header of k53s.c:
// k53s.c -- fast relation search for k_p (first layer, N = p), search only (NOT rigorous; output is checked by span.py).
// Elements: c + sum_t a_t eta_(i_t), support I = {0 = i_0 < i_1 < ... < i_(w-1)} canonical under translation (as span_search_c.py),
// a_0 in 1..AMAX, a_t in {-AMAX..-1, 1..AMAX}, c in -CMAX..CMAX.
// Pipeline per support:
//   (1) norm modulo K aux primes l < 2^31 (Montgomery, AVX-512, lanes = elements), Garner -> mixed-radix digits d_k
//   (2) sign + approximate log2|N| from the digits; stage 1: divisibility by the factor-base primes q < B1 and N mod 53^4
//       (vectorised over elements); early abort if log2|N| - (found smooth bits) > T1
//   (3) stage 2 (survivors): exact |N| as limbs, divisibility by all factor-base primes q < Ycut (vectorised over q), exact
//       division; candidate if cofactor m < LP^NLP.  Candidates are written as text; k53post.py does the final classification.
// K is chosen with the AM-GM bound |N| <= (Tr(alpha^2)/p)^(p/2), Tr(alpha^2)/p = c^2 + p sum a^2 - (sum a)^2, so the symmetric
// residue modulo prod l is the exact norm (for p = 53, Tr(eta_a eta_b) = M delta_ab - p; checked in gram.py).
//   gcc -O3 -march=native -o k53s k53s.c -lm
//   ./k53s PARAMS w J j0 Ycut LP NLP AMAX CMAX B1 T1 OUT [maxsupports]
//   ./k59s PARAMS w S i1,...,i_(w-1) Ycut LP NLP AMAX CMAX B1 T1 OUT nsupports
#include <immintrin.h>
#ifndef __AVX512F__
#include "avx512_emul.h"   /* no AVX-512: portable emulation (same results, slower) */
#endif
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
#include <time.h>
#include "cofac.h"
#define MAXK 16
#define MAXN 64
#define NLMAX (MAXK + 2)
static int p, N, M, NAUX, NFB, K, NL;
static uint64_t exact_lim;   /* 1 + sum_k (l_k - 1) */
static uint32_t lk[32], Rk[32][MAXN];
static uint32_t *fb;
static double now(void) { struct timespec t; clock_gettime(CLOCK_MONOTONIC, &t); return t.tv_sec + 1e-9 * t.tv_nsec; }
static uint64_t powmod(uint64_t a, uint64_t e, uint64_t m) { uint64_t r = 1 % m; a %= m; while (e) { if (e & 1) r = (u128)r * a % m; a = (u128)a * a % m; e >>= 1; } return r; }
// Montgomery constants
static uint32_t linv[MAXK], C53[MAXK], gK[MAXK][MAXK], ginvM[MAXK], hdig[MAXK];
static double Ld[MAXK];
static uint32_t Llimb[MAXK][NLMAX], Mclimb[NLMAX];
static inline __m512i mm(__m512i a, __m512i b, __m512i l, __m512i li) {
    __m512i T = _mm512_mul_epu32(a, b);
    __m512i m = _mm512_mul_epu32(T, li);
    __m512i U = _mm512_mul_epu32(m, l);
    __m512i t = _mm512_srli_epi64(_mm512_add_epi64(T, U), 32);
    return _mm512_min_epu64(t, _mm512_sub_epi64(t, l));
}
// factor-base tables: for prime q: Lq[k] = (prod_{i<k} l_i) mod q, adj = (q - Mc mod q) mod q
typedef struct { int n, npad, nsmall; uint32_t *L; /* K x npad */ int64_t *q; uint64_t *adj; double *qinv; double *lg;
                 double *Ls, *Lh, *As, *qd; /* symmetric residues as doubles: Ls[k][i] = L_k mod q, Lh[k][i] = 2^16 L_k mod q, As = adj */ } FBT;
static void fbt_build(FBT *T, const uint32_t *qs, int n) {
    T->n = n; T->npad = (n + 7) / 8 * 8; int np = T->npad;
    T->L = aligned_alloc(64, sizeof(uint32_t) * K * np + 64); T->q = aligned_alloc(64, 8 * np + 64); T->adj = aligned_alloc(64, 8 * np + 64);
    T->qinv = aligned_alloc(64, 8 * np + 64); T->lg = aligned_alloc(64, 8 * np + 64);
    for (int i = 0; i < np; i++) {
        uint64_t q = i < n ? qs[i] : 4294967291ull;   // padding lanes are masked out anyway
        uint64_t P = 1;
        for (int k = 0; k < K; k++) { T->L[(size_t)k * np + i] = (uint32_t)P; P = P * (lk[k] % q) % q; }
        T->q[i] = q; T->adj[i] = (q - P) % q; T->qinv[i] = 1.0 / (double)q; T->lg[i] = log2((double)q);
    }
    T->Ls = aligned_alloc(64, 8 * K * np + 64); T->Lh = aligned_alloc(64, 8 * K * np + 64); T->As = aligned_alloc(64, 8 * np + 64); T->qd = aligned_alloc(64, 8 * np + 64);
#define SYM(v, q) ((double)((int64_t)(v) > (int64_t)(q) / 2 ? (int64_t)(v) - (int64_t)(q) : (int64_t)(v)))
    T->nsmall = 0;
    for (int i = 0; i < np; i++) {
        uint64_t q = T->q[i]; if (i < n && (u128)(q / 2) * exact_lim < ((u128)1 << 53)) T->nsmall = i + 1;   // (a)
        for (int k = 0; k < K; k++) { uint64_t v = T->L[(size_t)k * np + i]; T->Ls[(size_t)k * np + i] = SYM(v, q); T->Lh[(size_t)k * np + i] = SYM((v << 16) % q, q); }
        T->As[i] = SYM(T->adj[i], q); T->qd[i] = (double)q;
    }
}
// x is an exact integer (|x| < 2^53) held in a double; returns the lanes with q | x
static inline __mmask8 divmask_d(__m512d x, __m512d q, __m512d qinv) {
    __m512d t = _mm512_roundscale_pd(_mm512_mul_pd(x, qinv), _MM_FROUND_TO_NEAREST_INT | _MM_FROUND_NO_EXC);
    return _mm512_cmp_pd_mask(_mm512_fnmadd_pd(t, q, x), _mm512_setzero_pd(), _CMP_EQ_OQ);
}
static inline __mmask8 divmask(__m512i x, __m512i q, __m512d qinv) {
    __m512d t = _mm512_roundscale_pd(_mm512_mul_pd(_mm512_cvtepu64_pd(x), qinv), _MM_FROUND_TO_NEG_INF | _MM_FROUND_NO_EXC);
    __m512i r = _mm512_sub_epi64(x, _mm512_mullo_epi64(_mm512_cvtpd_epi64(t), q));
    return _mm512_cmpeq_epi64_mask(r, _mm512_setzero_si512()) | _mm512_cmpeq_epi64_mask(r, q) | _mm512_cmpeq_epi64_mask(r, _mm512_sub_epi64(_mm512_setzero_si512(), q));
}
static inline __m512i modq(__m512i x, __m512i q, __m512d qinv) {   // exact x mod q in [0, q)
    __m512d t = _mm512_roundscale_pd(_mm512_mul_pd(_mm512_cvtepu64_pd(x), qinv), _MM_FROUND_TO_NEG_INF | _MM_FROUND_NO_EXC);
    __m512i r = _mm512_sub_epi64(x, _mm512_mullo_epi64(_mm512_cvtpd_epi64(t), q));
    r = _mm512_mask_add_epi64(r, _mm512_cmplt_epi64_mask(r, _mm512_setzero_si512()), r, q);
    r = _mm512_mask_sub_epi64(r, _mm512_cmpge_epi64_mask(r, q), r, q);
    r = _mm512_mask_sub_epi64(r, _mm512_cmpge_epi64_mask(r, q), r, q);
    return r;
}
// multi-limb helpers (32-bit limbs, little endian, length NL)
static uint32_t ldivsmall(uint32_t *a, uint32_t d, uint32_t *out) {   // out = a / d, returns remainder
    uint64_t r = 0;
    for (int t = NL - 1; t >= 0; t--) { uint64_t x = (r << 32) | a[t]; out[t] = (uint32_t)(x / d); r = x % d; }
    return (uint32_t)r;
}
static int lbits(const uint32_t *a) { for (int t = NL - 1; t >= 0; t--) if (a[t]) return 32 * t + 64 - __builtin_clzll((uint64_t)a[t]) - 32; return 0; }
static void u128str(u128 x, char *s) { char b[64]; int n = 0; do { b[n++] = '0' + (int)(x % 10); x /= 10; } while (x); for (int i = 0; i < n; i++) s[i] = b[n - 1 - i]; s[n] = 0; }

int main(int argc, char **argv) {
    if (argc < 13) { fprintf(stderr, "usage: k53s PARAMS w J j0 Ycut LP NLP AMAX CMAX B1 T1 OUT [maxsupports]\n"); return 1; }
    FILE *f = fopen(argv[1], "r");
    if (fscanf(f, "%d %d %d %d %d", &p, &N, &M, &NAUX, &NFB) != 5) return 1;
    for (int k = 0; k < NAUX; k++) { if (fscanf(f, "%u", &lk[k]) != 1) return 1; for (int i = 0; i < N; i++) if (fscanf(f, "%u", &Rk[k][i]) != 1) return 1; }
    fb = malloc(4 * NFB); for (int i = 0; i < NFB; i++) if (fscanf(f, "%u", &fb[i]) != 1) return 1;
    fclose(f);
    int w = atoi(argv[2]), J = atoi(argv[3]), j0 = atoi(argv[4]); double Ycut = atof(argv[5]), LP = atof(argv[6]); int NLP = atoi(argv[7]);
    int AMAX = atoi(argv[8]), CMAX = atoi(argv[9]); double B1 = atof(argv[10]), T1 = atof(argv[11]); const char *outfn = argv[12];
    long maxsup = argc > 13 ? atol(argv[13]) : -1;
    int startmode = (strcmp(argv[3], "S") == 0); int start[32];
    if (startmode) {
        J = 1; j0 = 0; int t = 0; char *q = argv[4];
        while (*q && t < 32) { start[t++] = (int)strtol(q, &q, 10); if (*q == ',') q++; }
        if (t != w - 1 || maxsup < 0) { fprintf(stderr, "start mode: need w-1 = %d entries and maxsupports\n", w - 1); return 1; }
        for (int u = 0; u < t; u++) if (start[u] < 1 + u || start[u] > N - (w - 1) + u || (u && start[u] <= start[u - 1])) { fprintf(stderr, "bad start combination\n"); return 1; }
    }
    // K from the AM-GM bound
    double bnd = (N / 2.0) * log2((double)CMAX * CMAX + (double)p * w * AMAX * AMAX) + 2;
    double s = 0; K = 0; while (s <= bnd) s += log2((double)lk[K++]);
    if (K > MAXK) { fprintf(stderr, "K too large\n"); return 1; }
    // exactness of the double-precision divisibility test: K terms of size < 2^31 * 2^19 need K <= 8 (else the split path)
    NL = K + 1;
    { uint64_t sl = 1; for (int k = 0; k < K; k++) sl += lk[k] - 1; exact_lim = sl; }
    // constants
    for (int k = 0; k < K; k++) {
        uint32_t l = lk[k], x = 1; for (int i = 0; i < 5; i++) x *= 2 - l * x;   // l^{-1} mod 2^32
        linv[k] = (uint32_t)(0u - x);
        uint64_t R1 = (1ull << 32) % l; C53[k] = (uint32_t)powmod(R1, N, l);
        uint64_t P = 1; for (int i = 0; i < k; i++) { gK[k][i] = (uint32_t)((u128)P * R1 % l); P = P * (lk[i] % l) % l; }   // (prod_{j<i} l_j) R mod l_k
        ginvM[k] = (uint32_t)((u128)powmod(P, l - 2, l) * R1 % l);
        hdig[k] = k == 0 ? (l + 1) / 2 : (l - 1) / 2;
        Ld[k] = 1; for (int i = 0; i < k; i++) Ld[k] *= (double)lk[i];
        memset(Llimb[k], 0, sizeof(Llimb[k])); Llimb[k][0] = 1;
        for (int i = 0; i < k; i++) { uint64_t c = 0; for (int t = 0; t < NL; t++) { uint64_t y = (uint64_t)Llimb[k][t] * lk[i] + c; Llimb[k][t] = (uint32_t)y; c = y >> 32; } }
    }
    { memcpy(Mclimb, Llimb[K - 1], sizeof(Mclimb)); uint64_t c = 0; for (int t = 0; t < NL; t++) { uint64_t y = (uint64_t)Mclimb[t] * lk[K - 1] + c; Mclimb[t] = (uint32_t)y; c = y >> 32; } }
    u128 LPN = 1; for (int i = 0; i < NLP; i++) LPN *= (u128)(uint64_t)LP;
    int n1 = 0, n2 = 0; while (n1 < NFB && fb[n1] < B1) n1++; while (n2 < NFB && fb[n2] < Ycut) n2++;
    FBT T1t, T2t; fbt_build(&T1t, fb, n1); fbt_build(&T2t, fb, n2);
    uint64_t Q53 = (uint64_t)p * p * p * p; uint64_t L53[MAXK], adj53; { uint64_t P = 1; for (int k = 0; k < K; k++) { L53[k] = P; P = P * (lk[k] % Q53) % Q53; } adj53 = (Q53 - P) % Q53; }
    double lg53 = log2((double)p);
    // coefficient patterns
    int nv = 2 * AMAX; int vals[16]; { int t = 0; for (int v = -AMAX; v <= AMAX; v++) if (v) vals[t++] = v; }
    long nsg = AMAX; for (int t = 1; t < w; t++) nsg *= nv;
    int C = 2 * CMAX + 1; long nsgp = (nsg + 7) / 8 * 8; long E = nsgp * C;
    uint64_t *acc = aligned_alloc(64, 8 * E * K + 64), *D = aligned_alloc(64, 8 * E * K + 64);
    uint32_t *S = aligned_alloc(64, 4 * nsgp + 64), *S2 = aligned_alloc(64, 4 * nsgp + 64);
    double *lgN = aligned_alloc(64, 8 * E + 64), *sb = aligned_alloc(64, 8 * E + 64); uint64_t *r53 = aligned_alloc(64, 8 * E + 64);
    uint8_t *neg = malloc(E);
    FILE *out = fopen(outfn, "w");
    if (startmode) fprintf(out, "# k59s start %s nsupports %ld\n", argv[4], maxsup);
    fprintf(out, "# k53s p=%d w=%d J=%d j0=%d Ycut=%g LP=%g NLP=%d AMAX=%d CMAX=%d B1=%g T1=%g K=%d\n", p, w, J, j0, Ycut, LP, NLP, AMAX, CMAX, B1, T1, K);
    fprintf(out, "# k59s unsplit test: stage 1 %d of %d primes, stage 2 %d of %d primes\n", T1t.nsmall, T1t.n, T2t.nsmall, T2t.n);
    double tN = 0, tS1 = 0, tS2 = 0, t0 = now();
    long nel = 0, nsurv = 0, ncand = 0, nsupp = 0, ngiveup = 0, nrel[8] = {0}; double tCof = 0;
    long RHOCAP = getenv("RHOCAP") ? atol(getenv("RHOCAP")) : 1 << 13;
    double tlim = getenv("TLIMIT") ? atof(getenv("TLIMIT")) : 0; int stopped = 0;
    int I[32]; int comb[32]; for (int t = 0; t < w - 1; t++) comb[t] = startmode ? start[t] : t + 1;
    long tcount = 0;
    while (1) {
        int sel = (tcount % J == j0);
        if (sel) {
            I[0] = 0; for (int t = 1; t < w; t++) I[t] = comb[t - 1];
            int canon = 1;
            for (int a = 1; a < w && canon; a++) {
                int Tt[32]; for (int t = 0; t < w; t++) Tt[t] = (I[t] - I[a] + N) % N;
                for (int x = 1; x < w; x++) { int y = Tt[x], z = x - 1; while (z >= 0 && Tt[z] > y) { Tt[z + 1] = Tt[z]; z--; } Tt[z + 1] = y; }
                for (int t = 0; t < w; t++) { if (Tt[t] < I[t]) { canon = 0; break; } if (Tt[t] > I[t]) break; }
            }
            if (canon) {
                if (maxsup >= 0 && nsupp >= maxsup) break;
                if (tlim > 0 && now() - t0 > tlim) { stopped = 1; break; }   // k59: wall-time limit (env TLIMIT seconds)
                nsupp++;
                double ta = now();
                // (1) norms modulo the aux primes
                for (int k = 0; k < K; k++) {
                    uint32_t l = lk[k]; __m512i vl = _mm512_set1_epi64(l), vli = _mm512_set1_epi64(linv[k]);
                    uint64_t *A = acc + (size_t)k * E;
                    for (int j = 0; j < N; j++) {
                        // S[sidx] = sum_t a_t R[I_t + j], sidx digits: a_0 index fastest, then v_1, ..., v_(w-1)
                        uint32_t u0 = Rk[k][(I[0] + j) % N]; long cnt = AMAX;
                        for (int a = 0; a < AMAX; a++) S[a] = (uint32_t)((uint64_t)u0 * (a + 1) % l);
                        for (int t = 1; t < w; t++) {
                            uint32_t ut = Rk[k][(I[t] + j) % N];
                            for (int v = 0; v < nv; v++) {
                                int64_t av = vals[v]; uint32_t add = (uint32_t)(((av % (int64_t)l + l) % l) * (uint64_t)ut % l);
                                uint32_t *dst = (t & 1 ? S2 : S) + v * cnt, *src = (t & 1 ? S : S2);
                                for (long i = 0; i < cnt; i++) { uint32_t x = src[i] + add; dst[i] = x >= l ? x - l : x; }
                            }
                            cnt *= nv;
                        }
                        uint32_t *Sf = ((w - 1) & 1) ? S2 : S;
                        for (long i = nsg; i < nsgp; i++) Sf[i] = 1;   // padding lanes
                        for (int ci = 0; ci < C; ci++) {
                            int64_t cv = ci - CMAX; uint32_t cm = (uint32_t)((cv % (int64_t)l + l) % l);
                            __m512i vc = _mm512_set1_epi64(cm);
                            for (long b = 0; b < nsgp; b += 8) {
                                __m512i x = _mm512_add_epi64(_mm512_cvtepu32_epi64(_mm256_loadu_si256((const __m256i *)(Sf + b))), vc);
                                x = _mm512_min_epu64(x, _mm512_sub_epi64(x, vl));
                                uint64_t *ap = A + ci * nsgp + b;
                                if (j == 0) _mm512_store_si512(ap, x);
                                else _mm512_store_si512(ap, mm(_mm512_load_si512(ap), x, vl, vli));
                            }
                        }
                    }
                    __m512i c53 = _mm512_set1_epi64(C53[k]);
                    for (long e = 0; e < E; e += 8) _mm512_store_si512(A + e, mm(_mm512_load_si512(A + e), c53, vl, vli));
                }
                // Garner
                for (long e = 0; e < E; e += 8) {
                    __m512i d[MAXK];
                    d[0] = _mm512_load_si512(acc + e);
                    for (int k = 1; k < K; k++) {
                        __m512i vl = _mm512_set1_epi64(lk[k]), vli = _mm512_set1_epi64(linv[k]), sacc = _mm512_setzero_si512();
                        for (int i = 0; i < k; i++) {
                            __m512i y = mm(d[i], _mm512_set1_epi64(gK[k][i]), vl, vli);
                            sacc = _mm512_add_epi64(sacc, y); sacc = _mm512_min_epu64(sacc, _mm512_sub_epi64(sacc, vl));
                        }
                        __m512i r = _mm512_load_si512(acc + (size_t)k * E + e);
                        __m512i diff = _mm512_sub_epi64(_mm512_add_epi64(r, vl), sacc); diff = _mm512_min_epu64(diff, _mm512_sub_epi64(diff, vl));
                        d[k] = mm(diff, _mm512_set1_epi64(ginvM[k]), vl, vli);
                    }
                    for (int k = 0; k < K; k++) _mm512_store_si512(D + (size_t)k * E + e, d[k]);
                }
                double tb = now(); tN += tb - ta;
                // (2) sign, size, stage 1
                for (long e = 0; e < E; e += 8) {
                    __m512i d[MAXK]; for (int k = 0; k < K; k++) d[k] = _mm512_load_si512(D + (size_t)k * E + e);
                    // sign: value >= (Mc+1)/2 lexicographically on digits from the top
                    __mmask8 ng = 0, undecided = 0xff;
                    for (int k = K - 1; k >= 0 && undecided; k--) {
                        __m512i h = _mm512_set1_epi64(hdig[k]);
                        ng |= undecided & _mm512_cmpgt_epu64_mask(d[k], h);
                        undecided &= _mm512_cmpeq_epu64_mask(d[k], h);
                    }
                    ng |= undecided;   // all digits equal: value = (Mc+1)/2, negative branch
                    __m512d v = _mm512_set1_pd(0);
                    for (int k = 0; k < K; k++) {
                        __m512i dk = _mm512_mask_sub_epi64(d[k], ng, _mm512_set1_epi64(lk[k] - 1), d[k]);
                        v = _mm512_fmadd_pd(_mm512_cvtepu64_pd(dk), _mm512_set1_pd(Ld[k]), v);
                    }
                    v = _mm512_mask_add_pd(v, ng, v, _mm512_set1_pd(1));
                    __m512d ex = _mm512_getexp_pd(v), mt = _mm512_getmant_pd(v, _MM_MANT_NORM_1_2, _MM_MANT_SIGN_zero);
                    __m512d lg = _mm512_add_pd(ex, _mm512_sub_pd(mt, _mm512_set1_pd(1)));   // log2 within 0.09
                    _mm512_store_pd(lgN + e, lg);
                    __m512d sm = _mm512_set1_pd(0);
                    __m512d dd[MAXK], ddh[MAXK], ddl[MAXK];
                    for (int k = 0; k < K; k++) { dd[k] = _mm512_cvtepu64_pd(d[k]); ddh[k] = _mm512_cvtepu64_pd(_mm512_srli_epi64(d[k], 16));
                                                  ddl[k] = _mm512_cvtepu64_pd(_mm512_and_si512(d[k], _mm512_set1_epi64(0xffff))); }
                    __m512d ngd = _mm512_mask_blend_pd(ng, _mm512_setzero_pd(), _mm512_set1_pd(1));
                    for (int i = 0; i < n1; i++) {
                        __m512d x = _mm512_mul_pd(ngd, _mm512_set1_pd(T1t.As[i]));
                        if (i < T1t.nsmall) for (int k = 0; k < K; k++) x = _mm512_fmadd_pd(dd[k], _mm512_set1_pd(T1t.Ls[(size_t)k * T1t.npad + i]), x);
                        else for (int k = 0; k < K; k++) {
                            x = _mm512_fmadd_pd(ddh[k], _mm512_set1_pd(T1t.Lh[(size_t)k * T1t.npad + i]), x);
                            x = _mm512_fmadd_pd(ddl[k], _mm512_set1_pd(T1t.Ls[(size_t)k * T1t.npad + i]), x); }
                        __mmask8 dm = divmask_d(x, _mm512_set1_pd(T1t.qd[i]), _mm512_set1_pd(T1t.qinv[i]));
                        sm = _mm512_mask_add_pd(sm, dm, sm, _mm512_set1_pd(T1t.lg[i]));
                    }
                    _mm512_store_pd(sb + e, sm);
                    {
                        __m512i x = _mm512_mask_blend_epi64(ng, _mm512_setzero_si512(), _mm512_set1_epi64(adj53));
                        for (int k = 0; k < K; k++) x = _mm512_add_epi64(x, _mm512_mul_epu32(d[k], _mm512_set1_epi64(L53[k])));
                        _mm512_store_si512(r53 + e, modq(x, _mm512_set1_epi64(Q53), _mm512_set1_pd(1.0 / (double)Q53)));
                    }
                    for (int u = 0; u < 8; u++) neg[e + u] = (ng >> u) & 1;
                }
                double tc = now(); tS1 += tc - tb;
                // abort test and stage 2
                for (int ci = 0; ci < C; ci++) for (long sidx = 0; sidx < nsg; sidx++) {
                    long e = ci * nsgp + sidx; nel++;
                    if (lgN[e] < 0.5) continue;   // |N| = 1
                    int v53 = 0; uint64_t r = r53[e];
                    if (r == 0) v53 = 4; else while (r % p == 0) { r /= p; v53++; }
                    double rem = lgN[e] - sb[e] - v53 * lg53;
                    if (v53 < 4 && rem > T1) continue;
                    nsurv++;
                    // exact |N|
                    uint32_t lim[NLMAX]; memset(lim, 0, sizeof(lim));
                    for (int k = 0; k < K; k++) {
                        uint64_t dk = D[(size_t)k * E + e], c = 0;
                        for (int t = 0; t < NL; t++) { uint64_t y = (uint64_t)Llimb[k][t] * dk + lim[t] + c; lim[t] = (uint32_t)y; c = y >> 32; }
                    }
                    if (neg[e]) { int64_t br = 0; for (int t = 0; t < NL; t++) { int64_t y = (int64_t)Mclimb[t] - lim[t] - br; br = y < 0; lim[t] = (uint32_t)(y + (br ? (1ll << 32) : 0)); } }
                    uint32_t Nabs[NLMAX]; memcpy(Nabs, lim, sizeof(lim));
                    uint32_t tmp[NLMAX];
                    while (1) { uint32_t rr = ldivsmall(lim, p, tmp); if (rr) break; memcpy(lim, tmp, sizeof(tmp)); }
                    // divisibility by the factor base, vectorised over q
                    int nsplit = 0;
                    __m512d dbc[MAXK], dbh[MAXK], dbl[MAXK];
                    for (int k = 0; k < K; k++) { uint64_t dk = D[(size_t)k * E + e]; dbc[k] = _mm512_set1_pd((double)dk); dbh[k] = _mm512_set1_pd((double)(dk >> 16)); dbl[k] = _mm512_set1_pd((double)(dk & 0xffff)); }
                    __m512d ngd = _mm512_set1_pd(neg[e] ? 1.0 : 0.0);
                    for (int i = 0; i < T2t.npad; i += 8) {
                        __m512d x = _mm512_mul_pd(ngd, _mm512_load_pd(T2t.As + i));
                        if (i + 8 <= T2t.nsmall) {
                            for (int k = 0; k < K; k++) x = _mm512_fmadd_pd(dbc[k], _mm512_load_pd(T2t.Ls + (size_t)k * T2t.npad + i), x);
                        } else {
                            for (int k = 0; k < K; k++) { x = _mm512_fmadd_pd(dbh[k], _mm512_load_pd(T2t.Lh + (size_t)k * T2t.npad + i), x);
                                                          x = _mm512_fmadd_pd(dbl[k], _mm512_load_pd(T2t.Ls + (size_t)k * T2t.npad + i), x); }
                        }
                        __mmask8 dm = divmask_d(x, _mm512_load_pd(T2t.qd + i), _mm512_load_pd(T2t.qinv + i));
                        if (i + 8 > T2t.n) dm &= (__mmask8)((1u << (T2t.n - i)) - 1);
                        while (dm) {
                            int u = __builtin_ctz(dm); dm &= dm - 1; uint32_t q = (uint32_t)T2t.q[i + u];
                            uint32_t rr = ldivsmall(lim, q, tmp); if (rr) continue;   // (guards against a false hit)
                            nsplit++; memcpy(lim, tmp, sizeof(tmp));
                            while (1) { rr = ldivsmall(lim, q, tmp); if (rr) break; memcpy(lim, tmp, sizeof(tmp)); }
                        }
                    }
                    int bits = lbits(lim);
                    if (bits > 127) continue;
                    u128 m = 0; for (int t = 3; t >= 0; t--) m = (m << 32) | lim[t];
                    if (m >= LPN) continue;
                    if (m == 1 && nsplit == 0) continue;   // no split prime at all
                    ncand++;
                    u128 lps[8]; double tq = now(); int nl = cof_split(m, Ycut, (u128)(uint64_t)LP, NLP, lps, 0, RHOCAP); tCof += now() - tq;
                    if (nl == -2) ngiveup++;
                    if (nl < 0) continue;
                    nrel[nl]++;
                    // write: c | i:a ... | hex |N| | m
                    char buf[4096]; int o = 0;
                    o += sprintf(buf + o, "%d |", ci - CMAX);
                    long rest = sidx; int a0 = (int)(rest % AMAX) + 1; rest /= AMAX;
                    o += sprintf(buf + o, " %d:%d", I[0], a0);
                    for (int t = 1; t < w; t++) { o += sprintf(buf + o, " %d:%d", I[t], vals[rest % nv]); rest /= nv; }
                    o += sprintf(buf + o, " | ");
                    int top = NL - 1; while (top > 0 && !Nabs[top]) top--;
                    o += sprintf(buf + o, "%x", Nabs[top]); for (int t = top - 1; t >= 0; t--) o += sprintf(buf + o, "%08x", Nabs[t]);
                    char ms[64]; u128str(m, ms); o += sprintf(buf + o, " | %s |", ms);
                    for (int i = 0; i < nl; i++) { u128str(lps[i], ms); o += sprintf(buf + o, " %s", ms); }
                    o += sprintf(buf + o, "\n");
                    fputs(buf, out);
                }
                tS2 += now() - tc;
            }
        }
        // next combination of w-1 elements of 1..N-1
        tcount++;
        int t = w - 2; while (t >= 0 && comb[t] == N - (w - 1) + t) t--;
        if (t < 0) break;
        comb[t]++; for (int u = t + 1; u < w - 1; u++) comb[u] = comb[u - 1] + 1;
    }
    double tt = now() - t0;
    fprintf(out, "# done%s elements %ld supports %ld survivors %ld candidates %ld time %.2f norms %.2f stage1 %.2f stage2 %.2f cofactor %.2f rels %ld %ld %ld %ld giveup %ld\n", stopped ? " (stopped by TLIMIT)" : "", nel, nsupp, nsurv, ncand, tt, tN, tS1, tS2, tCof, nrel[0], nrel[1], nrel[2], nrel[3], ngiveup);
    fclose(out);
    printf("k53s w=%d part %d/%d: elements %ld (supports %ld), survivors %ld (%.3g), candidates %ld, relations %ld (LP 0/1/2/3: %ld %ld %ld %ld), rho give-ups %ld; %.1fs = %.3f us/elt (norms %.3f, stage1 %.3f, stage2 %.3f incl. cofactor %.3f us/elt)\n",
           w, j0, J, nel, nsupp, nsurv, (double)nsurv / nel, ncand, nrel[0] + nrel[1] + nrel[2] + nrel[3], nrel[0], nrel[1], nrel[2], nrel[3], ngiveup, tt, 1e6 * tt / nel, 1e6 * tN / nel, 1e6 * tS1 / nel, 1e6 * tS2 / nel, 1e6 * tCof / nel);
    return 0;
}
