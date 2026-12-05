/* z84 GEOM_LATTICE: single-lattice line census.
 * II_e(p): exists b>=1 : p+4eb^2 has a divisor A == -1 (mod 4eb)   [forms of disc -4ep, B | A+1]
 * I_e(p):  exists x in (p/4,3p/4], e | x, b | x/e : (4x-p) | 4eb^2+1 [forms of disc -4e,  B | A+p]
 * Census over primes p == 1 (mod 4), p <= LIM.  Output: zero counts, last zeros, unions.
 * usage: lines LIM EMAX [dump]
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

static uint32_t *spf;
static uint64_t SMAX;

static void sieve(uint64_t n) {
    SMAX = n;
    spf = calloc(n + 1, sizeof(uint32_t));
    if (!spf) { fprintf(stderr, "alloc\n"); exit(1); }
    for (uint64_t i = 2; i <= n; i++) {
        if (spf[i] == 0) {
            for (uint64_t j = i; j <= n; j += i) if (spf[j] == 0) spf[j] = (uint32_t)i;
        }
    }
}

static int divisors(uint64_t n, uint64_t *out) {
    int cnt = 1; out[0] = 1;
    while (n > 1) {
        uint64_t q = spf[n]; int a = 0;
        while (n % q == 0) { n /= q; a++; }
        int base = cnt; uint64_t pw = 1;
        for (int k = 1; k <= a; k++) {
            pw *= q;
            for (int i = 0; i < base; i++) out[cnt++] = out[i] * pw;
        }
    }
    return cnt;
}

static uint64_t dv[20000];

static int typeII(uint64_t p, uint64_t e) {
    for (uint64_t b = 1; b * (4 * e * b - 2) <= p; b++) {
        uint64_t g = 4 * e * b, N = p + g * b;
        int c = divisors(N, dv);
        for (int i = 0; i < c; i++) if ((dv[i] + 1) % g == 0) return 1;
    }
    return 0;
}

static int typeI(uint64_t p, uint64_t e) {
    /* x = e*b*d, m = 4x-p > 0, m | 4 e b^2 + 1 */
    uint64_t x0 = p / 4 + 1;
    x0 += (e - x0 % e) % e;
    for (uint64_t x = x0; 4 * x <= 3 * p; x += e) {
        uint64_t m = 4 * x - p;
        int c = divisors(x / e, dv);
        for (int i = 0; i < c; i++) {
            uint64_t b = dv[i] % m;
            unsigned __int128 v = (unsigned __int128)(4 * e % m) * b % m * b % m;
            if ((uint64_t)((v + 1) % m) == 0) return 1;
        }
    }
    return 0;
}

static uint64_t powmod(uint64_t a, uint64_t k, uint64_t m) {
    unsigned __int128 r = 1, x = a % m;
    while (k) { if (k & 1) r = r * x % m; x = x * x % m; k >>= 1; }
    return (uint64_t)r;
}

static const int M840[6] = {1, 121, 169, 289, 361, 529};
static int inM(uint64_t p) { int r = (int)(p % 840); for (int i = 0; i < 6; i++) if (r == M840[i]) return 1; return 0; }

