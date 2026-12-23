// Cofactor splitting for k53s.c (search only; the result is re-checked in k53post.py with python-flint).
// Montgomery arithmetic modulo odd n < 2^127, Miller-Rabin, Brent's rho with an iteration cap.
typedef unsigned __int128 u128;
typedef struct { u128 n, ni, r2, one; } MG;
static inline void mul256(u128 a, u128 b, u128 *hi, u128 *lo) {
    uint64_t a0 = (uint64_t)a, a1 = (uint64_t)(a >> 64), b0 = (uint64_t)b, b1 = (uint64_t)(b >> 64);
    u128 p00 = (u128)a0 * b0, p01 = (u128)a0 * b1, p10 = (u128)a1 * b0, p11 = (u128)a1 * b1;
    u128 mid = (p00 >> 64) + (uint64_t)p01 + (uint64_t)p10;
    *lo = (mid << 64) | (uint64_t)p00;
    *hi = p11 + (p01 >> 64) + (p10 >> 64) + (mid >> 64);
}
static inline u128 mg_redc(const MG *g, u128 hi, u128 lo) {
    u128 m = lo * g->ni, mh, ml; mul256(m, g->n, &mh, &ml);
    u128 t = hi + mh + (lo != 0);           // lo + ml = 0 mod 2^128, carry iff lo != 0
    return t >= g->n ? t - g->n : t;
}
static inline u128 mg_mul(const MG *g, u128 a, u128 b) { u128 h, l; mul256(a, b, &h, &l); return mg_redc(g, h, l); }
static void mg_init(MG *g, u128 n) {
    g->n = n; u128 x = 1; for (int i = 0; i < 7; i++) x *= 2 - n * x; g->ni = (u128)0 - x;   // -n^{-1} mod 2^128
    u128 r = ((u128)0 - n) % n;                // 2^128 mod n
    g->one = r;
    // r2 = 2^256 mod n by doubling
    u128 t = r; for (int i = 0; i < 128; i++) { t = t << 1 >= n || (t >> 127) ? (t << 1) - n : t << 1; }
    g->r2 = t;
}
static inline u128 mg_to(const MG *g, u128 a) { return mg_mul(g, a % g->n, g->r2); }
static int is_prime_u128(u128 n) {
    if (n < 2) return 0;
    static const int sp[] = {2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47};
    for (int i = 0; i < 15; i++) { if (n == (u128)sp[i]) return 1; if (n % sp[i] == 0) return 0; }
    MG g; mg_init(&g, n);
    u128 d = n - 1; int s = 0; while (!(d & 1)) { d >>= 1; s++; }
    u128 mone = n - g.one;   // -1 in Montgomery form
    for (int i = 0; i < 13; i++) {
        u128 a = mg_to(&g, sp[i]), x = g.one, e = d;
        while (e) { if (e & 1) x = mg_mul(&g, x, a); a = mg_mul(&g, a, a); e >>= 1; }
        if (x == g.one || x == mone) continue;
        int ok = 0; for (int r = 1; r < s; r++) { x = mg_mul(&g, x, x); if (x == mone) { ok = 1; break; } }
        if (!ok) return 0;
    }
    return 1;
}
static u128 gcd128(u128 a, u128 b) { while (b) { u128 t = a % b; a = b; b = t; } return a; }
static u128 rho128(u128 n, long cap, u128 c0) {     // a nontrivial factor of odd composite n, or 0
    MG g; mg_init(&g, n);
    for (u128 c = c0; c < c0 + 1; c++) {
        u128 cm = mg_to(&g, c), y = mg_to(&g, 2), x = y, q = g.one, ys = y, gg = 1; long r = 1, it = 0;
        while (gg == 1 && it < cap) {
            x = y; for (long i = 0; i < r; i++) { y = mg_mul(&g, y, y) + cm; if (y >= n) y -= n; }
            long k = 0;
            while (k < r && gg == 1) {
                ys = y; long lim = r - k < 128 ? r - k : 128;
                for (long i = 0; i < lim; i++) { y = mg_mul(&g, y, y) + cm; if (y >= n) y -= n; q = mg_mul(&g, q, x > y ? x - y : y - x); }
                gg = gcd128(q, n); k += lim; it += lim;
            }
            r *= 2;
        }
        if (gg == n) { do { ys = mg_mul(&g, ys, ys) + cm; if (ys >= n) ys -= n; gg = gcd128(x > ys ? x - ys : ys - x, n); } while (gg == 1); }
        if (gg != 1 && gg != n) return gg;
        if (it >= cap) return 0;
    }
    return 0;
}
static inline uint64_t m64(uint64_t a, uint64_t b, uint64_t n, uint64_t ni) {
    u128 T = (u128)a * b; uint64_t m = (uint64_t)T * ni; u128 U = (u128)m * n;
    uint64_t t = (uint64_t)((T >> 64) + (U >> 64) + ((uint64_t)T != 0));
    return t >= n ? t - n : t;
}
static uint64_t gcd64(uint64_t a, uint64_t b) { while (b) { uint64_t t = a % b; a = b; b = t; } return a; }
static uint64_t rho64(uint64_t n, long cap) {      // n odd composite < 2^63
    uint64_t ni = 1; for (int i = 0; i < 6; i++) ni *= 2 - n * ni; ni = 0 - ni;
    uint64_t one = (uint64_t)(((u128)1 << 64) % n), cm = one, y = (2 * (u128)one) % n, x = y, q = one, ys = y, gg = 1; long r = 1, it = 0;
    while (gg == 1 && it < cap) {
        x = y; for (long i = 0; i < r; i++) { y = m64(y, y, n, ni) + cm; if (y >= n) y -= n; }
        long k = 0;
        while (k < r && gg == 1) {
            ys = y; long lim = r - k < 128 ? r - k : 128;
            for (long i = 0; i < lim; i++) { y = m64(y, y, n, ni) + cm; if (y >= n) y -= n; q = m64(q, x > y ? x - y : y - x, n, ni); }
            gg = gcd64(q, n); k += lim; it += lim;
        }
        r *= 2;
    }
    if (gg == n) { do { ys = m64(ys, ys, n, ni) + cm; if (ys >= n) ys -= n; gg = gcd64(x > ys ? x - ys : ys - x, n); } while (gg == 1); }
    return (gg != 1 && gg != n) ? gg : 0;
}
// split m (no prime factors below Y) into at most nlp distinct primes < LP; returns count or -1
static int cof_split(u128 m, double Y, u128 LP, int nlp, u128 *out, int cnt, long cap) {
    if (m == 1) return cnt;
    if ((double)m < Y * Y || is_prime_u128(m)) {
        if (m >= LP || cnt >= nlp) return -1;
        for (int i = 0; i < cnt; i++) if (out[i] == m) return -1;
        out[cnt] = m; return cnt + 1;
    }
    if (cnt + 2 > nlp) return -1;
    if (!(m & 1)) return -1;
    long cp = (double)m < (double)LP * (double)LP ? cap * 16 : cap;      // a 2-large-prime cofactor gets more effort
    u128 f = (m >> 63) ? rho128(m, cp, 1) : rho64((uint64_t)m, cp);
    if (!f) return -2;      // gave up
    int c = cof_split(f, Y, LP, nlp, out, cnt, cap);
    if (c < 0) return c;
    return cof_split(m / f, Y, LP, nlp, out, c, cap);
}
