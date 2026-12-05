/* z84 lane 6 (SUMPROD_EXPAND) round 2: fast engine for the certificates PC and FC of notes/z84/SUMPROD_EXPAND.md.
 *
 *   p odd prime, numerator M in {4, 8}, k == -p (mod M), 0 < k <= 2p, x = (p + k)/M  (so x in (p/M, 3p/M]).
 *   R  = { d mod k : d | p x }            PC at k :  2|R| > phi(k)
 *   R2 = { d mod k : d | (p x)^2 } = R*R  FC at k :  |R2| = phi(k)          (PC => FC => solution at x)
 *   hit at k : R meets -R  (<=> a solution M/p = 1/x + 1/y + 1/z at this x).
 *
 * Build:  cc -O3 -std=c11 -Wall -Wextra -Werror scripts/z84_sumprod_expand_fc.c -o /tmp/z84_fc
 * Usage:
 *   /tmp/z84_fc census M LO HI all|mordell      primes LO <= p <= HI (HI <= 1.2e12), all odd or p mod 840 in Mordell classes
 *   /tmp/z84_fc list M KMAX < primes.txt         one prime per line (p < 2^62); least hit / FC / PC cell with k <= KMAX
 *   /tmp/z84_fc lqnr LO HI Y                     primes p == 1 (mod 8) in [LO, HI] with every prime <= Y a quadratic residue
 *                                                (17 <= Y < 512: the wheel already imposes this for the primes <= 17)
 *   /tmp/z84_fc count M LO HI KMAX all|mordell   per-prime number of FC cells with k <= KMAX; prints the poorest primes
 *                                                (for M = 4, "all" means all p == 1 (mod 4): p == 3 (mod 4) has k = 1)
 * All integer arguments are digits or <digits>e<digits>; malformed input, LO > HI and out-of-range values are rejected.
 *
 * census: for every prime the cells are scanned in increasing k until a PC cell is found; the least FC cell is recorded on
 * the way (it is <= the least PC cell).  The fast path uses a segmented smallest-prime-factor sieve for x and covers
 * k <= KFAST; primes without a PC cell there go to the slow path (trial division), which is exhaustive:
 *   PC needs phi(k) < 2|R| <= 4 tau(x) and FC needs phi(k) <= tau((px)^2) = 3 tau(x^2); k is odd and <= 2.4e12 < 3*5*...*37, so it
 *   has at most 10 distinct prime factors and k/phi(k) <= prod_{3<=q<=31} q/(q-1) < 3.28 < 4.  With T1 = max tau(n), T2 = max tau(n^2)
 *   over n <= 3 HI / M (exact, by search over non-increasing exponent patterns), no PC cell exists at k >= 16 T1 and no FC
 *   cell at k > 12 T2.  The slow path scans PC to 16 T1 and, only if no FC cell was found below 16 T1, FC to 12 T2.
 */
#include <inttypes.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef uint64_t u64;
typedef uint32_t u32;
typedef unsigned __int128 u128;

#define KFAST 4096
#define MAXF 24
#define MAXL 12 /* max number of distinct prime factors <= sqrt(x) stored per x in the segment */

static u32 *phi_tab;
static u32 phi_len;
static u32 *base_primes;
static u32 n_base;
static u32 *stamp;
static u32 epoch;
static u32 *rlist;
static u32 rcap;

static void die(const char *m) {
    fprintf(stderr, "error: %s\n", m);
    exit(2);
}

static void init_phi(u32 n) {
    phi_len = n + 1;
    phi_tab = malloc(sizeof(u32) * phi_len);
    if (!phi_tab) die("alloc phi");
    for (u32 i = 0; i < phi_len; i++) phi_tab[i] = i;
    for (u32 i = 2; i < phi_len; i++)
        if (phi_tab[i] == i)
            for (u32 j = i; j < phi_len; j += i) phi_tab[j] -= phi_tab[j] / i;
    stamp = calloc(phi_len, sizeof(u32));
    rcap = phi_len;
    rlist = malloc(sizeof(u32) * rcap);
    if (!stamp || !rlist) die("alloc stamp");
}

