/* Emulation of the AVX-512 intrinsics used by k53s.c with AVX2 + FMA (for CPUs without AVX-512, e.g. AMD EPYC 7763,
 * which some GitHub-hosted runners have).  Included by k53s.c only when __AVX512F__ is not defined; build with
 * -march=native on the machine that runs it (that machine needs at least AVX2 and FMA).
 * Every function has the semantics of the intrinsic it replaces (Intel Intrinsics Guide) on the inputs that k53s.c gives it;
 * a 512-bit vector is a pair of 256-bit halves and a mask is an 8-bit integer, as in AVX-512.  The output of k53s built this
 * way was compared with the AVX-512 build (identical files, see NOTES.md).
 * Intrinsic names are redirected here by macros, because <immintrin.h> already declares them. */
#ifndef AVX512_EMUL_H
#define AVX512_EMUL_H
#if !defined(__AVX2__) || !defined(__FMA__)
#error "k53s.c needs AVX-512 (F/DQ/BW/VL) or at least AVX2 and FMA"
#endif
#include <immintrin.h>
#include <stdint.h>
#include <string.h>
#include <math.h>

typedef struct { __m256i a, b; } emu_i;
typedef struct { __m256d a, b; } emu_d;
typedef unsigned char emu_mask;

/* masks: bit u of an 8-bit mask <-> lane u (lanes 0..3 in .a, 4..7 in .b) */
static const int64_t emu_tab[16][4] __attribute__((aligned(32))) = {
    {0,0,0,0},{-1,0,0,0},{0,-1,0,0},{-1,-1,0,0},{0,0,-1,0},{-1,0,-1,0},{0,-1,-1,0},{-1,-1,-1,0},
    {0,0,0,-1},{-1,0,0,-1},{0,-1,0,-1},{-1,-1,0,-1},{0,0,-1,-1},{-1,0,-1,-1},{0,-1,-1,-1},{-1,-1,-1,-1}};
static inline __m256i emu_lo(emu_mask k) { return _mm256_load_si256((const __m256i *)emu_tab[k & 15]); }
static inline __m256i emu_hi(emu_mask k) { return _mm256_load_si256((const __m256i *)emu_tab[(k >> 4) & 15]); }
static inline emu_mask emu_tomask(__m256i a, __m256i b) {
    return (emu_mask)(_mm256_movemask_pd(_mm256_castsi256_pd(a)) | (_mm256_movemask_pd(_mm256_castsi256_pd(b)) << 4)); }
static inline emu_mask emu_tomaskd(__m256d a, __m256d b) { return (emu_mask)(_mm256_movemask_pd(a) | (_mm256_movemask_pd(b) << 4)); }

static inline emu_i emu_set1_epi64(int64_t x) { emu_i r; r.a = r.b = _mm256_set1_epi64x(x); return r; }
static inline emu_d emu_set1_pd(double x) { emu_d r; r.a = r.b = _mm256_set1_pd(x); return r; }
static inline emu_i emu_setzero_si512(void) { emu_i r; r.a = r.b = _mm256_setzero_si256(); return r; }
static inline emu_d emu_setzero_pd(void) { emu_d r; r.a = r.b = _mm256_setzero_pd(); return r; }
static inline emu_i emu_load_si512(const void *p) { emu_i r; r.a = _mm256_loadu_si256((const __m256i *)p); r.b = _mm256_loadu_si256((const __m256i *)p + 1); return r; }
static inline void emu_store_si512(void *p, emu_i x) { _mm256_storeu_si256((__m256i *)p, x.a); _mm256_storeu_si256((__m256i *)p + 1, x.b); }
static inline emu_d emu_load_pd(const double *p) { emu_d r; r.a = _mm256_loadu_pd(p); r.b = _mm256_loadu_pd(p + 4); return r; }
static inline void emu_store_pd(double *p, emu_d x) { _mm256_storeu_pd(p, x.a); _mm256_storeu_pd(p + 4, x.b); }

