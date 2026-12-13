// Long P walks. Compile with -lgmp. Exact superset test, both orientations.
#include <assert.h>
#include <stdio.h>
#include <stdlib.h>
#include <gmp.h>

typedef unsigned long Z;
static void search(Z L) {
    mpz_t B, cap, target, hpow, tmp, s2, root, rem;
    mpz_inits(B,cap,target,hpow,tmp,s2,root,rem,NULL);
    mpz_ui_pow_ui(B,17,L-1);
    mpz_mul_ui(cap,B,320); mpz_sub_ui(cap,cap,1);
    mpz_mul(target,B,B); mpz_mul_ui(target,target,340); // 20*N
    Z pairs=0, survivors=0;
    for (Z h=1;; ++h) {
        mpz_ui_pow_ui(hpow,h,11);
        mpz_fdiv_q(tmp,cap,hpow);
        mpz_root(tmp,tmp,6);
        assert(mpz_fits_ulong_p(tmp));
        Z bound=mpz_get_ui(tmp);
        if (bound<4) break;
        assert(h<1000000 && bound<10000000000UL);
        mpz_mul(s2,B,B); mpz_mul_ui(s2,s2,289*h*h); // (U*H)^2
        for (Z m=4; m<=bound; m+=4) {
            if (m%17==0) continue;
            ++pairs;
            // Any square (pa-qb)^2 is <= s2-floor(20*N/m)-1,
            // with gap <= 20*(17*h*h + 16/m) from that integer.
            mpz_fdiv_q_ui(tmp,target,m);
            mpz_sub(tmp,s2,tmp); mpz_sub_ui(tmp,tmp,1);
            mpz_sqrtrem(root,rem,tmp);
            if (mpz_cmp_ui(rem,340*h*h+80)<=0) {
                ++survivors;
                gmp_printf("candidate L=%lu m=%lu H=%lu rem=%Zd\n",L,m,h,rem);
            }
        }
    }
    printf("L=%lu pairs=%lu survivors=%lu\n",L,pairs,survivors);
    fflush(stdout);
    assert(survivors==0);
    mpz_clears(B,cap,target,hpow,tmp,s2,root,rem,NULL);
}
int main(int argc,char **argv) {
    assert(argc==3 && sizeof(Z)>=8);
    Z first=strtoul(argv[1],NULL,10),last=strtoul(argv[2],NULL,10);
    assert(17<=first && first<=last && last<=45);
    for (Z L=first; L<=last; ++L) search(L);
}