static void init_base(u32 lim) {
    char *s = calloc(lim + 1, 1);
    if (!s) die("alloc base sieve");
    n_base = 0;
    for (u32 i = 2; i <= lim; i++) {
        if (!s[i]) {
            n_base++;
            for (u64 j = (u64)i * i; j <= lim; j += i) s[j] = 1;
        }
    }
    base_primes = malloc(sizeof(u32) * n_base);
    if (!base_primes) die("alloc base primes");
    u32 c = 0;
    for (u32 i = 2; i <= lim; i++)
        if (!s[i]) base_primes[c++] = i;
    free(s);
}

/* ---- 64-bit modular arithmetic, deterministic Miller-Rabin (n < 2^64), Pollard rho ---- */
static u64 mulmod(u64 a, u64 b, u64 n) { return (u64)((u128)a * b % n); }
static u64 powmod(u64 a, u64 e, u64 n) {
    u64 r = 1;
    a %= n;
    while (e) {
        if (e & 1) r = mulmod(r, a, n);
        a = mulmod(a, a, n);
        e >>= 1;
    }
    return r;
}
static int is_prime64(u64 n) {
    static const u64 bases[12] = {2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37}; /* deterministic below 3.18e23 > 2^64 */
    if (n < 2) return 0;
    for (int i = 0; i < 12; i++) {
        if (n % bases[i] == 0) return n == bases[i];
    }
    u64 d = n - 1;
    int s = 0;
    while (!(d & 1)) d >>= 1, s++;
    for (int i = 0; i < 12; i++) {
        u64 y = powmod(bases[i], d, n);
        if (y == 1 || y == n - 1) continue;
        int ok = 0;
        for (int r = 1; r < s; r++) {
            y = mulmod(y, y, n);
            if (y == n - 1) {
                ok = 1;
                break;
            }
        }
        if (!ok) return 0;
    }
    return 1;
}
static u64 gcd64(u64 a, u64 b) {
    while (b) {
        u64 t = a % b;
        a = b;
        b = t;
    }
    return a;
}
static u64 rho(u64 n) {
    static u64 seed = 88172645463325252ULL;
    if (!(n & 1)) return 2;
    for (;;) {
        seed ^= seed << 13, seed ^= seed >> 7, seed ^= seed << 17;
        u64 c = seed % (n - 1) + 1, y = seed % n, x0 = y, g = 1, q = 1, ys = y;
        u64 r = 1;
        while (g == 1) {
            x0 = y;
            for (u64 i = 0; i < r; i++) y = (mulmod(y, y, n) + c) % n;
            u64 kk = 0;
            while (kk < r && g == 1) {
                ys = y;
                u64 lim = r - kk < 128 ? r - kk : 128;
                for (u64 i = 0; i < lim; i++) {
                    y = (mulmod(y, y, n) + c) % n;
                    q = mulmod(q, x0 > y ? x0 - y : y - x0, n);
                }
                g = gcd64(q, n);
                kk += 128;
            }
            r <<= 1;
        }
        if (g == n) {
            g = 1;
            while (g == 1) {
                ys = (mulmod(ys, ys, n) + c) % n;
                g = gcd64(x0 > ys ? x0 - ys : ys - x0, n);
            }
        }
        if (g != n) return g;
    }
}

typedef struct {
    int n;
    u64 q[MAXF];
    int e[MAXF];
} fac_t;