#define EMU_I2(f) emu_i r; r.a = f(x.a, y.a); r.b = f(x.b, y.b); return r;
#define EMU_D2(f) emu_d r; r.a = f(x.a, y.a); r.b = f(x.b, y.b); return r;
static inline emu_i emu_add_epi64(emu_i x, emu_i y) { EMU_I2(_mm256_add_epi64) }
static inline emu_i emu_sub_epi64(emu_i x, emu_i y) { EMU_I2(_mm256_sub_epi64) }
static inline emu_i emu_and_si512(emu_i x, emu_i y) { EMU_I2(_mm256_and_si256) }
static inline emu_i emu_mul_epu32(emu_i x, emu_i y) { EMU_I2(_mm256_mul_epu32) }
static inline emu_i emu_srli_epi64(emu_i x, unsigned c) { emu_i r; __m128i s = _mm_cvtsi32_si128((int)c); r.a = _mm256_srl_epi64(x.a, s); r.b = _mm256_srl_epi64(x.b, s); return r; }
static inline emu_i emu_mullo_epi64(emu_i x, emu_i y) {   /* low 64 bits of the product (cold path: scalar) */
    uint64_t u[8], v[8]; emu_store_si512(u, x); emu_store_si512(v, y); for (int i = 0; i < 8; i++) u[i] *= v[i]; return emu_load_si512(u); }
/* unsigned 64-bit compare: flip the sign bits, then signed compare */
static inline __m256i emu_gtu(__m256i x, __m256i y) { __m256i s = _mm256_set1_epi64x((long long)0x8000000000000000ull);
    return _mm256_cmpgt_epi64(_mm256_xor_si256(x, s), _mm256_xor_si256(y, s)); }
static inline emu_i emu_min_epu64(emu_i x, emu_i y) { emu_i r;
    r.a = _mm256_blendv_epi8(x.a, y.a, emu_gtu(x.a, y.a)); r.b = _mm256_blendv_epi8(x.b, y.b, emu_gtu(x.b, y.b)); return r; }

static inline emu_mask emu_cmpeq_epi64_mask(emu_i x, emu_i y) { return emu_tomask(_mm256_cmpeq_epi64(x.a, y.a), _mm256_cmpeq_epi64(x.b, y.b)); }
static inline emu_mask emu_cmpeq_epu64_mask(emu_i x, emu_i y) { return emu_cmpeq_epi64_mask(x, y); }
static inline emu_mask emu_cmpgt_epu64_mask(emu_i x, emu_i y) { return emu_tomask(emu_gtu(x.a, y.a), emu_gtu(x.b, y.b)); }
static inline emu_mask emu_cmplt_epi64_mask(emu_i x, emu_i y) { return emu_tomask(_mm256_cmpgt_epi64(y.a, x.a), _mm256_cmpgt_epi64(y.b, x.b)); }
static inline emu_mask emu_cmpge_epi64_mask(emu_i x, emu_i y) { return (emu_mask)~emu_cmplt_epi64_mask(x, y); }

static inline emu_i emu_mask_blend_epi64(emu_mask k, emu_i x, emu_i y) {   /* lane u: bit u of k ? y : x */
    emu_i r; r.a = _mm256_blendv_epi8(x.a, y.a, emu_lo(k)); r.b = _mm256_blendv_epi8(x.b, y.b, emu_hi(k)); return r; }
static inline emu_d emu_mask_blend_pd(emu_mask k, emu_d x, emu_d y) {
    emu_d r; r.a = _mm256_blendv_pd(x.a, y.a, _mm256_castsi256_pd(emu_lo(k))); r.b = _mm256_blendv_pd(x.b, y.b, _mm256_castsi256_pd(emu_hi(k))); return r; }
