// k125s.c -- fast relation search for the layer k_{p^n} (written for k_{5^3}: N = 125, M = 625).  Search only (NOT rigorous):
// every relation it writes is re-checked later (k125post.py, then span_export_n.py / span_n.py with exact arithmetic).
// Port of k53/k53s.c (first layer) to n > 1.  Same element set and acceptance rule as relations/span_search_c.py for (p, n):
//   alpha = c + sum_t a_t eta_(i_t), support I = {0 = i_0 < i_1 < ... < i_(w-1)} canonical under translation (one support per
//   Galois orbit), a_0 in 1..AMAX, a_t in {-AMAX..-1, 1..AMAX}, c in -CMAX..CMAX.
//   Kept iff |N(alpha)| = p^a * (split primes q < Ycut) * (non-split primes of the list `ns`) * m, m = 1 or a product of at most
//   NLP distinct split primes < LP; and |N| != 1; and, if m = 1, at least one split prime q < Ycut divides N.
//   (split: q^(p-1) = 1 mod M.  ns: as span_search_c.py, q < NSB with q < 1000 or q^(p-1) = 1 mod p^2; prep125.py writes it.)
// Pipeline per support (as k53s.c):
//   (1) norm modulo K aux primes l = 1 mod M, l < 2^31 (Montgomery, AVX-512 lanes = elements), Garner -> mixed-radix digits d_k.
//       Fast path for AMAX = 1, w >= 4: lane u <-> signs of a_1..a_3, so A_j (one vector) + Bc_j (a broadcast) is the conjugate
//       sigma^j(alpha) mod l, multiplied into 8 independent accumulators; generic path (any AMAX, w) as in k53s.c.
//   (2) sign and approximate log2|N| from the digits; stage 1: divisibility by the split primes q < B1 (exact double test: one
//       FMA per aux prime with centred digits d_k - floor(l_k/2) while (K 2^30 + 2)(q-1)/2 < 2^53, i.e. q < 1.5e6 for K = 11,
//       otherwise 16-bit halves of the digits, two FMAs) and N mod p^VE (v_p up to VE = 12); early abort if
//       log2|N| - (bits of the primes found) - v_p log2 p > T1 (not when v_p >= VE)
//   (3) stage 2 (survivors): exact |N| as 32-bit limbs; p removed; divisibility by all split q < Ycut and the ns primes,
//       vectorised over q on the binary digits of the remaining number (base 2^DB, exact in double precision); exact division;
//       cofactor m < LP^NLP with m^(p-1) = 1 mod M; m split by Miller-Rabin + Brent rho into distinct split primes < LP.
// K from the AM-GM bound |N| <= (Tr(alpha^2)/N)^(N/2) with Tr(alpha^2)/N = c^2 + p sum a^2 - sum_{r mod p^(n-1)} S_r^2
//   <= CMAX^2 + p w AMAX^2  (trace form Tr(eta_a eta_b) = p^n (p-1) [a=b] - p^n [a=b mod p^(n-1), a!=b]; gram125.py), so the
//   symmetric residue modulo prod l is the exact norm.
// Supports (argument PART):
//   rank:J:j  part j of J of the canonical supports by rank (see "partition" below; each part enumerates only its own supports)
//   rr:J:j    round robin over combinations(range(1,N), w-1) exactly as span_search_c.py J:j (walks all combinations)
//   file:PATH supports from a file, one per line "0 i_1 ... i_(w-1)" (e.g. gen_supports.py = span_search_c.py --rand)
// Partition (rank mode): a canonical support <-> its gap sequence g = (g_1..g_w), g_t = i_t - i_(t-1) (i_w = N), sum g = N,
//   g lexicographically <= all its rotations (this is exactly span_search_c.py's canonical(), since lexicographic order of
//   the support equals that of its gap sequence).  Necessary: g_1 = min g.  The candidate set
//   C_w = {g : g_t >= g_1 for all t, sum g = N} is ordered lexicographically and counted exactly (compositions with a lower
//   bound: #{x_1..x_k >= lo, sum = S} = binom(S - k lo + k - 1, k - 1)); part j gets the ranks [jT/J, (j+1)T/J), unranks its
//   first candidate and steps through its own candidates; non-canonical candidates (a rotation starting at another minimal
//   gap is smaller) are skipped.
//   gcc -O3 -march=native -o k125s k125s.c -lm          (AVX2 + FMA machines: same command, uses avx512_emul.h)
//   ./k125s PARAMS w PART Ycut LP NLP AMAX CMAX B1 T1 OUT [maxsupports]
// Environment: RHOCAP (default 8192) rho iterations for a cofactor that needs >= 3 large primes; RHOCAP2 (default 16 RHOCAP)
//   for a cofactor m < LP^2 (two large primes); MFB (default LP^NLP): composite cofactors m >= max(MFB, LP^2) are dropped without
//   factoring (production: 1e28; they cost most of the rho time and rarely give a relation, see NOTES.md);
//   K125S_LIST=1: only print the supports of the part (no norms), for checking the partition; K125S_LIST=2: only count them.
// Checks/diagnostics (environment): K125S_DUMP=1 prints every surviving element with its signed norm (normcheck.py);
//   K125S_S1CHECK=1 recomputes the stage-1 data of every element from the exact norm and counts mismatches; K125S_HIST=1
//   histogram of the stage-1 remainder; K125S_CANDLOG=FILE logs every cofactor; K125S_GENERIC=1 disables the fast norm path.
// Times are CPU times of the process (the machine used for the measurements is shared).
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
#define MAXW 16
#define NLMAX (MAXK + 2)
static int p, nlay, N, M, NAUX, NFB, NNS, K, NL; static double YMAXP;
static uint32_t lk[32], *Rk[32];
static uint32_t *fb, *nsq, *nsf;
static double now(void) { struct timespec t; clock_gettime(CLOCK_PROCESS_CPUTIME_ID, &t);   // CPU time (the machine is shared)
    return t.tv_sec + 1e-9 * t.tv_nsec; }
