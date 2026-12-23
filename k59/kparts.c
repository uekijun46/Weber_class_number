// kparts.c -- balanced parts of the canonical supports for k59s.c (search bookkeeping only, not part of any proof).
// A support is I = {0 = i_0 < i_1 < ... < i_(w-1)} in Z/N (N prime, 1 < w < N); it is canonical (as in span_search_c.py and
// k53s.c) if no translate I - i_a, sorted, is lexicographically smaller.  With the gaps g_t = i_t - i_(t-1) (t < w) and
// g_w = N - i_(w-1), the translate by i_a has the gaps rotated by a, and the lexicographic order of the sorted sets is the
// lexicographic order of the gap sequences.  Since N is prime, no gap sequence is periodic, so I is canonical iff its gap
// sequence is a Lyndon word (strictly smaller than all its rotations).  The Lyndon words of length w with sum N are generated
// in lexicographic order by the Fredricksen-Kessler-Maiorana algorithm with the sum as an extra constraint; the
// lexicographic order of the gaps is the order of the walk in k53s.c (combinations i_1 < ... < i_(w-1)).
// Checks done here: the number found equals C(N, w) / N (the translations act freely), and every start written passes the
// canonicity test of k53s.c (copied below).  `./kparts N w J slow` instead enumerates with that test (as k53s.c; for checks).
// Output: line "# N=.. w=.. J=.. total=T" and then J lines "j count i_1,...,i_(w-1)" (start combination and number of
// canonical supports of part j; part j has the canonical supports with index floor(j T / J) .. floor((j+1) T / J) - 1).
//   gcc -O3 -march=native -o kparts kparts.c ;  ./kparts N w J > parts.txt
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
static int N, w, I[34], a[34];
static long long cnt, T, J, nextj, *bnd;
static int **starts;
static int canon_test(const int *Is) {   // the test of k53s.c
    for (int b = 1; b < w; b++) {
        int Tt[34]; for (int t = 0; t < w; t++) Tt[t] = (Is[t] - Is[b] + N) % N;
        for (int x = 1; x < w; x++) { int y = Tt[x], z = x - 1; while (z >= 0 && Tt[z] > y) { Tt[z + 1] = Tt[z]; z--; } Tt[z + 1] = y; }
        for (int t = 0; t < w; t++) { if (Tt[t] < Is[t]) return 0; if (Tt[t] > Is[t]) break; }
    }
    return 1;
}
static inline void visit(void) {
    if (nextj < J && cnt == bnd[nextj]) {
        while (nextj < J && cnt == bnd[nextj]) { for (int u = 1; u < w; u++) starts[nextj][u - 1] = I[u]; nextj++; }
    }
    cnt++;
}
// FKM: a[1..t-1] is a prenecklace with period per and sum s; I[t-1] = s
static void gen(int t, int per, int s) {
    if (t > w) { if (s == N && per == w) visit(); return; }
    int lo = a[t - per], rem = w - t;   // positions after t
    for (int v = lo; ; v++) {
        if (t < w ? s + v + a[1] * rem > N : s + v > N) break;
        if (t == w && s + v != N) continue;
        a[t] = v; if (t < w) I[t] = s + v;
        gen(t + 1, v == lo ? per : t, s + v);
    }
}
static void rec_slow(int t) {
    if (t == w) { if (canon_test(I)) visit(); return; }
    for (int x = I[t - 1] + 1; x <= N - (w - t); x++) { I[t] = x; rec_slow(t + 1); }
}
int main(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "usage: kparts N w J [slow]\n"); return 1; }
    N = atoi(argv[1]); w = atoi(argv[2]); J = atoll(argv[3]); int slow = argc > 4 && !strcmp(argv[4], "slow");
    if (w < 2 || w > 32 || w >= N) { fprintf(stderr, "need 2 <= w <= 32, w < N\n"); return 1; }
    for (int d = 2; d * d <= N; d++) if (N % d == 0) { fprintf(stderr, "N must be prime\n"); return 1; }
    unsigned __int128 c = 1; for (int i = 0; i < w; i++) c = c * (N - i) / (i + 1);
    T = (long long)(c / N);
    if (J < 1 || J > T) { fprintf(stderr, "need 1 <= J <= %lld\n", T); return 1; }
    bnd = malloc(sizeof(long long) * (J + 1)); starts = malloc(sizeof(int *) * J);
    for (long long j = 0; j <= J; j++) bnd[j] = (long long)((unsigned __int128)j * T / J);
    for (long long j = 0; j < J; j++) starts[j] = calloc(34, sizeof(int));
    I[0] = 0; cnt = 0; nextj = 0;
    if (slow) rec_slow(1);
    else for (int g = 1; g * w <= N; g++) { a[1] = g; I[1] = g; gen(2, 1, g); }
    if (cnt != T || nextj != J) { fprintf(stderr, "MISMATCH: counted %lld canonical supports, expected %lld (parts %lld of %lld)\n", cnt, T, nextj, J); printf("# MISMATCH\n"); return 2; }
    for (long long j = 0; j < J; j++) {
        int Is[34]; Is[0] = 0; for (int u = 1; u < w; u++) Is[u] = starts[j][u - 1];
        if (!canon_test(Is)) { fprintf(stderr, "start of part %lld is not canonical\n", j); printf("# MISMATCH\n"); return 2; }
    }
    printf("# N=%d w=%d J=%lld total=%lld\n", N, w, J, T);
    for (long long j = 0; j < J; j++) {
        printf("%lld %lld ", j, bnd[j + 1] - bnd[j]);
        for (int u = 0; u < w - 1; u++) printf(u ? ",%d" : "%d", starts[j][u]);
        printf("\n");
    }
    return 0;
}
