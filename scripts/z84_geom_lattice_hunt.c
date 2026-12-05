/* z84 GEOM_LATTICE R2: second-zero hunt for II_1 u I_q.  Same table-free II_1 test as z84_geom_lattice_m1.c
 * (deterministic Miller-Rabin + trial division + Pollard rho/Floyd), on the residue classes where neither line is
 * automatic (notes/z84/GEOM_LATTICE.md, Prop 7):
 *   MODE = c7   : C7 = {p == 1 (24), p == +-1 (5), p == 6 (7)}                       (q(p) = 7 there)
 *   MODE = lowl : p in M with 11,13,17,19,23 all inert in Q(sqrt(-p)):
 *                 (p/11)=(p/19)=(p/23)=+1, (p/13)=(p/17)=-1                          (q(p) = 13 there; low L(1,chi_{-4p}))
 *   MODE = m    : all of M (same as m1)
 * usage: hunt LO HI MODE  -> prints "Z1 p" for every II_1 zero in the slice, then totals.   Certified use: HI <= 1e12. */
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
static int typeII1(uint64_t p) {
    for (uint64_t b = 1; b * (4 * b - 2) <= p; b++) {
        uint64_t g = 4 * b;
        int c = divisors(p + g * b);
        for (int i = 0; i < c; i++) if ((dv[i] + 1) % g == 0) return 1;
    }
    return 0;
}
static signed char LEG[5][32];
static const int LP[5] = {11, 13, 17, 19, 23}, LS[5] = {1, -1, -1, 1, 1};   /* required (p/l) */
static void leg_init(void) {
    for (int j = 0; j < 5; j++) for (int a = 0; a < LP[j]; a++)
        LEG[j][a] = (a == 0) ? 0 : (powmod((uint64_t)a, (uint64_t)(LP[j] - 1) / 2, (uint64_t)LP[j]) == 1 ? 1 : -1);
}
static int lowl_ok(uint64_t p) { for (int j = 0; j < 5; j++) if (LEG[j][p % (uint64_t)LP[j]] != LS[j]) return 0; return 1; }
int main(int argc, char **argv) {
    if (argc < 4) return 1;
    uint64_t LO = strtoull(argv[1], 0, 10), HI = strtoull(argv[2], 0, 10);
    int mode = argv[3][0];   /* 'c', 'l', 'm' */
    if (HI > 1000000000000ULL || LO < 2 || LO > HI) { fprintf(stderr, "range\n"); return 1; }
    if ((mode != 'c' && mode != 'l' && mode != 'm') || (argv[3][1] && argv[3][0] != 'l' && argv[3][1] != '7')) { fprintf(stderr, "mode must be c7, lowl or m\n"); return 1; }
    int cls[16], nc = 0;
    leg_init();
    for (int r = 1; r < 840; r += 2) {
        if (r % 24 != 1) continue;
        int r5 = r % 5, r7 = r % 7;
        if (r5 != 1 && r5 != 4) continue;
        if (mode == 'c') { if (r7 == 6) cls[nc++] = r; }
        else { if (r7 == 1 || r7 == 2 || r7 == 4) cls[nc++] = r; }
    }
    uint64_t np = 0, nz = 0, last = 0;
    for (uint64_t base = LO - LO % 840; base <= HI; base += 840) {
        for (int i = 0; i < nc; i++) {
            uint64_t p = base + (uint64_t)cls[i];
            if (p < LO || p > HI) continue;
            if (mode == 'l' && !lowl_ok(p)) continue;
            if (!isprime(p)) continue;
            np++;
            if (!typeII1(p)) { nz++; last = p; printf("Z1 %llu\n", (unsigned long long)p); fflush(stdout); }
        }
    }
    printf("mode=%s classes=%d primes in [%llu,%llu]: %llu ; II_1 zeros=%llu last=%llu\n", argv[3], nc, (unsigned long long)LO,
           (unsigned long long)HI, (unsigned long long)np, (unsigned long long)nz, (unsigned long long)last);
    return 0;
}
