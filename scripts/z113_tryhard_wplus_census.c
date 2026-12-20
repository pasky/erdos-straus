/* z113 TRYHARD: census of the three-line union on S(n) = {(x,y,z): xyz - x - y = n}, n == 1 (mod 4) non-square:
 *   (i) 4|z   (ii) 4|x or 4|y   (iii) 4|xz-1 or 4|yz-1        (each gives an explicit ES triple; note Lemma W+)
 * Prints every non-square n <= NMAX with no point on (i),(ii)  [expected: 105, 4545 = zeros of the campaign's U line]
 * and every n with no point on (i),(ii),(iii).  Exhaustive: quick search over small w = xz-1, then for the survivors a
 * complete enumeration of S(n) (x <= y, all divisors of n+x by trial division).
 * build: cc -O2 -o wplus_census scripts/z113_tryhard_wplus_census.c -lm ;  run: ./wplus_census NMAX [B=600]
 */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
typedef long long ll;

static int flags(ll x, ll y, ll z) {           /* bit0: on (i) or (ii); bit1: on (iii) */
    int f = 0;
    if (z % 4 == 0 || x % 4 == 0 || y % 4 == 0) f |= 1;
    if ((y * z - 1) % 4 == 0 || (x * z - 1) % 4 == 0) f |= 2;
    return f;
}

static int full(ll n) {                         /* complete enumeration, returns OR of flags */
    int f = 0;
    for (ll x = 1; x * x - 2 * x <= n; x++) {
        ll N = n + x;
        for (ll d = 1; d * d <= N; d++) {
            if (N % d) continue;
            ll w = d;
            for (int k = 0; k < 2; k++) {
                if ((w + 1) % x == 0) { ll y = N / w, z = (w + 1) / x; if (z >= 1) f |= flags(x, y, z); }
                w = N / d;
                if (w == d) break;
            }
        }
        if (f == 3) return f;
    }
    return f;
}

int main(int argc, char **argv) {
    ll NMAX = argc > 1 ? atoll(argv[1]) : 1000000;
    const ll B = argc > 2 ? atoll(argv[2]) : 600;      /* quick-search bound on x*z */
    ll tested = 0, slow = 0;
    for (ll n = 5; n <= NMAX; n += 4) {
        ll r = (ll)floor(sqrt((double)n));
        while (r * r > n) r--;
        while ((r + 1) * (r + 1) <= n) r++;
        if (r * r == n) continue;
        tested++;
        int f = 0;
        for (ll x = 1; x <= B && f != 3; x++) {
            ll N = n + x;
            for (ll z = 1; x * z <= B; z++) {
                ll w = x * z - 1;
                if (w < 1) continue;
                if (N % w == 0) { f |= flags(x, N / w, z); if (f == 3) break; }
            }
        }
        if (f != 3) { slow++; f |= full(n); }
        if (!(f & 1)) printf("no point on (i),(ii): %lld\n", n);
        if (f == 0) printf("NO POINT on (i),(ii),(iii): %lld\n", n);
    }
    printf("tested %lld non-squares n == 1 (mod 4), n <= %lld; %lld needed the complete enumeration\n", tested, NMAX, slow);
    return 0;
}
