/* FLOW R2: weighted progression sums, all ceilings in units of 10^-12.
   Mixed deliberately includes some noncoprime k,m for an upper bound. */
#include <assert.h>
#include <inttypes.h>
#include <stdint.h>
#include <stdio.h>

enum { N=131072, F=4*N };
static uint64_t phi[F+1], omega[F+1], weight[105][105];
static const uint64_t unit=1000000000000ULL;

static unsigned gcd(unsigned a, unsigned b) {
    while (b) { unsigned r=a%b; a=b; b=r; }
    return a;
}

int main(void) {
    for (unsigned j=1;j<=F;j++) phi[j]=j;
    for (unsigned j=2;j<=F;j++) if (phi[j]==j) {
        for (unsigned k=j;k<=F;k+=j) { phi[k]-=phi[k]/j; omega[k]++; }
    }
    uint64_t a=0, b=0;
    for (unsigned k=1;k<=N;k++) {
        if (gcd(4*k-1,840)>1) continue;
        uint64_t d=phi[4*k]*phi[4*k-1];
        a+=(unit*phi[gcd(4*k,840)]+d-1)/d;
    }
    for (unsigned r=0;r<105;r++) for (unsigned s=0;s<105;s++) {
        unsigned t=gcd(105,r), g=gcd(105,s*(105+r-s));
        if ((4*s*s+104)%t==0 && (r+1)%g==0) weight[r][s]=phi[8*g]*phi[t];
    }
    for (unsigned q=7;q<=N;q+=8) {
        uint64_t w = unit << (omega[q]-omega[gcd(q,105)]);
        assert(omega[q]<=6);
        for (unsigned k=1;k<=q/2;k++) {
            uint64_t z=weight[q%105][k%105];
            if (!z) continue;
            uint64_t d=4*phi[q]*phi[k]*phi[q-k];
            b+=(w*z+d-1)/d;
        }
        assert(b<unit);
    }
    printf("N %d; unit %" PRIu64 "; straight %" PRIu64 "; mixed %" PRIu64 "\n",N,unit,a,b);
    assert(a<unit*312/1000 && b<unit*28/100);
    return 0;
}
