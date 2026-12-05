/* z84 GEOM_LATTICE R2: factoring-free second engine for II_1, via the continued-fraction theorem (Thm 5).
 * II_1(p) != 0  <=>  exists A == 3 (4) and an even Euclid step i of (A, (-p) mod A) with
 *                    a_{i+1} = 4 g^2 - 1 (g >= 1)  and  f_i r_i - f_i r_{i+1} - f_{i-1} r_i = 1
 * (normalised level e = g^2 a perfect square; (e,f,b) = (g^2, f_i, r_i), A = 4 e f b - 1).
 * For every prime p in M within [LO,HI] search A <= ACAP; print the primes with no witness ("NOWIT p").
 * This is a FILTER: a prime without witness A <= ACAP is not thereby a zero; unresolved primes go to
 * z84_geom_lattice_resolve.py (complete divisor search).  No integer factorisation here; the Miller-Rabin primality
 * routine is the same code as in z84_geom_lattice_m1.c.
 * usage: cfeng LO HI ACAP */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>

typedef unsigned __int128 u128;
static uint64_t mulmod(uint64_t a, uint64_t b, uint64_t m) { return (uint64_t)((u128)a * b % m); }
static uint64_t powmod(uint64_t a, uint64_t k, uint64_t m) {
    uint64_t r = 1; a %= m;
    while (k) { if (k & 1) r = mulmod(r, a, m); a = mulmod(a, a, m); k >>= 1; }
    return r;
}
static int isprime(uint64_t n) {
    if (n < 2) return 0;
    static const uint64_t sp[] = {2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37};
    for (int i = 0; i < 12; i++) { if (n % sp[i] == 0) return n == sp[i]; }
    uint64_t d = n - 1; int s = 0;
    while ((d & 1) == 0) { d >>= 1; s++; }
    for (int i = 0; i < 12; i++) {
        uint64_t x = powmod(sp[i], d, n);
        if (x == 1 || x == n - 1) continue;
        int comp = 1;
        for (int r = 1; r < s; r++) { x = mulmod(x, x, n); if (x == n - 1) { comp = 0; break; } }
        if (comp) return 0;
    }
    return 1;
}
static int is_square(uint64_t v) { uint64_t s = (uint64_t)sqrt((double)v); while (s * s > v) s--; while ((s + 1) * (s + 1) <= v) s++; return s * s == v; }

/* smallest A <= cap with a witness, or 0 */
static uint64_t witness(uint64_t p, uint64_t cap) {
    for (uint64_t A = 3; A <= cap; A += 4) {
        uint64_t rm = A, r = (A - p % A) % A, fm = 0, f = 1; int i = 0;
        while (r) {
            uint64_t a = rm / r, rn = rm - a * r;
            if (!(i & 1) && (a & 3) == 3 && f * r - f * rn - fm * r == 1 && is_square((a + 1) / 4)) return A;
            uint64_t fn = a * f + fm; fm = f; f = fn; rm = r; r = rn; i++;
        }
    }
    return 0;
}
int main(int argc, char **argv) {
    if (argc < 4) return 1;
    uint64_t LO = strtoull(argv[1], 0, 10), HI = strtoull(argv[2], 0, 10), CAP = strtoull(argv[3], 0, 10);
    if (LO < 2 || LO > HI || HI > 1000000000000ULL || CAP < 3 || CAP > 4000000000ULL) { fprintf(stderr, "need 2<=LO<=HI<=1e12, 3<=ACAP<=4e9 (all Euclid products stay below 2^64)\n"); return 1; }
    static const int M840[6] = {1, 121, 169, 289, 361, 529};
    uint64_t np = 0, nz = 0, maxA = 0, pmax = 0;
    for (uint64_t base = LO - LO % 840; base <= HI; base += 840)
        for (int i = 0; i < 6; i++) {
            uint64_t p = base + (uint64_t)M840[i];
            if (p < LO || p > HI || !isprime(p)) continue;
            np++;
            uint64_t A = witness(p, CAP);
            if (!A) { nz++; printf("NOWIT %llu\n", (unsigned long long)p); fflush(stdout); }
            else if (A > maxA) { maxA = A; pmax = p; }
        }
    printf("CF engine: M-primes in [%llu,%llu]: %llu ; without witness A<=%llu: %llu ; largest least-A = %llu at p=%llu\n",
           (unsigned long long)LO, (unsigned long long)HI, (unsigned long long)np, (unsigned long long)CAP,
           (unsigned long long)nz, (unsigned long long)maxA, (unsigned long long)pmax);
    return 0;
}
