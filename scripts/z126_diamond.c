/* DIAMOND: enumerate canonical ET tuples at the single control prime.
 * Independent of any condition on the source rectangle or the desired labels.
 * All products in these loops fit int64_t: p^2 < 4e15, and Dac <= 3p/4
 * in I; in II, 4Da^2 <= p+2a and (4Da-1)b <= p+a.
 */
#include <assert.h>
#include <inttypes.h>
#include <stdint.h>
#include <stdio.h>

typedef int64_t I;
static const I p = 62253361;

static I gcd(I a, I b) {
    while (b != 0) {
        I t = a % b;
        a = b;
        b = t;
    }
    return a;
}

static void emit(const char *type, I a, I b, I c, I D) {
    printf("%s %" PRId64 " %" PRId64 " %" PRId64 " %" PRId64 "\n", type, a, b, c, D);
}

int main(void) {
    const I xmax = 3*p/4;
    for (I a = 1; a <= xmax; ++a) {
        for (I c = 1; c*a <= xmax; ++c) {
            I num = p*a+c, step = 4*c*a;
            /* a <= b also gives a*(step*D-p) <= num. */
            I lo = p/step+1, hi = (p+num/a)/step;
            if (hi > xmax/(a*c)) hi = xmax/(a*c);
            for (I D = lo; D <= hi; ++D) {
                I den = step*D-p;
                if (num % den != 0) continue;
                I b = num/den;
                if (gcd(a,b) != 1) continue;
                assert(b >= a);
                emit("I",a,b,c,D);
            }
        }
    }
    for (I a = 1; 4*a*a <= p+2*a; ++a) {
        for (I D = 1; 4*D*a*a <= p+2*a; ++D) {
            for (I b = p/(4*D*a)+1; (4*D*a-1)*b <= p+a; ++b) {
                if (b < a || (a+b) % (4*D*a*b-p) != 0 || gcd(a,b) != 1) continue;
                emit("II",a,b,(a+b)/(4*D*a*b-p),D);
            }
        }
    }
    return ferror(stdout) ? 1 : 0;
}