static void fac_add(fac_t *f, u64 q) {
    for (int i = 0; i < f->n; i++)
        if (f->q[i] == q) {
            f->e[i]++;
            return;
        }
    if (f->n >= MAXF) die("too many prime factors");
    f->q[f->n] = q;
    f->e[f->n++] = 1;
}
static void fac_rec(fac_t *f, u64 n) {
    if (n == 1) return;
    if (is_prime64(n)) {
        fac_add(f, n);
        return;
    }
    u64 d = rho(n);
    fac_rec(f, d);
    fac_rec(f, n / d);
}
/* general factorisation: trial division by the first base primes (<= 2^16 used), then rho */
static void factor_general(u64 n, fac_t *f) {
    f->n = 0;
    for (u32 i = 0; i < n_base && base_primes[i] < 65536; i++) {
        u64 q = base_primes[i];
        if (q * q > n) break;
        while (n % q == 0) {
            fac_add(f, q);
            n /= q;
        }
    }
    fac_rec(f, n);
}
/* trial-division-only factorisation (independent of rho / Miller-Rabin): requires n < base_limit^2 */
static void factor_trial(u64 n, fac_t *f) {
    f->n = 0;
    for (u32 i = 0; i < n_base; i++) {
        u64 q = base_primes[i];
        if (q * q > n) break;
        while (n % q == 0) {
            fac_add(f, q);
            n /= q;
        }
    }
    if (n > 1) {
        u64 b = base_primes[n_base - 1];
        if (n > b * b) die("factor_trial: cofactor beyond base range");
        fac_add(f, n);
    }
}

/* ---- residue sets ---- */
/* number of distinct residues mod k of the divisors of p^{ep} * prod q_i^{mul * e_i}; stops early once > stop */
static u32 residues(const fac_t *f, u64 p, int ep, int mul, u32 k, u32 stop, int *hit) {
    if (++epoch == 0) {
        memset(stamp, 0, sizeof(u32) * phi_len);
        epoch = 1;
    }
    u32 n = 0;
    rlist[n++] = 1 % k;
    stamp[1 % k] = epoch;
    for (int i = -1; i < f->n; i++) {
        u32 qq;
        int e;
        if (i < 0) {
            if (!ep) continue;
            qq = (u32)(p % k);
            e = ep;
        } else {
            qq = (u32)(f->q[i] % k);
            e = mul * f->e[i];
        }
        u32 n0 = n, pw = 1;
        for (int j = 0; j < e; j++) {
            pw = (u32)((u64)pw * qq % k);
            if (pw == 1 && j > 0) break; /* powers repeat */
            for (u32 t = 0; t < n0; t++) {
                u32 y = (u32)((u64)rlist[t] * pw % k);
                if (stamp[y] != epoch) {
                    stamp[y] = epoch;
                    rlist[n++] = y;
                }
            }
            if (pw == 1) break;
            if (n > stop) return n;
        }
    }
    if (hit) {
        *hit = 0;
        for (u32 t = 0; t < n; t++) {
            u32 y = rlist[t] ? k - rlist[t] : 0;
            if (stamp[y % k] == epoch) {
                *hit = 1;
                break;
            }
        }
    }
    return n;
}

typedef struct {
    int pc, fc, hit;
} cellres_t;

/* evaluate one cell; want_hit: also compute the hit flag (needs the full R) */
static cellres_t eval_cell(const fac_t *f, u64 p, u32 k, int want_hit) {
    cellres_t c = {0, 0, 0};
    u32 ph = phi_tab[k];
    if (k == 1) {
        c.pc = c.fc = c.hit = 1;
        return c;
    }
    u64 tau = 2, tau2 = 3;
    for (int i = 0; i < f->n; i++) {
        tau *= (u64)(f->e[i] + 1);
        tau2 *= (u64)(2 * f->e[i] + 1);
    }
    if (want_hit || 2 * tau > ph) {
        int h = 0;
        u32 r = residues(f, p, 1, 1, k, want_hit ? k : ph / 2, want_hit ? &h : NULL);
        c.hit = h;
        if (2 * (u64)r > ph) {
            c.pc = c.fc = c.hit = 1;
            return c;
        }
    }
    if (tau2 >= ph) {
        u32 r2 = residues(f, p, 2, 2, k, k, NULL);
        if (r2 == ph) c.fc = c.hit = 1;
    }
    return c;
}

/* exact max of tau(n) (sq = 0) or tau(n^2) (sq = 1) over n <= N */
static u64 best_tau;
static void tau_rec(int i, u128 n, u64 t, int emax, u128 N, int sq) {
    static const u64 ps[15] = {2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47};
    if (t > best_tau) best_tau = t;
    if (i == 15) return;
    u128 m = n * ps[i];
    for (int e = 1; e <= emax && m <= N; e++, m *= ps[i]) tau_rec(i + 1, m, t * (u64)(sq ? 2 * e + 1 : e + 1), e, N, sq);
}
static u64 max_tau(u64 N, int sq) {
    best_tau = 1;
    tau_rec(0, 1, 1, 64, N, sq);
    return best_tau;
}

