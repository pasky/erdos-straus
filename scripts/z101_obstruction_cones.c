/* Count certified gap labels, not inputs or solutions. All parameters fixed here. */
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <inttypes.h>

#define P INT64_C(101515697684200801)
#define V (1<<27)

static int64_t inv(int64_t m) {
    int64_t a=P%m, b=m, x=1, y=0;
    while (b) {
        int64_t q=a/b, z=a-q*b, w=x-q*y;
        a=b; b=z; x=y; y=w;
    }
    assert(a==1);
    if(x<0) x+=m;
    assert((P%m)*x%m==1);
    return x;
}

/* Second direction: write pv' + vk = -r modulo p, then filter k itself.
   Signed widened intermediates keep the Bezout calculation exact. */
static uint64_t neg_inv_p(int64_t v) {
    __int128 a=P, b=v, x=0, y=1;
    while(b) {
        __int128 q=a/b, z=a-q*b, w=x-q*y;
        a=b; b=z; x=y; y=w;
    }
    x=(-x+P)%P;
    assert((v*x+1)%P==0);
    return (uint64_t)x;
}

int main(void) {
    int rs[128], n=0;
    for(int r=1;r<=128;r++) {
        int ok=1;
        for(int i=2;i*i<=r;i++) if(r%i==0) ok=0;
        if(ok) rs[n++]=r; /* includes 1 */
    }
    uint64_t count=0, check=0;
    assert((uint64_t)P < UINT64_MAX/128);
    for (int64_t v=1; v<=V; v++) {
        const int64_t a=inv(4*v);
        for(int i=0;i<n;i++) {
            int r=rs[i];
            int64_t u=(a*r+3*v)%(4*v);
            if(4*u>v && u<=v && (r==1 || v%r)) {
                count++;
                if(v<5000) {
                    __int128 z=(__int128)u*P-r;
                    assert(z%v==0 && z/v%4==3 && 4*(z/v)>P && z/v<P);
                }
            }
        }
        uint64_t c=neg_inv_p(v);
        for(int i=0;i<n;i++) {
            uint64_t k=(c*rs[i])%P;
            if(k%4==3 && 4*k>P && (rs[i]==1 || v%rs[i])) check++;
        }
        assert(check==count);
        if((v&(v-1))==0 && v>=(1<<15))
            printf("V=%" PRId64 " labels=%" PRIu64 "\n",v,count);
    }
}
