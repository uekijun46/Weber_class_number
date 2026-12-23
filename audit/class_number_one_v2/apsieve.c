/* Count primes n in [lo, hi) with n = r (mod Mod), for a list of residues r.
   Also print the least such prime >= lo (if any) per residue.
   Independent of the repository programs.  Sieve over the progression only.
   Usage: apsieve lo hi Mod r1 r2 ...
   Prints: total count, least prime found >= lo over all residues. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <math.h>

typedef unsigned long long u64;
typedef __uint128_t u128;

static u64 *sp; static long nsp;

static void small_primes(u64 lim) {
  char *c = calloc(lim + 1, 1); nsp = 0;
  sp = malloc(sizeof(u64) * (lim / 2 + 10));
  for (u64 i = 2; i <= lim; i++) if (!c[i]) { sp[nsp++] = i; for (u64 j = i * i; j <= lim; j += i) c[j] = 1; }
  free(c);
}

static u64 inv_mod(u64 a, u64 m) { /* a, m coprime */
  long long t = 0, nt = 1; long long r = m, nr = a % m;
  while (nr) { long long q = r / nr, tmp;
    tmp = t - q * nt; t = nt; nt = tmp; tmp = r - q * nr; r = nr; nr = tmp; }
  if (t < 0) t += m; return (u64)t;
}

int main(int argc, char **argv) {
  if (argc < 5) { fprintf(stderr, "usage\n"); return 1; }
  u64 lo = strtoull(argv[1], 0, 10), hi = strtoull(argv[2], 0, 10), Mod = strtoull(argv[3], 0, 10);
  u64 lim = (u64)sqrtl((long double)hi) + 2;
  small_primes(lim);
  u64 total = 0, least = 0;
  const u64 SEG = 1ULL << 24;
  unsigned char *seg = malloc(SEG);
  for (int a = 4; a < argc; a++) {
    u64 r = strtoull(argv[a], 0, 10) % Mod;
    /* n = r + Mod*k, k in [k_lo, k_hi) with lo <= n < hi */
    u64 k_lo = (lo > r) ? (lo - r + Mod - 1) / Mod : 0;
    u64 k_hi = (hi > r) ? (hi - r + Mod - 1) / Mod : 0;
    u64 cnt = 0, lst = 0;
    for (u64 base = k_lo; base < k_hi; base += SEG) {
      u64 len = (k_hi - base < SEG) ? k_hi - base : SEG;
      memset(seg, 1, len);
      for (long i = 0; i < nsp; i++) {
        u64 s = sp[i]; if (s * s >= hi) break;
        if (Mod % s == 0) { /* n = r mod s fixed: composite unless n == s */
          if (r % s == 0) { for (u64 k = 0; k < len; k++) { u64 n = r + Mod * (base + k); if (n != s) seg[k] = 0; } }
          continue; }
        /* k with r + Mod*k = 0 mod s, k >= base, and n >= s*s */
        u64 im = inv_mod(Mod % s, s);
        u64 k0 = (u64)(((u128)((s - r % s) % s) * im) % s);
        /* smallest k >= base with k = k0 mod s */
        u64 kb = base + ((k0 + s - base % s) % s);
        /* ensure n >= s*s */
        u64 kmin = (s * s > r) ? (s * s - r + Mod - 1) / Mod : 0;
        if (kb < kmin) kb += ((kmin - kb + s - 1) / s) * s;
        for (u64 k = kb; k < base + len; k += s) seg[k - base] = 0;
      }
      for (u64 k = 0; k < len; k++) if (seg[k]) {
        u64 n = r + Mod * (base + k);
        if (n < 2) continue;
        cnt++; if (!lst) lst = n;
      }
    }
    total += cnt;
    if (lst && (!least || lst < least)) least = lst;
  }
  printf("%llu %llu\n", total, least);
  return 0;
}