static const int MORDELL[6] = {1, 121, 169, 289, 361, 529};
static int in_mordell(u64 p) {
    int r = (int)(p % 840);
    for (int i = 0; i < 6; i++)
        if (r == MORDELL[i]) return 1;
    return 0;
}

/* ---------------- census ---------------- */
static int cmd_census(int M, u64 LO, u64 HI, int mord) {
    if (HI > 1200000000000ULL) die("HI too large");
    if (LO > HI) die("LO > HI");
    u64 xmax = (3 * HI) / (u64)M + 1;
    u64 T1 = max_tau(xmax, 0), T2 = max_tau(xmax, 1);
    u64 KPC = 16 * T1, KFC = 12 * T2;
    u64 need = KFC > KPC ? KFC : KPC;
    if (need < KFAST) need = KFAST;
    if (need > 400000000ULL) die("phi table too large");
    init_phi((u32)need + 8);
    u32 blim = 2;
    while ((u64)blim * blim <= xmax + need) blim++;
    while ((u64)blim * blim <= HI) blim++;
    init_base(blim + 16);
    printf("# census M=%d LO=%" PRIu64 " HI=%" PRIu64 " class=%s\n", M, LO, HI, mord ? "mordell" : "all");
    printf("# exhaustive cut-offs: max tau = %" PRIu64 ", max tau(n^2) = %" PRIu64 " for n <= %" PRIu64
           "; PC scanned to k < %" PRIu64 ", FC (if needed) to k <= %" PRIu64 "\n",
           T1, T2, xmax, KPC, KFC);

    const u64 SEG = (u64)1 << 22;
    u64 nx = (SEG + KFAST) / (u64)M + 8;
    u32 *pl = malloc(sizeof(u32) * nx * MAXL);
    unsigned char *pcnt = malloc(nx);
    char *comp = malloc(SEG);
    if (!pl || !pcnt || !comp) die("alloc segment");
    u64 nprimes = 0, ntrivial = 0, npczero = 0, nfczero = 0, nslow = 0;
    u32 maxpc = 0, maxfc = 0;
    u64 maxpc_p = 0, maxfc_p = 0;
    u64 hist_pc[8] = {0}, hist_fc[8] = {0}; /* k: 1, 3, 7, other k < 35, 35-99, 100-399, 400-4095, >= 4096 */
    fac_t f;
    for (u64 A = LO - LO % SEG; A <= HI; A += SEG) {
        /* prime sieve on [A, A+SEG) */
        memset(comp, 0, SEG);
        for (u32 i = 0; i < n_base; i++) {
            u64 q = base_primes[i];
            if (q * q >= A + SEG) break;
            u64 s = (A + q - 1) / q * q;
            if (s < q * q) s = q * q;
            for (u64 j = s; j < A + SEG; j += q) comp[j - A] = 1;
        }
        /* for x in [x0, x0 + nx): the list of its prime factors q with q^2 <= x0 + nx (any remaining cofactor is prime) */
        u64 x0 = A / (u64)M;
        memset(pcnt, 0, nx);
        for (u32 i = 0; i < n_base; i++) {
            u64 q = base_primes[i];
            if (q * q >= x0 + nx) break;
            u64 s = (x0 + q - 1) / q * q;
            if (s == 0) s = q;
            for (u64 j = s; j < x0 + nx; j += q) {
                u64 t = j - x0;
                if (pcnt[t] >= MAXL) die("prime list overflow");
                pl[t * MAXL + pcnt[t]++] = (u32)q;
            }
        }
        for (u64 off = 0; off < SEG; off++) {
            u64 p = A + off;
            if (p < LO || p > HI || p < 3 || !(p & 1) || comp[off]) continue;
            if (mord && !in_mordell(p)) continue;
            nprimes++;
            u32 k0 = (u32)((M - p % M) % M);
            if (k0 == 0) k0 = (u32)M;
            u32 lpc = 0, lfc = 0;
            if (k0 == 1) {
                ntrivial++;
                lpc = lfc = 1;
            }
            u64 klim = 2 * p < KFAST ? 2 * p : KFAST;
            for (u32 k = k0; !lpc && k <= klim; k += (u32)M) {
                u64 x = (p + k) / (u64)M;
                /* factor via the stored prime list */
                f.n = 0;
                u64 y = x, t = x - x0;
                for (u32 i = 0; i < pcnt[t]; i++) {
                    u64 q = pl[t * MAXL + i];
                    while (y % q == 0) {
                        fac_add(&f, q);
                        y /= q;
                    }
                }
                if (y > 1) fac_add(&f, y);
                cellres_t c = eval_cell(&f, p, k, 0);
                if (c.fc && !lfc) lfc = k;
                if (c.pc) lpc = k;
            }
            if (!lpc) {
                /* slow path, exhaustive */
                nslow++;
                u64 kl = 2 * p < KPC ? 2 * p : KPC;
                u32 lhit = 0;
                for (u64 k = k0; k <= kl; k += (u64)M) {
                    factor_trial((p + k) / (u64)M, &f);
                    cellres_t c = eval_cell(&f, p, (u32)k, lhit == 0);
                    if (c.hit && !lhit) lhit = (u32)k;
                    if (c.fc && !lfc) lfc = (u32)k;
                    if (c.pc) {
                        lpc = (u32)k;
                        break;
                    }
                }
                if (!lpc) {
                    npczero++;
                    if (!lfc) {
                        u64 kl2 = 2 * p < KFC ? 2 * p : KFC;
                        for (u64 k = k0; k <= kl2; k += (u64)M) {
                            factor_trial((p + k) / (u64)M, &f);
                            cellres_t c = eval_cell(&f, p, (u32)k, lhit == 0);
                            if (c.hit && !lhit) lhit = (u32)k;
                            if (c.fc) {
                                lfc = (u32)k;
                                break;
                            }
                        }
                    }
                    if (!lfc) {
                        nfczero++;
                        printf("FCZERO p=%" PRIu64 " (mod 840: %d) least hit k=%u (0 = none found in the scanned range)\n", p,
                               (int)(p % 840), lhit);
                    } else
                        printf("PCZERO p=%" PRIu64 " (mod 840: %d) least FC k=%u least hit k=%u\n", p, (int)(p % 840), lfc, lhit);
                    fflush(stdout);
                }
            }
            if (lpc > maxpc) maxpc = lpc, maxpc_p = p;
            if (lfc > maxfc) {
                maxfc = lfc, maxfc_p = p;
                if (lfc >= 60) printf("record least FC k=%u at p=%" PRIu64 "\n", lfc, p);
            }
            for (int w = 0; w < 2; w++) {
                u32 v = w ? lfc : lpc;
                u64 *h = w ? hist_fc : hist_pc;
                if (!v) continue;
                int b = v == 1 ? 0 : v == 3 ? 1 : v == 7 ? 2 : v < 35 ? 3 : v < 100 ? 4 : v < 400 ? 5 : v < 4096 ? 6 : 7;
                h[b]++;
            }
        }
    }
    printf("SUMMARY M=%d [%" PRIu64 ", %" PRIu64 "] class=%s: primes=%" PRIu64 " (k=1 trivial: %" PRIu64 "), slow-path primes=%" PRIu64
           ", PC-zero=%" PRIu64 ", FC-zero=%" PRIu64 ", max least PC k=%u at p=%" PRIu64 ", max least FC k=%u at p=%" PRIu64 "\n",
           M, LO, HI, mord ? "mordell" : "all", nprimes, ntrivial, nslow, npczero, nfczero, maxpc, maxpc_p, maxfc, maxfc_p);
    printf("HIST least PC k [%s]:", M == 4 ? "1, 3, 7, 11-31, 35-99, 100-399, 400-4095, >=4096"
                                           : "1, 3, 7, other k < 35, 35-99, 100-399, 400-4095, >=4096");
    for (int i = 0; i < 8; i++) printf(" %" PRIu64, hist_pc[i]);
    printf("\nHIST least FC k [same bins]:");
    for (int i = 0; i < 8; i++) printf(" %" PRIu64, hist_fc[i]);
    printf("\n");
    free(pl);
    free(pcnt);
    free(comp);
    return 0;
}

