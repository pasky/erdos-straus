/* z84 GEOM_LATTICE: union census II_1 u I_q over primes p == 1 (mod 4), p <= LIM (LIM <= 1e9).
 * II_1(p): exists b : p+4b^2 has a divisor A == -1 (mod 4b)                (forms of disc -4p, B | A+1)
 * I_q(p):  q = least QNR of p; exists x in (p/4,3p/4], q | x, b | x/q : (4x-p) | 4qb^2+1  (disc -4q, B | A+p)
 * I_q is evaluated only at II_1-zeros.  Odd-only uint16 smallest-prime-factor table (0 = prime).
 * usage: union LIM   -> prints every II_1 zero with its I_q status and a witness (x,b), then totals. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>

static uint16_t *spf; /* spf[n>>1] for odd n: smallest prime factor if <= 65535 and n composite, else 0 */

static void sieve(uint64_t n) {
    spf = calloc(n / 2 + 2, sizeof(uint16_t));
    if (!spf) { fprintf(stderr, "alloc\n"); exit(1); }
    for (uint64_t i = 3; i * i <= n && i < 65536; i += 2) {
        if (spf[i >> 1]) continue;
        for (uint64_t j = i * i; j <= n; j += 2 * i) if (!spf[j >> 1]) spf[j >> 1] = (uint16_t)i;
    }
}

static int divisors(uint64_t n, uint64_t *out) {
    int cnt = 1; out[0] = 1;
    int a = 0;
    while ((n & 1) == 0) { n >>= 1; a++; }
    uint64_t pw = 1; int base = 1;
    for (int k = 1; k <= a; k++) { pw *= 2; for (int i = 0; i < base; i++) out[cnt++] = out[i] * pw; }
    while (n > 1) {
        uint64_t q = spf[n >> 1]; if (!q) q = n;
        a = 0; while (n % q == 0) { n /= q; a++; }
        base = cnt; pw = 1;
        for (int k = 1; k <= a; k++) { pw *= q; for (int i = 0; i < base; i++) out[cnt++] = out[i] * pw; }
    }
    return cnt;
}

static uint64_t dv[40000];

static int typeII1(uint64_t p) {
    for (uint64_t b = 1; b * (4 * b - 2) <= p; b++) {
        uint64_t g = 4 * b;
        int c = divisors(p + g * b, dv);
        for (int i = 0; i < c; i++) if ((dv[i] + 1) % g == 0) return 1;
    }
    return 0;
}

static uint64_t wx, wb;
static int typeI(uint64_t p, uint64_t e) {
    uint64_t x0 = p / 4 + 1;
    x0 += (e - x0 % e) % e;
    for (uint64_t x = x0; 4 * x <= 3 * p; x += e) {
        uint64_t m = 4 * x - p;
        int c = divisors(x / e, dv);
        for (int i = 0; i < c; i++) {
            uint64_t b = dv[i] % m;
            unsigned __int128 v = (unsigned __int128)(4 * e % m) * b % m * b % m;
            if ((uint64_t)((v + 1) % m) == 0) { wx = x; wb = dv[i]; return 1; }
        }
    }
    return 0;
}

static uint64_t powmod(uint64_t a, uint64_t k, uint64_t m) {
    unsigned __int128 r = 1, x = a % m;
    while (k) { if (k & 1) r = r * x % m; x = x * x % m; k >>= 1; }
    return (uint64_t)r;
}

static int isprime_small(uint64_t q) { if (q == 2) return 1; if (q % 2 == 0) return 0; return spf[q >> 1] == 0; }

static const int M840[6] = {1, 121, 169, 289, 361, 529};
static int inM(uint64_t p) { int r = (int)(p % 840); for (int i = 0; i < 6; i++) if (r == M840[i]) return 1; return 0; }

int main(int argc, char **argv) {
    uint64_t LIM = argc > 1 ? strtoull(argv[1], 0, 10) : 100000000ULL;
    if (LIM > 1000000000ULL) { fprintf(stderr, "LIM too large\n"); return 1; }
    sieve(2 * LIM + 200000);
    uint64_t np = 0, npM = 0, z1 = 0, z1M = 0, last1 = 0, last1M = 0, zu = 0, lastu = 0;
    for (uint64_t p = 5; p <= LIM; p += 4) {
        if (spf[p >> 1]) continue;
        np++; int im = inM(p); npM += im;
        if (typeII1(p)) continue;
        z1++; last1 = p; if (im) { z1M++; last1M = p; }
        uint64_t q = 2;
        while (powmod(q, (p - 1) / 2, p) == 1) { q++; while (!isprime_small(q)) q++; }
        int ri = typeI(p, q);
        if (!ri) { zu++; lastu = p; }
        printf("Z1 %llu q=%llu inM=%d I_q=%d x=%llu b=%llu\n", (unsigned long long)p, (unsigned long long)q, im, ri,
               (unsigned long long)(ri ? wx : 0), (unsigned long long)(ri ? wb : 0));
        fflush(stdout);
    }
    printf("primes p==1(4) <= %llu: %llu (in M: %llu)\n", (unsigned long long)LIM, (unsigned long long)np, (unsigned long long)npM);
    printf("II_1 zeros=%llu last=%llu | in M: zeros=%llu last=%llu\n", (unsigned long long)z1, (unsigned long long)last1,
           (unsigned long long)z1M, (unsigned long long)last1M);
    printf("II_1 u I_q zeros=%llu last=%llu\n", (unsigned long long)zu, (unsigned long long)lastu);
    free(spf);
    return 0;
}