static inline emu_i emu_mask_add_epi64(emu_i src, emu_mask k, emu_i x, emu_i y) { return emu_mask_blend_epi64(k, src, emu_add_epi64(x, y)); }
static inline emu_i emu_mask_sub_epi64(emu_i src, emu_mask k, emu_i x, emu_i y) { return emu_mask_blend_epi64(k, src, emu_sub_epi64(x, y)); }

static inline emu_d emu_add_pd(emu_d x, emu_d y) { EMU_D2(_mm256_add_pd) }
static inline emu_d emu_sub_pd(emu_d x, emu_d y) { EMU_D2(_mm256_sub_pd) }
static inline emu_d emu_mul_pd(emu_d x, emu_d y) { EMU_D2(_mm256_mul_pd) }
static inline emu_d emu_mask_add_pd(emu_d src, emu_mask k, emu_d x, emu_d y) { return emu_mask_blend_pd(k, src, emu_add_pd(x, y)); }
static inline emu_d emu_fmadd_pd(emu_d x, emu_d y, emu_d z) { emu_d r; r.a = _mm256_fmadd_pd(x.a, y.a, z.a); r.b = _mm256_fmadd_pd(x.b, y.b, z.b); return r; }
static inline emu_d emu_fnmadd_pd(emu_d x, emu_d y, emu_d z) { emu_d r; r.a = _mm256_fnmadd_pd(x.a, y.a, z.a); r.b = _mm256_fnmadd_pd(x.b, y.b, z.b); return r; }
static inline emu_mask emu_cmp_pd_mask_eq(emu_d x, emu_d y) { return emu_tomaskd(_mm256_cmp_pd(x.a, y.a, _CMP_EQ_OQ), _mm256_cmp_pd(x.b, y.b, _CMP_EQ_OQ)); }
static inline emu_d emu_round_nearest(emu_d x) { emu_d r;
    r.a = _mm256_round_pd(x.a, _MM_FROUND_TO_NEAREST_INT | _MM_FROUND_NO_EXC); r.b = _mm256_round_pd(x.b, _MM_FROUND_TO_NEAREST_INT | _MM_FROUND_NO_EXC); return r; }
static inline emu_d emu_round_floor(emu_d x) { emu_d r;
    r.a = _mm256_round_pd(x.a, _MM_FROUND_TO_NEG_INF | _MM_FROUND_NO_EXC); r.b = _mm256_round_pd(x.b, _MM_FROUND_TO_NEG_INF | _MM_FROUND_NO_EXC); return r; }

/* unsigned 64-bit -> double, correctly rounded (to nearest even) like vcvtuqq2pd:
   hi * 2^32 and lo are exact doubles, so their sum is rounded once */
static inline __m256d emu_u64_pd(__m256i x) {
    const __m256i magic = _mm256_set1_epi64x(0x4330000000000000ll);                // 2^52
    __m256d lo = _mm256_sub_pd(_mm256_castsi256_pd(_mm256_or_si256(_mm256_and_si256(x, _mm256_set1_epi64x(0xffffffffll)), magic)), _mm256_set1_pd(4503599627370496.0));
    __m256d hi = _mm256_sub_pd(_mm256_castsi256_pd(_mm256_or_si256(_mm256_srli_epi64(x, 32), magic)), _mm256_set1_pd(4503599627370496.0));
    return _mm256_fmadd_pd(hi, _mm256_set1_pd(4294967296.0), lo); }
static inline emu_d emu_cvtepu64_pd(emu_i x) { emu_d r; r.a = emu_u64_pd(x.a); r.b = emu_u64_pd(x.b); return r; }
/* double -> signed 64-bit with round to nearest (the default MXCSR mode); cold path: scalar */
static inline emu_i emu_cvtpd_epi64(emu_d x) { double u[8]; int64_t v[8]; emu_store_pd(u, x); for (int i = 0; i < 8; i++) v[i] = (int64_t)nearbyint(u[i]); return emu_load_si512(v); }
static inline emu_i emu_cvtepu32_epi64_ptr(const uint32_t *p) { emu_i r;
    r.a = _mm256_cvtepu32_epi64(_mm_loadu_si128((const __m128i *)p)); r.b = _mm256_cvtepu32_epi64(_mm_loadu_si128((const __m128i *)(p + 4))); return r; }