static uint64_t powmod(uint64_t a, uint64_t e, uint64_t m) { uint64_t r = 1 % m; a %= m; while (e) { if (e & 1) r = (u128)r * a % m; a = (u128)a * a % m; e >>= 1; } return r; }
static void die(const char *s) { fprintf(stderr, "k125s: %s\n", s); exit(2); }
static uint32_t linv[MAXK], CR[MAXK], gK[MAXK][MAXK], ginvM[MAXK], hdig[MAXK];
static double Ld[MAXK];
static uint32_t Llimb[MAXK][NLMAX], Mclimb[NLMAX];
static inline __m512i mm(__m512i a, __m512i b, __m512i l, __m512i li) {
    __m512i T = _mm512_mul_epu32(a, b);
    __m512i m = _mm512_mul_epu32(T, li);
    __m512i U = _mm512_mul_epu32(m, l);
    __m512i t = _mm512_srli_epi64(_mm512_add_epi64(T, U), 32);
    return _mm512_min_epu64(t, _mm512_sub_epi64(t, l));
}
// prime tables.  For prime q: L[k] = (prod_{i<k} l_i) mod q, adj = (q - Mc mod q) mod q; doubles: symmetric residues
// Ls = L_k mod q, Lh = 2^16 L_k mod q, As = adj.  split[i] = 1 for split primes; lg[i] = credited bits (f log2 q).
typedef struct { int n, npad, nsmall; uint32_t *L; int64_t *q; uint64_t *adj; double *qinv; double *lg; uint8_t *split;
                 double *Ls, *Lh, *As, *qd, *Off; } FBT;
static void fbt_build(FBT *T, const uint32_t *qs, const uint8_t *spl, const double *lgw, int n) {
    T->n = n; T->npad = (n + 31) / 32 * 32; int np = T->npad;
    T->L = aligned_alloc(64, sizeof(uint32_t) * K * np + 64); T->q = aligned_alloc(64, 8 * np + 64); T->adj = aligned_alloc(64, 8 * np + 64);
    T->qinv = aligned_alloc(64, 8 * np + 64); T->lg = aligned_alloc(64, 8 * np + 64); T->split = malloc(np + 8);
    for (int i = 0; i < np; i++) {
        uint64_t q = i < n ? qs[i] : 4294967291ull;   // padding lanes are masked out anyway
        uint64_t P = 1;
        for (int k = 0; k < K; k++) { T->L[(size_t)k * np + i] = (uint32_t)P; P = P * (lk[k] % q) % q; }
        T->q[i] = q; T->adj[i] = (q - P) % q; T->qinv[i] = 1.0 / (double)q; T->lg[i] = i < n ? lgw[i] : 0; T->split[i] = i < n ? spl[i] : 0;
    }
    T->Ls = aligned_alloc(64, 8 * K * np + 64); T->Lh = aligned_alloc(64, 8 * K * np + 64); T->As = aligned_alloc(64, 8 * np + 64); T->qd = aligned_alloc(64, 8 * np + 64);
#define SYM(v, q) ((double)((int64_t)(v) > (int64_t)(q) / 2 ? (int64_t)(v) - (int64_t)(q) : (int64_t)(v)))
    // small primes: one FMA per aux prime with centred digits d_k - h_k (h_k = floor(l_k/2), |d_k - h_k| <= 2^30) and the
    // constant Off = sum_k h_k L_k mod q: exact if (K 2^30 + 2) (q - 1)/2 < 2^53
    T->nsmall = 0; T->Off = aligned_alloc(64, 8 * np + 64);
    for (int i = 0; i < np; i++) {
        uint64_t q = T->q[i]; if (i < n && (K * 1073741824.0 + 2) * ((double)q - 1) / 2 < 9007199254740992.0) T->nsmall = i + 1;
        { uint64_t o = 0; for (int k = 0; k < K; k++) o = (o + (uint64_t)(lk[k] / 2) % q * T->L[(size_t)k * np + i]) % q; T->Off[i] = SYM(o, q); }
        for (int k = 0; k < K; k++) { uint64_t v = T->L[(size_t)k * np + i]; T->Ls[(size_t)k * np + i] = SYM(v, q); T->Lh[(size_t)k * np + i] = SYM((v << 16) % q, q); }
        T->As[i] = SYM(T->adj[i], q); T->qd[i] = (double)q;
    }
}
// x is an exact integer (|x| < 2^53) held in a double; returns the lanes with q | x
static inline __mmask8 divmask_d(__m512d x, __m512d q, __m512d qinv) {
    __m512d t = _mm512_roundscale_pd(_mm512_mul_pd(x, qinv), _MM_FROUND_TO_NEAREST_INT | _MM_FROUND_NO_EXC);
    return _mm512_cmp_pd_mask(_mm512_fnmadd_pd(t, q, x), _mm512_setzero_pd(), _CMP_EQ_OQ);
}
static inline __m512i modq(__m512i x, __m512i q, __m512d qinv) {   // exact x mod q in [0, q) for x < 2^64, q < 2^32
    __m512d t = _mm512_roundscale_pd(_mm512_mul_pd(_mm512_cvtepu64_pd(x), qinv), _MM_FROUND_TO_NEG_INF | _MM_FROUND_NO_EXC);
    __m512i r = _mm512_sub_epi64(x, _mm512_mullo_epi64(_mm512_cvtpd_epi64(t), q));
    r = _mm512_mask_add_epi64(r, _mm512_cmplt_epi64_mask(r, _mm512_setzero_si512()), r, q);
    r = _mm512_mask_sub_epi64(r, _mm512_cmpge_epi64_mask(r, q), r, q);
    r = _mm512_mask_sub_epi64(r, _mm512_cmpge_epi64_mask(r, q), r, q);
    return r;
}
// multi-limb helpers (32-bit limbs, little endian, length NL)
static uint32_t ldivsmall(const uint32_t *a, uint32_t d, uint32_t *out) {   // out = a / d, returns remainder
    uint64_t r = 0;
    for (int t = NL - 1; t >= 0; t--) { uint64_t x = (r << 32) | a[t]; out[t] = (uint32_t)(x / d); r = x % d; }
    return (uint32_t)r;
}
static uint64_t getbits(const uint32_t *a, int off, int nb) {   // bits off .. off+nb-1 of a (a[NL] must be readable, = 0)
    int w0 = off >> 5, sh = off & 31; uint64_t v = ((uint64_t)a[w0 + 1] << 32 | a[w0]) >> sh; return v & ((1ull << nb) - 1); }