int main(int argc, char **argv) {
    uint64_t LIM = argc > 1 ? strtoull(argv[1], 0, 10) : 1000000;
    int EMAX = argc > 2 ? atoi(argv[2]) : 6;
    int dump = argc > 3;
    if (EMAX < 1 || EMAX > 63 || LIM < 5 || LIM > 1000000000ULL) { fprintf(stderr, "need 1<=EMAX<=63, 5<=LIM<=1e9\n"); return 1; }
    sieve(2 * LIM + 100000);
    uint64_t nz[64] = {0}, last[64] = {0}, nzM[64] = {0}, lastM[64] = {0};
    uint64_t nIq = 0, lastIq = 0, nIqM = 0, lastIqM = 0;
    uint64_t nU = 0, lastU = 0, nUM = 0, lastUM = 0;        /* II_1 u I_q */
    uint64_t nAll = 0, lastAll = 0;                          /* union II_e, e<=EMAX */
    uint64_t nOdd = 0, lastOdd = 0, nOddM = 0, lastOddM = 0; /* union II_e, e odd <=EMAX, u I_q(q odd): parameter parity only;
                                                                 the normalised level e*gamma^2 may be even (Prop 4) */
    uint64_t np = 0, npM = 0;
    uint64_t cntq[128] = {0}, ziq[128] = {0}, z1q[128] = {0};   /* in M, by least non-residue q (< 128) */
    for (uint64_t p = 5; p <= LIM; p += 4) {
        if (spf[p] != p) continue;
        np++; int im = inM(p); npM += im;
        int anyII = 0, oddII = 0, r1 = 0;
        for (int e = 1; e <= EMAX; e++) {
            int r = typeII(p, (uint64_t)e);
            if (e == 1) r1 = r;
            if (!r) { nz[e]++; last[e] = p; if (im) { nzM[e]++; lastM[e] = p; } if (dump && e == 1) printf("Z1 %llu\n", (unsigned long long)p); }
            else { anyII = 1; if (e & 1) oddII = 1; }
        }
        uint64_t q = 2;
        while (powmod(q, (p - 1) / 2, p) == 1) { q++; while (spf[q] != q) q++; }
        int ri = typeI(p, q);
        if (im && q < 128) { cntq[q]++; if (!ri) ziq[q]++; if (!r1) z1q[q]++; }
        if (!ri) { nIq++; lastIq = p; if (im) { nIqM++; lastIqM = p; } }
        if (!ri && !r1) { nU++; lastU = p; if (im) { nUM++; lastUM = p; } if (dump) printf("ZU %llu q=%llu\n", (unsigned long long)p, (unsigned long long)q); }
        if (!anyII) { nAll++; lastAll = p; }
        if (!oddII && !(ri && (q & 1))) { nOdd++; lastOdd = p; if (im) { nOddM++; lastOddM = p; } }
    }
    printf("primes p==1(4) <= %llu: %llu (in M: %llu)\n", (unsigned long long)LIM, (unsigned long long)np, (unsigned long long)npM);
    for (int e = 1; e <= EMAX; e++)
        printf("II_e e=%d: zeros=%llu last=%llu | in M: zeros=%llu last=%llu\n", e,
               (unsigned long long)nz[e], (unsigned long long)last[e], (unsigned long long)nzM[e], (unsigned long long)lastM[e]);
    printf("I_q (q=least QNR): zeros=%llu last=%llu | in M: zeros=%llu last=%llu\n",
           (unsigned long long)nIq, (unsigned long long)lastIq, (unsigned long long)nIqM, (unsigned long long)lastIqM);
    printf("II_1 u I_q: zeros=%llu last=%llu | in M: zeros=%llu last=%llu\n",
           (unsigned long long)nU, (unsigned long long)lastU, (unsigned long long)nUM, (unsigned long long)lastUM);
    printf("union II_e (e<=%d): zeros=%llu last=%llu\n", EMAX, (unsigned long long)nAll, (unsigned long long)lastAll);
    printf("no hit with an odd parameter (II_e, e odd <=%d, or I_q with q odd) [parameter parity, NOT parity of the solution]: zeros=%llu last=%llu | in M: zeros=%llu last=%llu\n", EMAX,
           (unsigned long long)nOdd, (unsigned long long)lastOdd, (unsigned long long)nOddM, (unsigned long long)lastOddM);
    printf("in M, by least non-residue q: q  #primes  #I_q zeros  #II_1 zeros\n");
    for (int qq = 0; qq < 128; qq++) if (cntq[qq])
        printf("  q=%d  %llu  %llu  %llu\n", qq, (unsigned long long)cntq[qq], (unsigned long long)ziq[qq], (unsigned long long)z1q[qq]);
    free(spf);
    return 0;
}