/* getexp = floor(log2|x|) and getmant(_MM_MANT_NORM_1_2, _MM_MANT_SIGN_zero) = |x| / 2^getexp, for normal x
   (k53s.c applies them to values >= 1); cold path: scalar */
static inline emu_d emu_getexp_pd(emu_d x) { double u[8]; emu_store_pd(u, x);
    for (int i = 0; i < 8; i++) { int e; double m = frexp(u[i], &e); u[i] = m == 0 ? -INFINITY : (double)(e - 1); } return emu_load_pd(u); }
static inline emu_d emu_getmant_pd(emu_d x) { double u[8]; emu_store_pd(u, x);
    for (int i = 0; i < 8; i++) { int e; u[i] = 2 * frexp(fabs(u[i]), &e); } return emu_load_pd(u); }

#define __m512i emu_i
#define __m512d emu_d
#define _mm512_set1_epi64 emu_set1_epi64
#define _mm512_set1_pd emu_set1_pd
#define _mm512_setzero_si512 emu_setzero_si512
#define _mm512_setzero_pd emu_setzero_pd
#define _mm512_load_si512 emu_load_si512
#define _mm512_store_si512 emu_store_si512
#define _mm512_load_pd emu_load_pd
#define _mm512_store_pd emu_store_pd
#define _mm512_add_epi64 emu_add_epi64
#define _mm512_sub_epi64 emu_sub_epi64
#define _mm512_and_si512 emu_and_si512
#define _mm512_srli_epi64 emu_srli_epi64
#define _mm512_mul_epu32 emu_mul_epu32
#define _mm512_mullo_epi64 emu_mullo_epi64
#define _mm512_min_epu64 emu_min_epu64
#define _mm512_cmpeq_epi64_mask emu_cmpeq_epi64_mask
#define _mm512_cmpeq_epu64_mask emu_cmpeq_epu64_mask
#define _mm512_cmpgt_epu64_mask emu_cmpgt_epu64_mask
#define _mm512_cmplt_epi64_mask emu_cmplt_epi64_mask
#define _mm512_cmpge_epi64_mask emu_cmpge_epi64_mask
#define _mm512_mask_add_epi64 emu_mask_add_epi64
#define _mm512_mask_sub_epi64 emu_mask_sub_epi64
#define _mm512_mask_blend_epi64 emu_mask_blend_epi64
#define _mm512_mask_blend_pd emu_mask_blend_pd
#define _mm512_mask_add_pd emu_mask_add_pd
#define _mm512_add_pd emu_add_pd
#define _mm512_sub_pd emu_sub_pd
#define _mm512_mul_pd emu_mul_pd
#define _mm512_fmadd_pd emu_fmadd_pd
#define _mm512_fnmadd_pd emu_fnmadd_pd
#define _mm512_cvtepu64_pd emu_cvtepu64_pd
#define _mm512_cvtpd_epi64 emu_cvtpd_epi64
#define _mm512_getexp_pd emu_getexp_pd
#define _mm512_getmant_pd(x, n, s) emu_getmant_pd(x)
#define _mm512_cmp_pd_mask(x, y, c) emu_cmp_pd_mask_eq(x, y)    /* k53s.c uses only _CMP_EQ_OQ */
#define _mm512_roundscale_pd(x, mode) (((mode) & 3) == 1 ? emu_round_floor(x) : emu_round_nearest(x))   /* only these two modes are used */
/* k53s.c: _mm512_cvtepu32_epi64(_mm256_loadu_si256((const __m256i *)(ptr))) with ptr a uint32_t pointer */
#define _mm512_cvtepu32_epi64(x) (x)
#define _mm256_loadu_si256(p) emu_cvtepu32_epi64_ptr((const uint32_t *)(p))
#endif