static int lbits(const uint32_t *a) { for (int t = NL - 1; t >= 0; t--) if (a[t]) return 32 * t + 32 - __builtin_clz(a[t]); return 0; }
static void u128str(u128 x, char *s) { char b[64]; int n = 0; do { b[n++] = '0' + (int)(x % 10); x /= 10; } while (x); for (int i = 0; i < n; i++) s[i] = b[n - 1 - i]; s[n] = 0; }
static int is_split(u128 q) { return q != (u128)p && powmod((uint64_t)(q % M), p - 1, M) == 1; }
static int u128_split_mod(u128 m) { return powmod((uint64_t)(m % (u128)M), p - 1, M) == 1; }
// split m (no prime factor in the tables) into at most nlp distinct primes < LP; returns count, -1 (not of that form) or
// -2 (rho gave up).  Unlike cofac.h's cof_split there is no "m < Y^2 => prime" shortcut: non-split primes outside the ns list
// can remain in m.  A number accepted as prime is < LP < 3.3e24, where the 13-base Miller-Rabin test is deterministic.
static long RHOCAP2;   // rho iterations for a cofactor that can be a product of 2 large primes (m < LP^2)
static int cof_split2(u128 m, u128 LP, int nlp, u128 *out, int cnt, long cap) {
    if (m == 1) return cnt;
    if (is_prime_u128(m)) {
        if (m >= LP || cnt >= nlp) return -1;
        for (int i = 0; i < cnt; i++) if (out[i] == m) return -1;
        out[cnt] = m; return cnt + 1;
    }
    if (cnt + 2 > nlp) return -1;
    if (!(m & 1)) return -1;
    long cp = (double)m < (double)LP * (double)LP ? RHOCAP2 : cap;
    u128 f = (m >> 63) ? rho128(m, cp, 1) : rho64((uint64_t)m, cp);
    if (!f) return -2;
    int c = cof_split2(f, LP, nlp, out, cnt, cap);
    if (c < 0) return c;
    return cof_split2(m / f, LP, nlp, out, c, cap);
}
// ---- supports ----
static u128 binom(int n, int r) { if (r < 0 || n < r) return 0; u128 x = 1; for (int i = 1; i <= r; i++) x = x * (u128)(n - r + i) / (u128)i; return x; }
static u128 ncomp(int k, int S, int lo) {   // #{(x_1..x_k): x_i >= lo, sum = S}
    if (k == 0) return S == 0; if (S < k * lo) return 0; return binom(S - k * lo + k - 1, k - 1); }
static int canon_gaps(const int *g, int w) {   // g <= all its rotations (lexicographically)
    for (int s = 1; s < w; s++) {
        if (g[s] < g[0]) return 0;
        if (g[s] != g[0]) continue;
        for (int t = 0; t < w; t++) { int r = g[(s + t) % w]; if (r < g[t]) return 0; if (r > g[t]) break; }
    }
    return 1;
}
static int canon_I(const int *I, int w) { int g[MAXW]; for (int t = 0; t < w; t++) g[t] = (t + 1 < w ? I[t + 1] : N) - I[t]; return canon_gaps(g, w); }
typedef struct { int mode, w, J, j0; FILE *f; int comb[MAXW]; long tcount; int done; int g[MAXW]; u128 left; long ncand, nnoncanon; } SUPP;
static void supp_init(SUPP *S, const char *part, int w) {
    memset(S, 0, sizeof(*S)); S->w = w;
    if (!strncmp(part, "file:", 5)) { S->mode = 2; S->f = fopen(part + 5, "r"); if (!S->f) die("cannot open support file"); return; }
    if (!strncmp(part, "rr:", 3)) { S->mode = 1; if (sscanf(part + 3, "%d:%d", &S->J, &S->j0) != 2) die("bad PART"); for (int t = 0; t < w - 1; t++) S->comb[t] = t + 1; return; }
    if (strncmp(part, "rank:", 5) || sscanf(part + 5, "%d:%d", &S->J, &S->j0) != 2) die("bad PART (rank:J:j, rr:J:j or file:PATH)");
    if (S->J < 1 || S->j0 < 0 || S->j0 >= S->J) die("bad J:j");
    S->mode = 0;
    u128 T = 0; for (int g1 = 1; g1 * w <= N; g1++) T += ncomp(w - 1, N - g1, g1);
    u128 lo = T * (u128)S->j0 / (u128)S->J, hi = T * (u128)(S->j0 + 1) / (u128)S->J; S->left = hi - lo;
    if (!S->left) { S->done = 1; return; }
    u128 r = lo; int g1 = 1;
    for (;; g1++) { u128 c = ncomp(w - 1, N - g1, g1); if (r < c) break; r -= c; }
    S->g[0] = g1; int Ssum = N - g1;
    for (int t = 1; t < w - 1; t++) for (int x = g1;; x++) { u128 c = ncomp(w - 1 - t, Ssum - x, g1); if (r < c) { S->g[t] = x; Ssum -= x; break; } r -= c; }
    S->g[w - 1] = Ssum;
}
static int supp_next(SUPP *S, int *I) {
    int w = S->w;
    if (S->mode == 2) {
        char line[1024];
        while (fgets(line, sizeof line, S->f)) {
            char *s = line; int t = 0, v, o;
            while (t < w && sscanf(s, "%d%n", &v, &o) == 1) { I[t++] = v; s += o; }
            if (t == 0) continue; if (t != w) die("support file: wrong weight");
            if (!canon_I(I, w)) S->nnoncanon++;
            return 1;
        }
        return 0;
    }
    if (S->mode == 1) {
        while (1) {
            int t;
            if (S->done) return 0;
            int sel = (S->tcount % S->J == S->j0), ok = 0;
            if (sel) { I[0] = 0; for (t = 1; t < w; t++) I[t] = S->comb[t - 1]; ok = canon_I(I, w); }
            S->tcount++;
            t = w - 2; while (t >= 0 && S->comb[t] == N - (w - 1) + t) t--;
            if (t < 0) S->done = 1; else { S->comb[t]++; for (int u = t + 1; u < w - 1; u++) S->comb[u] = S->comb[u - 1] + 1; }
            if (ok) return 1;
        }
    }
    while (!S->done) {
        int ok = canon_gaps(S->g, w); S->ncand++;
        if (ok) { I[0] = 0; for (int t = 1; t < w; t++) I[t] = I[t - 1] + S->g[t - 1]; }
        // advance to the next candidate (lexicographic, g_t >= g_1, sum N)
        S->left--;
        if (!S->left) S->done = 1;
        else {
            int g0 = S->g[0], t, rest = S->g[w - 1], adv = 0;
            for (t = w - 2; t >= 1; t--) {
                if (rest - 1 >= (w - 1 - t) * g0) { S->g[t]++; for (int u = t + 1; u < w - 1; u++) S->g[u] = g0; S->g[w - 1] = rest - 1 - (w - 2 - t) * g0; adv = 1; break; }
                rest += S->g[t];
            }
            if (!adv) { g0++; if (g0 * w > N) S->done = 1; else { S->g[0] = g0; for (int u = 1; u < w - 1; u++) S->g[u] = g0; S->g[w - 1] = N - (w - 1) * g0; } }
        }
        if (ok) return 1;
    }
    return 0;
}