/* ---------------- list ---------------- */
static int cmd_list(int M, u32 KMAX) {
    init_phi(KMAX + 8);
    init_base(70000);
    char line[256];
    fac_t f;
    u64 n = 0, nopc = 0, nofc = 0, nohit = 0;
    u32 mx[3] = {0, 0, 0};
    u64 mxp[3] = {0, 0, 0};
    while (fgets(line, sizeof line, stdin)) {
        if (line[0] == '#' || line[0] == '\n') continue;
        char *end;
        u64 p = strtoull(line, &end, 10);
        while (*end == ' ' || *end == '\r' || *end == '\n') end++;
        if (end == line || *end) die("list: malformed input line");
        if (p < 3 || p >= ((u64)1 << 62) || !is_prime64(p)) die("list: input is not an odd prime below 2^62");
        n++;
        u32 k0 = (u32)((M - p % M) % M);
        if (k0 == 0) k0 = (u32)M;
        u32 lhit = 0, lfc = 0, lpc = 0;
        u64 klim = 2 * p < KMAX ? 2 * p : KMAX;
        for (u64 k = k0; k <= klim && !lpc; k += (u64)M) {
            factor_general((p + k) / (u64)M, &f);
            cellres_t c = eval_cell(&f, p, (u32)k, lhit == 0);
            if (c.hit && !lhit) lhit = (u32)k;
            if (c.fc && !lfc) lfc = (u32)k;
            if (c.pc) lpc = (u32)k;
        }
        u64 q = 3; /* least odd prime non-residue (Euler) */
        for (;; q += 2) {
            if (!is_prime64(q) || p % q == 0) continue;
            if (powmod(q % p, (p - 1) / 2, p) == p - 1) break;
        }
        printf("p=%" PRIu64 " mod840=%d n_odd=%" PRIu64 " least_hit=%u least_FC=%u least_PC=%u\n", p, (int)(p % 840), q, lhit, lfc, lpc);
        u32 v[3] = {lhit, lfc, lpc};
        nohit += !lhit, nofc += !lfc, nopc += !lpc;
        for (int i = 0; i < 3; i++)
            if (v[i] > mx[i]) mx[i] = v[i], mxp[i] = p;
    }
    printf("SUMMARY list M=%d KMAX=%u: primes=%" PRIu64 ", no hit=%" PRIu64 ", no FC=%" PRIu64 ", no PC=%" PRIu64
           " (within k <= KMAX); max least hit k=%u at %" PRIu64 ", max least FC k=%u at %" PRIu64 ", max least PC k=%u at %" PRIu64 "\n",
           M, KMAX, n, nohit, nofc, nopc, mx[0], mxp[0], mx[1], mxp[1], mx[2], mxp[2]);
    return 0;
}

