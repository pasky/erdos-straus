/* z117 CAT4: test literal modular-carry localization at the F2/F4 controls.
 * Run from repo root with data/z58/screens/star_prime_zeros.txt on stdin.
 * p <= 10^7: two tables (5p bytes); products below p^2 except Wilson (__int128).
 */
#include <assert.h>
#include <inttypes.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t mod(int64_t x, int p) { return (x % p + p) % p; }

static void screen(int p, int star_zero) {
    assert(5 <= p && p <= 10000000);
    for (int d = 2; d*d <= p; ++d) assert(p % d != 0);
    const int64_t p2 = (int64_t)p*p;
    int *inv = calloc((size_t)p, sizeof(*inv));
    unsigned char *qr = calloc((size_t)p, sizeof(*qr));
    assert(inv && qr);
    inv[1] = 1;
    for (int64_t a = 1; a <= (p-1)/2; ++a) qr[a*a%p] = 1;
    int h = 0, h8 = 0;
    int64_t factorial = 1, weighted = 0, qnr = 0;
    for (int r = 1; r < p; ++r) {
        if (r > 1) inv[r] = p - (int)((int64_t)(p/r)*inv[p%r] % p);
        int s = inv[r];
        int64_t product = (int64_t)r*s;
        assert(product % p == 1);
        int c = (int)(product/p);
        weighted += qr[r] ? c : -c;
        if (!qr[r]) qnr += c;
        factorial = (int64_t)((__int128)factorial*r % p2);
        if (c && c % 4 == 0 && (r+1) % c == 0) {
            assert((s+1) % c == 0);
            int a = (r+1)/c, b = (s+1)/c;
            assert((int64_t)c*a*b - a - b == p);
            ++h;
            h8 += (c % 8 == 0);
        }
    }
    assert((factorial + 1) % p == 0);
    int64_t W = ((factorial+1)/p) % p;
    assert(mod(weighted + 2*qnr + 2*W, p) == 0);
    if (star_zero) assert(h == 0);
    printf("%d %d %d %" PRId64 " %" PRId64 " %" PRId64 "\n",
           p, h, h8, mod(weighted,p), mod(qnr,p), W);
    free(qr);
    free(inv);
}

int main(void) {
    puts("p H H8 S QNR Wilson");
    screen(131, 0);
    screen(241, 0);
    screen(3361, 0);
    char line[512];
    int count = 0;
    while (fgets(line, sizeof(line), stdin)) {
        if (line[0] == '#') continue;
        int p = 0;
        assert(sscanf(line, "%d", &p) == 1);
        screen(p, 1);
        ++count;
    }
    assert(count == 14 && !ferror(stdin));
    return 0;
}
