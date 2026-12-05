/* z84 lane 8 -- exhaustive enumerator of ALL solutions of 4/p = 1/X+1/Y+1/Z for primes p = 1 (mod 4), PLO <= p <= PHI,
 * in Elsholtz-Tao coordinates (one line per unordered solution):
 *   "p 2 a b c d"   Type II: 4abcd = a + b + p c,  a < b, gcd(a,b)=1;  (X,Y,Z) = (abd, p acd, p bcd)
 *   "p 1 a b d e"   Type I : e(4abd-1) = p(a+b),   a < b, gcd(a,b)=1;  (X,Y,Z) = (ade, bde, p abd)
 * Method: the smallest denominator x lies in (p/4, 3p/4] and is prime to p; with m = 4x - p,
 *   Type II <=> d' | x^2, d' = -x (mod m), d' < x:   y' = (d'+x)/m, z' = (x^2/d'+x)/m
 *   Type I  <=> d' | x^2, 4d' = -1 (mod m):          y'' = (p d'+x)/m, z = (x^2/d'+p x)/m, kept iff z > x.
 * Every emitted line is re-verified by exact integer arithmetic (abort on failure).
 * Range: p <= PSAFE = 3 000 000 is enforced.  Then x <= 3p/4 < 2.25e6, x^2 < 5.1e12, and every intermediate below is
 * computed in 128 bits and narrowed only after an explicit bound check (R1 review: the earlier 64-bit narrowing of
 * (p d' + x)/m overflowed from p ~ 1.4e7 on; the committed censuses, p <= 1 199 689, were not affected).
 * Build: cc -O3 -std=c11 -Wall -Wextra -Werror -o z84_egypt_descent_enum z84_egypt_descent_enum.c
 * Usage: ./z84_egypt_descent_enum PLO PHI [list-file]   (with list-file: one prime per line, PLO/PHI ignored)
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>

typedef unsigned long long u64;
typedef __uint128_t u128;

static u64 gcd64(u64 a, u64 b) { while (b) { u64 t = a % b; a = b; b = t; } return a; }

static int is_prime(u64 n) {
    if (n < 2) return 0;
    for (u64 q = 2; q * q <= n; q++) if (n % q == 0) return 0;
    return 1;
}

static u64 P;            /* current prime */
static u64 X, M;         /* current x, m = 4x - p */
static u64 pr[32]; static int ex[32], nf;
static u64 X2;

static void die(const char *s) { fprintf(stderr, "VERIFY FAIL %s p=%llu x=%llu\n", s, P, X); exit(2); }
#define PSAFE 3000000ULL
static u64 narrow(u128 v) { if (v > (u128)UINT64_MAX) die("narrow"); return (u64)v; }

static void emit(u64 dp) {
    /* dp | x^2 */
    u64 co = X2 / dp;
    if (dp < X && (dp + X) % M == 0) {            /* Type II */
        u64 y = (dp + X) / M, z = (co + X) / M;
        if ((co + X) % M) die("II-z");
        u64 t0 = gcd64(y, z), a = y / t0, b = z / t0;
        u64 ab = narrow((u128)a * b);
        if (X % ab) die("II-ab");
        u64 d = X / ab;
        if (t0 % d) die("II-d");
        u64 c = t0 / d;
        if ((u128)4 * a * b * c * d != (u128)a + b + (u128)P * c) die("II-eq");
        if (!(a < b)) die("II-order");
        printf("%llu 2 %llu %llu %llu %llu\n", P, a, b, c, d);
    }
    if ((4 * (dp % M) + 1) % M == 0) {            /* Type I */
        u128 num_y = (u128)P * dp + X, num_z = (u128)co + (u128)P * X;
        if (num_y % M || num_z % M) die("I-int");
        u64 yy = narrow(num_y / M), z = narrow(num_z / M);
        if (z > X) {
            u64 g = gcd64(X, z), a = X / g, b = z / g;
            u64 ab = narrow((u128)a * b);
            if (yy % ab) die("I-ab");
            u64 d = yy / ab;
            if (g % d) die("I-d");
            u64 e = g / d;
            if ((u128)e * ((u128)4 * a * b * d - 1) != (u128)P * (a + b)) die("I-eq");
            printf("%llu 1 %llu %llu %llu %llu\n", P, a, b, d, e);
        } else if (z == X) die("I-equal");
    }
}

static void rec(int i, u64 dcur) {
    if (i == nf) { emit(dcur); return; }
    u64 q = 1;
    for (int j = 0; j <= 2 * ex[i]; j++) { rec(i + 1, dcur * q); q *= pr[i]; }
}

static uint32_t *spf;     /* smallest-prime-factor sieve */
static void sieve(u64 n) {
    spf = calloc(n + 1, sizeof *spf);
    if (!spf) exit(4);
    for (u64 i = 2; i <= n; i++) if (!spf[i]) for (u64 j = i; j <= n; j += i) if (!spf[j]) spf[j] = (uint32_t)i;
}

static void run(u64 p) {
    P = p;
    for (u64 x = p / 4 + 1; 4 * x <= 3 * p; x++) {
        X = x; M = 4 * x - p; X2 = x * x;
        u64 t = x; nf = 0;
        while (t > 1) {
            u64 q = spf[t];
            pr[nf] = q; ex[nf] = 0; while (t % q == 0) { t /= q; ex[nf]++; } nf++;
        }
        rec(0, 1);
    }
}

int main(int argc, char **argv) {
    if (argc == 4) {
        FILE *f = fopen(argv[3], "r"); if (!f) return 1;
        u64 p, mx = 0;
        int rc;
        while ((rc = fscanf(f, "%llu", &p)) == 1) { if (!is_prime(p) || p % 4 != 1 || p > PSAFE) return 3; if (p > mx) mx = p; }
        if (rc != EOF || !feof(f) || mx == 0) { fprintf(stderr, "malformed or empty list file\n"); return 3; }
        sieve(3 * mx / 4 + 1);
        rewind(f);
        while (fscanf(f, "%llu", &p) == 1) run(p);
        fclose(f); return 0;
    }
    if (argc < 3) return 1;
    u64 lo = strtoull(argv[1], 0, 10), hi = strtoull(argv[2], 0, 10);
    if (hi > PSAFE) { fprintf(stderr, "PHI exceeds the supported bound %llu\n", PSAFE); return 3; }
    sieve(3 * hi / 4 + 1);
    for (u64 p = lo; p <= hi; p++) if (p % 4 == 1 && is_prime(p)) run(p);
    return 0;
}
