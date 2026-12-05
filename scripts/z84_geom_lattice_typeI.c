/* z84 GEOM_LATTICE R2: row counts on the lines II_1 and I_q, and the p-free model for I_q.
 * stdin: primes p == 1 (4).  For each: q = least prime non-residue,
 *   N1  = #{(b,A): b(4b-2) <= p, A | p+4b^2, A == -1 (4b)}
 *   NI  = #{(b,m): 2qb <= p+1, m | 4qb^2+1, m == -p (4qb)}
 *   EI  = sum_{2qb <= p+1} 2*(tau(4qb^2+1)-2)/phi(4qb)   (each non-trivial divisor lands in the class -p mod 4qb with
 *         chance 2/phi: the divisors lie in the kernel of chi_{-4q}, of index 2; the divisors 1 and 4qb^2+1 are == 1
 *         and can never be == -p, p == 1 (4))
 *   EI0 = the same sum with tau in place of tau-2 (the naive model; kept for comparison)
 * stdout: p q N1 NI EI EI0 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>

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
static uint64_t gcd64(uint64_t a, uint64_t b) { while (b) { uint64_t t = a % b; a = b; b = t; } return a; }
static uint64_t rho(uint64_t n) {
    for (uint64_t c = 1;; c++) {
        uint64_t x = 2, y = 2, d = 1;
        while (d == 1) {
            x = (mulmod(x, x, n) + c) % n;
            y = (mulmod(y, y, n) + c) % n; y = (mulmod(y, y, n) + c) % n;
            d = gcd64(x > y ? x - y : y - x, n);
        }
        if (d != n) return d;
    }
}
static uint64_t pf[64]; static int npf;
static void factor_rec(uint64_t n) {
    if (n == 1) return;
    if (isprime(n)) { pf[npf++] = n; return; }
    uint64_t d = rho(n);
    factor_rec(d); factor_rec(n / d);
}
static uint64_t dv[100000];
static int divisors(uint64_t n) {
    npf = 0;
    for (uint64_t q = 2; q < 200 && q * q <= n; q++) while (n % q == 0) { pf[npf++] = q; n /= q; }
    factor_rec(n);
    int cnt = 1; dv[0] = 1;
    for (int i = 0; i < npf;) {
        uint64_t q = pf[i]; int a = 0;
        for (int j = 0; j < npf; j++) if (pf[j] == q) a++;
        /* skip if q already processed */
        int seen = 0; for (int j = 0; j < i; j++) if (pf[j] == q) seen = 1;
        if (!seen) {
            int base = cnt; uint64_t pw = 1;
            for (int k = 1; k <= a; k++) { pw *= q; for (int t = 0; t < base; t++) dv[cnt++] = dv[t] * pw; }
        }
        i++;
    }
    return cnt;
}

static uint64_t phi(uint64_t n) {
    uint64_t r = n;
    for (uint64_t q = 2; q * q <= n; q++) if (n % q == 0) { while (n % q == 0) n /= q; r -= r / q; }
    if (n > 1) r -= r / n;
    return r;
}
int main(void) {
    unsigned long long pin;
    while (scanf("%llu", &pin) == 1) {
        uint64_t p = pin, q = 2;
        if (p > 2000000000ULL || p % 4 != 1 || !isprime(p)) { fprintf(stderr, "skip %llu (need a prime p == 1 (4), p <= 2e9)\n", pin); continue; }
        while (powmod(q, (p - 1) / 2, p) == 1) { q++; while (!isprime(q)) q++; }
        uint64_t n1 = 0, ni = 0; double E = 0.0, E0 = 0.0;
        for (uint64_t b = 1; b * (4 * b - 2) <= p; b++) {
            uint64_t g = 4 * b; int c = divisors(p + g * b);
            for (int i = 0; i < c; i++) if ((dv[i] + 1) % g == 0) n1++;
        }
        for (uint64_t b = 1; 2 * q * b <= p + 1; b++) {
            uint64_t g = 4 * q * b; int c = divisors(g * b + 1);
            for (int i = 0; i < c; i++) if ((dv[i] + p) % g == 0) ni++;
            double ph = (double)phi(g); E += 2.0 * (c - 2) / ph; E0 += 2.0 * c / ph;
        }
        printf("%llu %llu %llu %llu %.3f %.3f\n", (unsigned long long)p, (unsigned long long)q, (unsigned long long)n1,
               (unsigned long long)ni, E, E0);
        fflush(stdout);
    }
    return 0;
}
