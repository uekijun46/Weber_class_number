// independent count of primes p = 1 mod 250 in [lo, hi): segmented sieve over the progression only
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
int main(int argc, char **argv) {
    uint64_t lo = strtoull(argv[1], 0, 10), hi = strtoull(argv[2], 0, 10);
    uint64_t r = 1; while (r * r < hi) r++;
    char *c = calloc(r + 1, 1); uint64_t *ps = malloc(8 * (r + 1)); long np = 0;
    for (uint64_t i = 2; i <= r; i++) if (!c[i]) { ps[np++] = i; for (uint64_t j = i * i; j <= r; j += i) c[j] = 1; }
    // numbers x = 1 + 250 t, t in [t0, t1)
    uint64_t t0 = lo <= 1 ? 0 : (lo - 1 + 249) / 250, t1 = (hi - 1 + 249) / 250;  // x >= lo <=> t >= ceil((lo-1)/250); x < hi <=> t < ceil((hi-1)/250)
    const uint64_t S = 1 << 24; char *m = malloc(S); long cnt = 0;
    for (uint64_t a = t0; a < t1; a += S) {
        uint64_t b = a + S < t1 ? a + S : t1; memset(m, 0, b - a);
        for (long i = 0; i < np; i++) { uint64_t p = ps[i]; if (p == 2 || p == 5) continue;
            // solve 1 + 250 t = 0 mod p  -> t = -inv(250) mod p
            int64_t aa = 250 % p, x0 = 0, x1 = 1, rr0 = p, rr1 = aa;  // ext gcd for inverse
            while (rr1) { int64_t qq = rr0 / rr1, tt = rr0 - qq * rr1; rr0 = rr1; rr1 = tt; tt = x0 - qq * x1; x0 = x1; x1 = tt; }
            int64_t inv = ((x0 % (int64_t)p) + p) % p; uint64_t tr = (p - inv) % p;
            uint64_t s = a + ((tr + p - a % p) % p);
            for (uint64_t t = s; t < b; t += p) { uint64_t x = 1 + 250 * t; if (x != p) m[t - a] = 1; }
        }
        for (uint64_t t = a; t < b; t++) if (!m[t - a] && 1 + 250 * t >= 2) cnt++;
    }
    printf("%llu %llu %ld\n", (unsigned long long)lo, (unsigned long long)hi, cnt);
}