/* ---------------- lqnr ---------------- */
static int cmd_lqnr(u64 LO, u64 HI, u32 Y) {
    if (Y < 17 || Y >= 512) die("lqnr: Y must satisfy 17 <= Y < 512");
    if (LO > HI || HI > ((u64)1 << 62)) die("lqnr: bad range");
    /* wheel W = 8*3*5*7*11*13*17, classes == 1 (mod 8) and nonzero squares mod each wheel prime */
    static const u32 wp[6] = {3, 5, 7, 11, 13, 17};
    const u64 W = 8ULL * 3 * 5 * 7 * 11 * 13 * 17;
    u32 *cls = malloc(sizeof(u32) * 4096);
    u32 nc = 0;
    for (u64 r = 1; r < W; r += 8) {
        int ok = 1;
        for (int i = 0; i < 6 && ok; i++) {
            u32 q = wp[i], a = (u32)(r % q);
            int sq = 0;
            for (u32 t = 1; t < q; t++)
                if (t * t % q == a) sq = 1;
            ok = sq;
        }
        if (ok) cls[nc++] = (u32)r;
    }
    init_base(Y + 2);
    u32 qs[64], nq = 0;
    static unsigned char isqr[64][512];
    for (u32 i = 0; i < n_base; i++) {
        u32 q = base_primes[i];
        if (q <= 17 || q > Y) continue;
        if (nq >= 64 || q >= 512) die("Y too large");
        memset(isqr[nq], 0, 512);
        for (u32 t = 1; t < q; t++) isqr[nq][t * t % q] = 1;
        qs[nq++] = q;
    }
    u32 *cq = malloc(sizeof(u32) * nc * (nq ? nq : 1));
    for (u32 c = 0; c < nc; c++)
        for (u32 i = 0; i < nq; i++) cq[c * nq + i] = cls[c] % qs[i];
    u64 cnt = 0;
    u32 bq[64], wq[64];
    u64 B = LO - LO % W;
    for (u32 i = 0; i < nq; i++) bq[i] = (u32)(B % qs[i]), wq[i] = (u32)(W % qs[i]);
    for (; B <= HI; B += W) {
        for (u32 c = 0; c < nc; c++) {
            u32 i = 0;
            const u32 *cc = cq + (size_t)c * nq;
            for (; i < nq; i++) {
                u32 r = bq[i] + cc[i];
                if (r >= qs[i]) r -= qs[i];
                if (!isqr[i][r]) break;
            }
            if (i < nq) continue;
            u64 p = B + cls[c];
            if (p < LO || p > HI || !is_prime64(p)) continue;
            printf("%" PRIu64 "\n", p);
            cnt++;
        }
        for (u32 i = 0; i < nq; i++) {
            bq[i] += wq[i];
            if (bq[i] >= qs[i]) bq[i] -= qs[i];
        }
    }
    printf("# lqnr [%" PRIu64 ", %" PRIu64 "] Y=%u: %" PRIu64 " primes p == 1 (mod 8) with all primes <= Y quadratic residues\n", LO, HI, Y, cnt);
    free(cls);
    free(cq);
    return 0;
}