int main(int argc, char **argv) {
    if (argc < 12) { fprintf(stderr, "usage: k125s PARAMS w PART Ycut LP NLP AMAX CMAX B1 T1 OUT [maxsupports]\n"); return 1; }
    FILE *f = fopen(argv[1], "r"); if (!f) die("cannot open PARAMS");
    if (fscanf(f, "%d %d %d %d %d %d %d %lf", &p, &nlay, &N, &M, &NAUX, &NFB, &NNS, &YMAXP) != 8) die("PARAMS header");
    if (NAUX > 32) die("too many aux primes");
    for (int k = 0; k < NAUX; k++) { Rk[k] = malloc(4 * N); if (fscanf(f, "%u", &lk[k]) != 1) die("PARAMS"); for (int i = 0; i < N; i++) if (fscanf(f, "%u", &Rk[k][i]) != 1) die("PARAMS"); }
    fb = malloc(4 * NFB + 4); for (int i = 0; i < NFB; i++) if (fscanf(f, "%u", &fb[i]) != 1) die("PARAMS fb");
    nsq = malloc(4 * NNS + 4); nsf = malloc(4 * NNS + 4); for (int i = 0; i < NNS; i++) if (fscanf(f, "%u %u", &nsq[i], &nsf[i]) != 2) die("PARAMS ns");
    fclose(f);
    int w = atoi(argv[2]); const char *part = argv[3]; double Ycut = atof(argv[4]), LP = atof(argv[5]); int NLP = atoi(argv[6]);
    int AMAX = atoi(argv[7]), CMAX = atoi(argv[8]); double B1 = atof(argv[9]), T1 = atof(argv[10]); const char *outfn = argv[11];
    long maxsup = argc > 12 ? atol(argv[12]) : -1;
    if (w < 2 || w > MAXW) die("w out of range");
    if (AMAX < 1 || AMAX > 8 || CMAX < 0 || NLP < 0 || NLP > 7) die("bad AMAX/CMAX/NLP");
    if (Ycut > YMAXP) die("Ycut above the factor-base bound of PARAMS");
    SUPP SP; supp_init(&SP, part, w);
    if (getenv("K125S_LIST") && atoi(getenv("K125S_LIST"))) {
        int I[MAXW]; long n = 0;
        int prt = atoi(getenv("K125S_LIST")) == 1;
        while (supp_next(&SP, I)) { if (maxsup >= 0 && n >= maxsup) break; n++; if (!prt) continue; n--; for (int t = 0; t < w; t++) printf(t ? " %d" : "%d", I[t]); printf("\n"); n++; }
        fprintf(stderr, "supports %ld candidates %ld non-canonical(file) %ld\n", n, SP.ncand, SP.nnoncanon); return 0;
    }
    // K from the AM-GM bound (natural log2 of the bound + 2 bits of margin for the symmetric residue)
    double bnd = (N / 2.0) * log2((double)CMAX * CMAX + (double)p * w * AMAX * AMAX) + 2;
    double s = 0; K = 0; while (s <= bnd) { if (K >= NAUX || K >= MAXK) die("K too large (more aux primes needed)"); s += log2((double)lk[K++]); }
    NL = K + 1;
    // exactness of the double-precision divisibility tests: (2K+1) terms of size < 2^15 q (split path) must stay < 2^52
    if ((2.0 * K + 1) * 32768.0 * Ycut >= 4503599627370496.0) die("Ycut too large for the exact double test");
    for (int k = 0; k < K; k++) if (lk[k] >= (1u << 31) || (lk[k] - 1) % M) die("aux prime not < 2^31 or not 1 mod M");
    for (int k = 0; k < K; k++) {
        uint32_t l = lk[k], x = 1; for (int i = 0; i < 5; i++) x *= 2 - l * x;   // l^{-1} mod 2^32
        linv[k] = (uint32_t)(0u - x);
        uint64_t R1 = (1ull << 32) % l; CR[k] = (uint32_t)powmod(R1, N, l);
        uint64_t P = 1; for (int i = 0; i < k; i++) { gK[k][i] = (uint32_t)((u128)P * R1 % l); P = P * (lk[i] % l) % l; }
        ginvM[k] = (uint32_t)((u128)powmod(P, l - 2, l) * R1 % l);
        hdig[k] = k == 0 ? (l + 1) / 2 : (l - 1) / 2;
        Ld[k] = 1; for (int i = 0; i < k; i++) Ld[k] *= (double)lk[i];
        memset(Llimb[k], 0, sizeof(Llimb[k])); Llimb[k][0] = 1;
        for (int i = 0; i < k; i++) { uint64_t c = 0; for (int t = 0; t < NL; t++) { uint64_t y = (uint64_t)Llimb[k][t] * lk[i] + c; Llimb[k][t] = (uint32_t)y; c = y >> 32; } }
    }
    { memcpy(Mclimb, Llimb[K - 1], sizeof(Mclimb)); uint64_t c = 0; for (int t = 0; t < NL; t++) { uint64_t y = (uint64_t)Mclimb[t] * lk[K - 1] + c; Mclimb[t] = (uint32_t)y; c = y >> 32; } }
    u128 LPN = 1; for (int i = 0; i < NLP; i++) { if ((double)LPN * LP > 1.6e38) die("LP^NLP too large"); LPN *= (u128)(uint64_t)LP; }
    // prime tables: merged sorted list of factor-base primes (< Ycut) and ns primes, stage 1 = those < B1
    int nall = 0; uint32_t *qa = malloc(4 * (NFB + NNS + 8)); uint8_t *sa = malloc(NFB + NNS + 8); double *la = malloc(8 * (NFB + NNS + 8));
    { int i = 0, j = 0;
      while (1) {
          int fi = i < NFB && fb[i] < Ycut, fj = j < NNS;
          if (!fi && !fj) break;
          if (fi && (!fj || fb[i] < nsq[j])) { qa[nall] = fb[i]; sa[nall] = 1; la[nall] = log2((double)fb[i]); nall++; i++; }
          else { qa[nall] = nsq[j]; sa[nall] = 0; la[nall] = nsf[j] * log2((double)nsq[j]); nall++; j++; }
      } }
    // stage 1: split primes < B1 only (a non-split prime r divides a norm only as r^f, f >= 5: too rare to be worth testing early)
    int n1 = 0; while (n1 < NFB && fb[n1] < B1 && fb[n1] < Ycut) n1++;
    uint8_t *ones = malloc(n1 + 8); double *l1 = malloc(8 * (n1 + 8)); for (int i = 0; i < n1; i++) { ones[i] = 1; l1[i] = log2((double)fb[i]); }
    FBT T1t, T2t; fbt_build(&T1t, fb, ones, l1, n1); fbt_build(&T2t, qa, sa, la, nall);
    int nfb2 = 0; for (int i = 0; i < nall; i++) nfb2 += sa[i];
    // stage 2 works on binary digits: X = sum_t X_t 2^(DB t), 0 <= X_t < 2^DB, and q | X iff q | sum_t X_t (2^(DB t) mod q)_sym,
    // an exact integer in double precision if ND (2^DB - 1) (qmax - 1)/2 < 2^53 (ND = number of digits of the largest |N|)
    int DB = 30, ND; double qmax = 2; for (int i = 0; i < nall; i++) if (qa[i] > qmax) qmax = qa[i];
    while (1) { ND = (32 * NL + DB - 1) / DB; if ((double)ND * (ldexp(1, DB) - 1) * floor((qmax - 1) / 2) < 9007199254740992.0 && ND <= 64) break; if (--DB < 8) die("no digit size"); }
    double *Dg = aligned_alloc(64, 8 * (size_t)ND * T2t.npad + 64);
    for (int t = 0; t < ND; t++) for (int i = 0; i < T2t.npad; i++) { uint64_t q = T2t.q[i]; Dg[(size_t)t * T2t.npad + i] = SYM(powmod(2, (uint64_t)DB * t, q), q); }
    // N mod p^VE: x = adj + sum_k d_k L_k with d_k < 2^31, L_k < Q: (K + 1) 2^31 Q < 2^64; Q < 2^32
    uint64_t Q5 = p; int VE = 1; while ((u128)Q5 * p * (u128)(K + 1) * (1ull << 31) < ((u128)1 << 64) && Q5 * p < (1ull << 32)) { Q5 *= p; VE++; }
    uint64_t L5[MAXK], adj5; { uint64_t P = 1; for (int k = 0; k < K; k++) { L5[k] = P; P = P * (lk[k] % Q5) % Q5; } adj5 = (Q5 - P) % Q5; }
    double lgp = log2((double)p);
    // coefficient patterns
    int nv = 2 * AMAX; int vals[16]; { int t = 0; for (int v = -AMAX; v <= AMAX; v++) if (v) vals[t++] = v; }
    long nsg = AMAX; for (int t = 1; t < w; t++) nsg *= nv;
    int C = 2 * CMAX + 1; long nsgp = (nsg + 7) / 8 * 8; long E = nsgp * C;
    uint64_t *acc = aligned_alloc(64, 8 * E * K + 64), *D = aligned_alloc(64, 8 * E * K + 64);
    uint32_t *S = aligned_alloc(64, 4 * nsgp + 64), *S2 = aligned_alloc(64, 4 * nsgp + 64);
    double *lgN = aligned_alloc(64, 8 * E + 64), *sb = aligned_alloc(64, 8 * E + 64); uint64_t *r5 = aligned_alloc(64, 8 * E + 64);
    uint8_t *neg = malloc(E);
    int FAST = AMAX == 1 && w >= 4 && !(getenv("K125S_GENERIC") && atoi(getenv("K125S_GENERIC"))); int H = 1 << (w >= 4 ? w - 4 : 0); int NVP = (C * H + 7) / 8 * 8;
    uint64_t *Av = aligned_alloc(64, 8 * 8 * N + 64), *Bc = aligned_alloc(64, 8 * (size_t)NVP * N + 64);
    FILE *out = fopen(outfn, "w"); if (!out) die("cannot open OUT");
    fprintf(out, "# k125s p=%d n=%d w=%d part=%s Ycut=%g LP=%g NLP=%d AMAX=%d CMAX=%d B1=%g T1=%g K=%d fb=%d ns=%d stage1=%d VE=%d DB=%d\n",
            p, nlay, w, part, Ycut, LP, NLP, AMAX, CMAX, B1, T1, K, nfb2, nall - nfb2, n1, VE, DB);
    double tN = 0, tS1 = 0, tS2 = 0, t0 = now();
    long nel = 0, nsurv = 0, ncand = 0, nsupp = 0, ngiveup = 0, nrel[8] = {0}; double tCof = 0;
    long RHOCAP = getenv("RHOCAP") ? atol(getenv("RHOCAP")) : 1 << 13;
    RHOCAP2 = getenv("RHOCAP2") ? atol(getenv("RHOCAP2")) : 16 * RHOCAP;
    u128 MFB = LPN; long nmfb = 0;
    if (getenv("MFB")) { double x = atof(getenv("MFB")); if (x < (double)LPN) MFB = (u128)x; }
    long *hist = getenv("K125S_HIST") ? calloc(64, sizeof(long)) : NULL;   // histogram of the stage-1 remainder (10-bit bins)
    FILE *candlog = getenv("K125S_CANDLOG") ? fopen(getenv("K125S_CANDLOG"), "w") : NULL;   // every cofactor: m, result, microseconds
    int s1check = getenv("K125S_S1CHECK") && atoi(getenv("K125S_S1CHECK")); long ns1 = 0, ns1bad = 0, ns1hit = 0, ns1v = 0;
    int dump = getenv("K125S_DUMP") && atoi(getenv("K125S_DUMP"));
    int I[MAXW];
    while (1) {
        if (maxsup >= 0 && nsupp >= maxsup) break;
        if (!supp_next(&SP, I)) break;
        nsupp++;
        double ta = now();
        // (1) norms modulo the aux primes
        if (FAST) {
            // fast path (AMAX = 1, w >= 4): lane u of a vector <-> signs of a_1..a_3 (bit t-1 of u set: a_t = +1), vector
            // index vec = ci*H + h <-> c and the signs of a_4..a_(w-1) (bits of h); the same element order as the generic path.
            // A[j] (8 lanes) = sum_{t<4} a_t R[I_t + j], Bc[j][vec] = sum_{t>=4} a_t R[I_t + j] + c, both mod l; the product over
            // j of A[j] + Bc[j][vec] is accumulated in 8 independent registers (latency of the Montgomery chain).
            for (int k = 0; k < K; k++) {
                uint32_t l = lk[k]; __m512i vl = _mm512_set1_epi64(l), vli = _mm512_set1_epi64(linv[k]);
                const uint32_t *R = Rk[k];
                uint32_t cmv[64]; for (int ci = 0; ci < C; ci++) { int64_t cv = ci - CMAX; cmv[ci] = (uint32_t)((cv % (int64_t)l + l) % l); }
                for (int j = 0; j < N; j++) {
                    uint32_t r[MAXW]; for (int t = 0; t < w; t++) { int ix = I[t] + j; if (ix >= N) ix -= N; r[t] = R[ix]; }
                    __m512i av = _mm512_set1_epi64(r[0]);
                    for (int t = 1; t <= 3; t++) {
                        __m512i x = _mm512_mask_blend_epi64((__mmask8)(t == 1 ? 0xAA : t == 2 ? 0xCC : 0xF0), _mm512_set1_epi64(l - r[t]), _mm512_set1_epi64(r[t]));
                        av = _mm512_add_epi64(av, x); av = _mm512_min_epu64(av, _mm512_sub_epi64(av, vl));
                    }
                    _mm512_store_si512(Av + 8 * j, av);
                    uint32_t B[1 << (MAXW - 4)]; uint64_t b0 = 0;
                    for (int t = 4; t < w; t++) b0 += l - r[t];
                    B[0] = (uint32_t)(b0 % l);
                    for (int t = 4; t < w; t++) {
                        int hb = 1 << (t - 4); uint32_t tr = 2 * r[t] >= l ? 2 * r[t] - l : 2 * r[t];
                        for (int h = 0; h < hb; h++) { uint32_t x = B[h] + tr; B[h + hb] = x >= l ? x - l : x; }
                    }
                    uint64_t *bc = Bc + (size_t)j * NVP;
                    for (int ci = 0; ci < C; ci++) for (int h = 0; h < H; h++) { uint32_t x = B[h] + cmv[ci]; bc[ci * H + h] = x >= l ? x - l : x; }
                    for (int vv = C * H; vv < NVP; vv++) bc[vv] = 1;
                }
                uint64_t *A = acc + (size_t)k * E; __m512i cr = _mm512_set1_epi64(CR[k]);
                for (int g0 = 0; g0 < NVP; g0 += 8) {
                    __m512i s0, s1, s2, s3, s4, s5, s6, s7, a0 = _mm512_load_si512(Av);
#define FST(g) { __m512i x = _mm512_add_epi64(a0, _mm512_set1_epi64(Bc[g0 + g])); s##g = _mm512_min_epu64(x, _mm512_sub_epi64(x, vl)); }
                    FST(0) FST(1) FST(2) FST(3) FST(4) FST(5) FST(6) FST(7)
                    for (int j = 1; j < N; j++) {
                        __m512i aj = _mm512_load_si512(Av + 8 * j); const uint64_t *bc = Bc + (size_t)j * NVP + g0;
#define STP(g) { __m512i x = _mm512_add_epi64(aj, _mm512_set1_epi64(bc[g])); s##g = mm(s##g, x, vl, vli); }   /* x < 2l: s x < 2 l^2 < 2^63, result < l */
                        STP(0) STP(1) STP(2) STP(3) STP(4) STP(5) STP(6) STP(7)
                    }
#define FIN(g) if (g0 + g < C * H) _mm512_store_si512(A + 8 * (g0 + g), mm(s##g, cr, vl, vli));
                    FIN(0) FIN(1) FIN(2) FIN(3) FIN(4) FIN(5) FIN(6) FIN(7)
                }
            }
        } else
            for (int k = 0; k < K; k++) {
                uint32_t l = lk[k]; __m512i vl = _mm512_set1_epi64(l), vli = _mm512_set1_epi64(linv[k]);
                uint64_t *A = acc + (size_t)k * E; const uint32_t *R = Rk[k];
                for (int j = 0; j < N; j++) {
                    // S[sidx] = sum_t a_t R[I_t + j], sidx digits: a_0 index fastest, then v_1, ..., v_(w-1)
                    int ix = I[0] + j; if (ix >= N) ix -= N;
                    uint32_t u0 = R[ix]; long cnt = AMAX;
                    for (int a = 0; a < AMAX; a++) S[a] = (uint32_t)((uint64_t)u0 * (a + 1) % l);
                    for (int t = 1; t < w; t++) {
                        ix = I[t] + j; if (ix >= N) ix -= N;
                        uint32_t ut = R[ix];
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
                __m512i cr = _mm512_set1_epi64(CR[k]);
                for (long e = 0; e < E; e += 8) _mm512_store_si512(A + e, mm(_mm512_load_si512(A + e), cr, vl, vli));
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
            __mmask8 ng = 0, undecided = 0xff;
            for (int k = K - 1; k >= 0 && undecided; k--) {
                __m512i h = _mm512_set1_epi64(hdig[k]);
                ng |= undecided & _mm512_cmpgt_epu64_mask(d[k], h);
                undecided &= _mm512_cmpeq_epu64_mask(d[k], h);
            }
            ng |= undecided;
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
            for (int k = 0; k < K; k++) { dd[k] = _mm512_sub_pd(_mm512_cvtepu64_pd(d[k]), _mm512_set1_pd((double)(lk[k] / 2))); ddh[k] = _mm512_cvtepu64_pd(_mm512_srli_epi64(d[k], 16));
                                          ddl[k] = _mm512_cvtepu64_pd(_mm512_and_si512(d[k], _mm512_set1_epi64(0xffff))); }
            __m512d ngd = _mm512_mask_blend_pd(ng, _mm512_setzero_pd(), _mm512_set1_pd(1));
            for (int i = 0; i < n1; i++) {
                __m512d x = _mm512_mul_pd(ngd, _mm512_set1_pd(T1t.As[i]));
                if (i < T1t.nsmall) {
                    x = _mm512_add_pd(x, _mm512_set1_pd(T1t.Off[i]));
                    for (int k = 0; k < K; k++) x = _mm512_fmadd_pd(dd[k], _mm512_set1_pd(T1t.Ls[(size_t)k * T1t.npad + i]), x);
                }
                else for (int k = 0; k < K; k++) {
                    x = _mm512_fmadd_pd(ddh[k], _mm512_set1_pd(T1t.Lh[(size_t)k * T1t.npad + i]), x);
                    x = _mm512_fmadd_pd(ddl[k], _mm512_set1_pd(T1t.Ls[(size_t)k * T1t.npad + i]), x); }
                __mmask8 dm = divmask_d(x, _mm512_set1_pd(T1t.qd[i]), _mm512_set1_pd(T1t.qinv[i]));
                sm = _mm512_mask_add_pd(sm, dm, sm, _mm512_set1_pd(T1t.lg[i]));
            }
            _mm512_store_pd(sb + e, sm);
            {
                __m512i x = _mm512_mask_blend_epi64(ng, _mm512_setzero_si512(), _mm512_set1_epi64(adj5));
                for (int k = 0; k < K; k++) x = _mm512_add_epi64(x, _mm512_mul_epu32(d[k], _mm512_set1_epi64(L5[k])));
                _mm512_store_si512(r5 + e, modq(x, _mm512_set1_epi64(Q5), _mm512_set1_pd(1.0 / (double)Q5)));
            }
            for (int u = 0; u < 8; u++) neg[e + u] = (ng >> u) & 1;
        }
        double tc = now(); tS1 += tc - tb;
        // abort test and stage 2
        for (int ci = 0; ci < C; ci++) for (long sidx = 0; sidx < nsg; sidx++) {
            long e = ci * nsgp + sidx; nel++;
            if (lgN[e] < 0.5) continue;   // |N| = 1
            int vp = 0; uint64_t r = r5[e];
            if (r == 0) vp = VE; else while (r % p == 0) { r /= p; vp++; }
            double rem = lgN[e] - sb[e] - vp * lgp;
            if (s1check) {   // K125S_S1CHECK=1: recompute the stage-1 data of every element from the exact |N| (scalar) and compare
                uint32_t L[NLMAX], T[NLMAX]; memset(L, 0, sizeof(L)); memset(T, 0, sizeof(T));
                for (int k = 0; k < K; k++) { uint64_t dk = D[(size_t)k * E + e], c = 0;
                    for (int t = 0; t < NL; t++) { uint64_t y = (uint64_t)Llimb[k][t] * dk + L[t] + c; L[t] = (uint32_t)y; c = y >> 32; } }
                if (neg[e]) { int64_t br = 0; for (int t = 0; t < NL; t++) { int64_t y = (int64_t)Mclimb[t] - L[t] - br; br = y < 0; L[t] = (uint32_t)(y + (br ? (1ll << 32) : 0)); } }
                double sbx = 0; for (int i = 0; i < n1; i++) if (ldivsmall(L, T1t.q[i], T) == 0) sbx += T1t.lg[i];
                int vx = 0; while (vx < VE && ldivsmall(L, p, T) == 0) { memcpy(L, T, sizeof(T)); vx++; }
                if (fabs(sbx - sb[e]) > 1e-6 || vx != vp) ns1bad++;
                ns1++; ns1hit += sbx > 0; ns1v += vx > 0;
            }
            if (hist) { int b = (int)(rem / 10); if (b < 0) b = 0; if (b > 63) b = 63; hist[b]++; }
            if (vp < VE && rem > T1) continue;
            nsurv++;
            // exact |N|
            uint32_t lim[NLMAX]; memset(lim, 0, sizeof(lim));
            for (int k = 0; k < K; k++) {
                uint64_t dk = D[(size_t)k * E + e], c = 0;
                for (int t = 0; t < NL; t++) { uint64_t y = (uint64_t)Llimb[k][t] * dk + lim[t] + c; lim[t] = (uint32_t)y; c = y >> 32; }
            }
            if (neg[e]) { int64_t br = 0; for (int t = 0; t < NL; t++) { int64_t y = (int64_t)Mclimb[t] - lim[t] - br; br = y < 0; lim[t] = (uint32_t)(y + (br ? (1ll << 32) : 0)); } }
            uint32_t Nabs[NLMAX]; memcpy(Nabs, lim, sizeof(lim));
            if (lbits(lim) == 0) continue;   // N = 0 cannot happen for alpha != 0
            if (dump) {   // K125S_DUMP=1: print every surviving element and its norm (sign, |N| in hex) to stdout
                long rest = sidx; int a0 = (int)(rest % AMAX) + 1; rest /= AMAX;
                printf("%d | %d:%d", ci - CMAX, I[0], a0);
                for (int t = 1; t < w; t++) { printf(" %d:%d", I[t], vals[rest % nv]); rest /= nv; }
                int top = NL - 1; while (top > 0 && !Nabs[top]) top--;
                printf(" | %c%x", neg[e] ? '-' : '+', Nabs[top]); for (int t = top - 1; t >= 0; t--) printf("%08x", Nabs[t]); printf("\n");
            }
            uint32_t tmp[NLMAX]; memset(tmp, 0, sizeof(tmp));
            while (1) { uint32_t rr = ldivsmall(lim, p, tmp); if (rr) break; memcpy(lim, tmp, sizeof(tmp)); }
            int nsplit = 0, nd = 0;
            __m512d X[64];
#define MKDIG { int bt = lbits(lim); nd = (bt + DB - 1) / DB; for (int t = 0; t < nd; t++) X[t] = _mm512_set1_pd((double)getbits(lim, DB * t, DB)); }
            MKDIG
            for (int i = 0; i < T2t.npad; i += 32) {        // 4 vectors of primes at a time (independent FMA chains); T2t.npad is padded to 32
                __m512d x0 = X[0], x1 = X[0], x2 = X[0], x3 = X[0];   // 2^0 mod q = 1
                const double *dg = Dg + (size_t)T2t.npad + i;   // row t = 1
                for (int t = 1; t < nd; t++, dg += T2t.npad) {
                    x0 = _mm512_fmadd_pd(X[t], _mm512_load_pd(dg), x0); x1 = _mm512_fmadd_pd(X[t], _mm512_load_pd(dg + 8), x1);
                    x2 = _mm512_fmadd_pd(X[t], _mm512_load_pd(dg + 16), x2); x3 = _mm512_fmadd_pd(X[t], _mm512_load_pd(dg + 24), x3);
                }
                uint32_t dm4 = (uint32_t)divmask_d(x0, _mm512_load_pd(T2t.qd + i), _mm512_load_pd(T2t.qinv + i))
                             | (uint32_t)divmask_d(x1, _mm512_load_pd(T2t.qd + i + 8), _mm512_load_pd(T2t.qinv + i + 8)) << 8
                             | (uint32_t)divmask_d(x2, _mm512_load_pd(T2t.qd + i + 16), _mm512_load_pd(T2t.qinv + i + 16)) << 16
                             | (uint32_t)divmask_d(x3, _mm512_load_pd(T2t.qd + i + 24), _mm512_load_pd(T2t.qinv + i + 24)) << 24;
                if (!dm4) continue;
                int hit = 0;
                while (dm4) {
                    int u = __builtin_ctz(dm4); dm4 &= dm4 - 1;
                    if (i + u >= T2t.n) break;                       // padding lanes
                    uint32_t q = (uint32_t)T2t.q[i + u];
                    uint32_t rr = ldivsmall(lim, q, tmp); if (rr) continue;   // (guards against a false hit)
                    nsplit += T2t.split[i + u]; memcpy(lim, tmp, sizeof(tmp)); hit = 1;
                    while (1) { rr = ldivsmall(lim, q, tmp); if (rr) break; memcpy(lim, tmp, sizeof(tmp)); }
                }
                if (hit) MKDIG
            }
            int bits = lbits(lim);
            if (bits > 127) continue;
            u128 m = 0; for (int t = 3; t >= 0; t--) m = (m << 32) | lim[t];
            if (m >= LPN) continue;
            if (m >= MFB && (double)m >= LP * LP && !is_prime_u128(m)) { nmfb++; continue; }   // MFB: see the header
            if (m == 1 && nsplit == 0) continue;   // no split prime at all
            if (m != 1 && !u128_split_mod(m)) continue;   // a product of split primes is 1 mod M after the power p-1
            ncand++;
            u128 lps[8]; double tq = now(); int nl = cof_split2(m, (u128)(uint64_t)LP, NLP, lps, 0, RHOCAP); tCof += now() - tq;
            if (candlog) { char ms[64]; u128str(m, ms); fprintf(candlog, "%s %d %.1f\n", ms, nl, 1e6 * (now() - tq)); }
            if (nl == -2) ngiveup++;
            if (nl < 0) continue;
            int allsplit = 1; for (int i = 0; i < nl; i++) if (!is_split(lps[i])) allsplit = 0;
            if (!allsplit) continue;
            nrel[nl]++;
            // write: c | i:a ... | hex |N| | m | large primes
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
    double tt = now() - t0;
    fprintf(out, "# done elements %ld supports %ld survivors %ld candidates %ld time %.2f norms %.2f stage1 %.2f stage2 %.2f cofactor %.2f rels %ld %ld %ld %ld giveup %ld noncanon %ld mfbdrop %ld\n", nel, nsupp, nsurv, ncand, tt, tN, tS1, tS2, tCof, nrel[0], nrel[1], nrel[2], nrel[3], ngiveup, SP.nnoncanon, nmfb);
    if (hist) { fprintf(stderr, "remainder bits histogram (bin = 10 bits):"); for (int b = 0; b < 64; b++) if (hist[b]) fprintf(stderr, " %d:%ld", 10 * b, hist[b]); fprintf(stderr, "\n"); }
    if (s1check) fprintf(stderr, "stage-1 check: %ld elements (%ld with a prime < B1, %ld with p | N), %ld mismatches (credited primes < B1 or v_p)\n", ns1, ns1hit, ns1v, ns1bad);
    fclose(out);
    printf("k125s w=%d %s: elements %ld (supports %ld), survivors %ld (%.3g), candidates %ld, relations %ld (LP 0/1/2/3: %ld %ld %ld %ld), rho give-ups %ld; %.1fs = %.3f us/elt (norms %.3f, stage1 %.3f, stage2 %.3f incl. cofactor %.3f us/elt)\n",
           w, part, nel, nsupp, nsurv, nel ? (double)nsurv / nel : 0., ncand, nrel[0] + nrel[1] + nrel[2] + nrel[3], nrel[0], nrel[1], nrel[2], nrel[3], ngiveup, tt,
           nel ? 1e6 * tt / nel : 0., nel ? 1e6 * tN / nel : 0., nel ? 1e6 * tS1 / nel : 0., nel ? 1e6 * tS2 / nel : 0., nel ? 1e6 * tCof / nel : 0.);
    return 0;
}
