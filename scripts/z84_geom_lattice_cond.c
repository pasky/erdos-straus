/* z84 GEOM_LATTICE: conditional ("splitting-pattern") predictor for the II_1 count.
 * N1(p) = #{(b,f): b>=1, b(4b-2)<=p, A=4fb-1 | p+4b^2}.
 * E(p)  = sum over the same region {b(4b-2)<=p, A=4fb-1 <= p+4b^2} of w_p(A),
 *         w_p(A) = prod_{l | A} [ (-p/l)=+1 ] * 2/(l-1)        (0 if some prime factor of A is inert or A not squarefree)
 * i.e. the chance that 2b is a square root of -p modulo every prime of A, given only the quadratic characters of p.
 * stdin: primes p (one per line, p <= PMAX given as argv[1]);  stdout: p N1 E */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>

static uint32_t *spf;
static void sieve(uint64_t n) {
    spf = calloc(n + 1, sizeof(uint32_t));
    if (!spf) { fprintf(stderr, "alloc\n"); exit(1); }
    for (uint64_t i = 2; i <= n; i++) if (!spf[i]) for (uint64_t j = i; j <= n; j += i) if (!spf[j]) spf[j] = (uint32_t)i;
}
static uint64_t powmod(uint64_t a, uint64_t k, uint64_t m) {
    unsigned __int128 r = 1, x = a % m;
    while (k) { if (k & 1) r = r * x % m; x = x * x % m; k >>= 1; }
    return (uint64_t)r;
}
int main(int argc, char **argv) {
    uint64_t PMAX = argc > 1 ? strtoull(argv[1], 0, 10) : 10000000ULL;
    sieve(2 * PMAX + 100000);
    unsigned long long pin;
    while (scanf("%llu", &pin) == 1) {
        uint64_t p = pin; if (p > PMAX) continue;
        uint64_t n1 = 0; double E = 0.0;
        for (uint64_t b = 1; b * (4 * b - 2) <= p; b++) {
            uint64_t N = p + 4 * b * b;
            for (uint64_t A = 4 * b - 1; A <= N; A += 4 * b) {
                if (N % A == 0) n1++;
                double w = 1.0; uint64_t a = A;
                while (a > 1) {
                    uint64_t l = spf[a]; a /= l;
                    if (a % l == 0) { w = 0.0; break; }
                    if (powmod((l - p % l) % l, (l - 1) / 2, l) != 1) { w = 0.0; break; }
                    w *= 2.0 / (double)(l - 1);
                }
                E += w;
            }
        }
        printf("%llu %llu %.3f\n", (unsigned long long)p, (unsigned long long)n1, E);
    }
    free(spf);
    return 0;
}