/* ---------------- count ---------------- */
static int cmd_count(int M, u64 LO, u64 HI, u32 KMAX, int mord) {
    if (LO > HI || HI > 1200000000000ULL) die("count: bad range");
    init_phi(KMAX + 8);
    u32 blim = 2;
    while ((u64)blim * blim <= HI + KMAX) blim++;
    init_base(blim + 16);
    fac_t f;
    u64 nprimes = 0, hist[12] = {0};
    u64 summ[3] = {0, 0, 0};
    u64 first_eq = 0, first_fc_later = 0, first_none = 0;
    const u64 SEG = (u64)1 << 22;
    char *comp = malloc(SEG);
    for (u64 A = LO - LO % SEG; A <= HI; A += SEG) {
        memset(comp, 0, SEG);
        for (u32 i = 0; i < n_base; i++) {
            u64 q = base_primes[i];
            if (q * q >= A + SEG) break;
            u64 s = (A + q - 1) / q * q;
            if (s < q * q) s = q * q;
            for (u64 j = s; j < A + SEG; j += q) comp[j - A] = 1;
        }
        for (u64 off = 0; off < SEG; off++) {
            u64 p = A + off;
            if (p < LO || p > HI || p < 3 || !(p & 1) || comp[off]) continue;
            if (p % (u64)M != (u64)M - 3 && M == 4) continue; /* numerator 4: only p == 1 (mod 4) */
            if (mord && !in_mordell(p)) continue;
            nprimes++;
            u32 k0 = (u32)((M - p % M) % M);
            if (k0 == 0) k0 = (u32)M;
            u32 nfc = 0, npc = 0, nhit = 0, lhit = 0, lfc = 0;
            u64 klim = 2 * p < KMAX ? 2 * p : KMAX;
            for (u64 k = k0; k <= klim; k += (u64)M) {
                factor_trial((p + k) / (u64)M, &f);
                cellres_t c = eval_cell(&f, p, (u32)k, 1);
                nfc += c.fc, npc += c.pc, nhit += c.hit;
                if (c.hit && !lhit) lhit = (u32)k;
                if (c.fc && !lfc) lfc = (u32)k;
            }
            if (!lfc) first_none++;
            else if (lfc == lhit) first_eq++;
            else first_fc_later++;
            summ[0] += nhit, summ[1] += nfc, summ[2] += npc;
            hist[nfc < 11 ? nfc : 11]++;
            if (nfc <= 3) printf("POOR p=%" PRIu64 " (mod 840: %d): FC cells=%u PC cells=%u hits=%u (k <= %u)\n", p, (int)(p % 840), nfc, npc, nhit, KMAX);
        }
    }
    printf("SUMMARY count M=%d [%" PRIu64 ", %" PRIu64 "] KMAX=%u class=%s: primes=%" PRIu64 ", total hits=%" PRIu64 ", FC cells=%" PRIu64
           ", PC cells=%" PRIu64 "\nHIST number of FC cells per prime [0..10, >=11]:",
           M, LO, HI, KMAX, mord ? "mordell" : "all(p==1 mod 4 for M=4)", nprimes, summ[0], summ[1], summ[2]);
    for (int i = 0; i < 12; i++) printf(" %" PRIu64, hist[i]);
    printf("\nFIRST: the least hit cell is an FC cell at %" PRIu64 " primes; the least FC cell comes later at %" PRIu64
           "; no FC cell with k <= KMAX at %" PRIu64 "\n",
           first_eq, first_fc_later, first_none);
    free(comp);
    return 0;
}

