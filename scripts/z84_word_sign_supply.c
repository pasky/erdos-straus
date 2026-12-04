/* Count compatible small primes for two fixed q, not the primes p.
 * Segmented Eratosthenes on consecutive odd numbers. */
#include <assert.h>
#include <inttypes.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#define LEN 131072U
#define TOP 1000000000U
static uint8_t mark[LEN];
static uint32_t base[4000];
#ifdef EULER_AUDIT
static int jac(uint32_t a,uint32_t n){
    uint64_t x=a,y=1;
    for(uint32_t e=n/2;e;e>>=1){if(e&1)y=y*x%n;x=x*x%n;}
    assert(y==1 || y==n-1);
    return y==1?1:-1;
}
#else
static int jac(uint32_t a, uint32_t n) {
    int s=1;
    while(a){
        while(!(a&1)){a>>=1; if((n&7)==3 || (n&7)==5)s=-s;}
        if((a&3)==3 && (n&3)==3)s=-s;
        uint32_t z=n%a;n=a;a=z;
    }
    return n==1?s:0;
}
#endif
int main(void){
    const uint64_t q[2]={UINT64_C(1000000000000007243),UINT64_C(1000000000000014653)};
    uint32_t nb=0;
    for(uint32_t i=3;i*i<=TOP;i+=2){
        uint32_t j=0;
        while(j<nb && base[j]*base[j]<=i && i%base[j])++j;
        if(j==nb || base[j]*base[j]>i){assert(nb<4000);base[nb++]=i;}
    }
    uint32_t total=0,s[2]={0},odd3[2]={0};
    for(uint32_t l=1;l<TOP;l+=2*LEN){
        uint32_t u=l+2*LEN; if(u>TOP)u=TOP;
        memset(mark,0,sizeof mark);
        for(uint32_t j=0;j<nb;j++){
            uint32_t b=base[j],v=b*b;if(v>=u)break;
            if(v<l){v=l+(b-l%b)%b;if(!(v&1))v+=b;}
            for(;v<u;v+=2*b)mark[(v-l)/2]=1;
        }
        for(uint32_t i=l;i<u;i+=2)if(i>7&&!mark[(i-l)/2]){
            total++;
            for(int j=0;j<2;j++){
                /* Both branches require (-q/i)=+1 to prescribe p=-r mod i. */
                int a=jac((uint32_t)(q[j]%i),i); if(i%4==3)a=-a;
                if(a==1){s[j]++;odd3[j]+=(i%4==3);}
            }
        }
    }
    printf("primes 7<l<%u: %u\n",TOP,total);
    for(int j=0;j<2;j++)printf("q=%"PRIu64" eligible=%u of_which_3mod4=%u\n",q[j],s[j],odd3[j]);
    return 0;
}