static u64 parse_u64(const char *s) {
    /* digits, or <digits>e<digits>; anything else is rejected */
    if (*s < '0' || *s > '9') die("bad integer argument");
    char *end;
    u64 v = strtoull(s, &end, 10);
    if (*end == 'e' || *end == 'E') {
        if (end[1] < '0' || end[1] > '9') die("bad integer argument");
        long e = strtol(end + 1, &end, 10);
        for (long i = 0; i < e; i++) {
            if (v > UINT64_MAX / 10) die("limit overflow");
            v *= 10;
        }
    }
    if (*end) die("bad integer argument");
    return v;
}
static u32 parse_kmax(const char *s) {
    u64 v = parse_u64(s);
    if (v < 3 || v > 100000000ULL) die("KMAX must be in [3, 1e8]");
    return (u32)v;
}

int main(int argc, char **argv) {
    if (argc < 2) die("usage: see source header");
    if (!strcmp(argv[1], "census") && argc == 6) {
        int M = atoi(argv[2]);
        if (M != 4 && M != 8) die("M must be 4 or 8");
        if (strcmp(argv[5], "all") && strcmp(argv[5], "mordell")) die("class must be all or mordell");
        return cmd_census(M, parse_u64(argv[3]), parse_u64(argv[4]), !strcmp(argv[5], "mordell"));
    }
    if (!strcmp(argv[1], "list") && argc == 4) {
        int M = atoi(argv[2]);
        if (M != 4 && M != 8) die("M must be 4 or 8");
        return cmd_list(M, parse_kmax(argv[3]));
    }
    if (!strcmp(argv[1], "lqnr") && argc == 5) {
        u64 Y = parse_u64(argv[4]);
        if (Y >= 512) die("lqnr: Y must satisfy 17 <= Y < 512");
        return cmd_lqnr(parse_u64(argv[2]), parse_u64(argv[3]), (u32)Y);
    }
    if (!strcmp(argv[1], "count") && argc == 7) {
        int M = atoi(argv[2]);
        if (M != 4 && M != 8) die("M must be 4 or 8");
        if (strcmp(argv[6], "all") && strcmp(argv[6], "mordell")) die("class must be all or mordell");
        return cmd_count(M, parse_u64(argv[3]), parse_u64(argv[4]), parse_kmax(argv[5]), !strcmp(argv[6], "mordell"));
    }
    die("usage: see source header");
    return 2;
}
