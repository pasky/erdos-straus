/* Independent long-walk test for z99 DESCENT §3 (Opus reviewer).
 * For each L, every (m,H) with 4|m, 17∤m, H>=1, m^6 H^11 < 320*17^(L-1)  [(4) with k=5]
 * is tested EXACTLY for an integer t>=0 with
 *     m t^2 = m (U H)^2 - 20 N - 20 e,   1 <= e <= K = 16 + 17 m H^2,
 * (identity m t^2 + 20 e = N(17 m H^2 - 20) with t = pa - qb, N = 17^(2L-1), U = 17^L).
 * Necessary condition: let Y = m(UH)^2 - 20N, th = isqrt(floor((Y-20)/m)); survivor iff m th^2 >= Y - 20K.
 * Survivors are expanded over all t in the window and fully checked (e|K, both orientations,
 * a,b positive integers, m a b = N + e, e | a+b, 17 ∤ a b c d e).
 * usage: pwalk_opus_long L0 L1
 */
#include <stdio.h>
#include <stdlib.h>
#include <gmp.h>
typedef unsigned long long u64;
int main(int argc,char**argv){
  int L0=atoi(argv[1]), L1=atoi(argv[2]);
  mpz_t U,B,N,Lam,Hp,q,UH2,Y,Z,th,t2,lo,K,e,tt,pa,a,b,s,c;
  mpz_inits(U,B,N,Lam,Hp,q,UH2,Y,Z,th,t2,lo,K,e,tt,pa,a,b,s,c,NULL);
  u64 tot=0;
  for(int L=L0;L<=L1;L++){
    mpz_ui_pow_ui(U,17,L); mpz_ui_pow_ui(B,17,L-1); mpz_mul(N,U,B);
    mpz_mul_ui(Lam,B,320);
    u64 pairs=0, surv=0, full=0;
    for(u64 H=1;;H++){
      mpz_ui_pow_ui(Hp,H,11); mpz_mul_ui(Hp,Hp,4096); /* 4^6 H^11 */
      if(mpz_cmp(Hp,Lam)>=0) break;
      mpz_ui_pow_ui(Hp,H,11);
      /* largest m with m^6 H^11 < Lam:  m^6 <= floor((Lam-1)/H^11) */
      mpz_sub_ui(q,Lam,1); mpz_fdiv_q(q,q,Hp); mpz_root(q,q,6);
      if(!mpz_fits_ulong_p(q)){fprintf(stderr,"mmax overflow\n");return 2;}
      u64 mmax=mpz_get_ui(q);
      /* sanity of the root bound */
      { mpz_t z; mpz_init(z); mpz_ui_pow_ui(z,mmax,6); mpz_mul(z,z,Hp); if(mpz_cmp(z,Lam)>=0){fprintf(stderr,"root bug\n");return 3;}
        mpz_ui_pow_ui(z,mmax+1,6); mpz_mul(z,z,Hp); if(mpz_cmp(z,Lam)<0){fprintf(stderr,"root bug2\n");return 3;} mpz_clear(z);}  
      mpz_mul_ui(UH2,U,H); mpz_mul(UH2,UH2,UH2);
      for(u64 m=4;m<=mmax;m+=4){
        if(m%17==0) continue;
        pairs++;
        mpz_mul_ui(Y,UH2,m); mpz_submul_ui(Y,N,20);           /* Y = m(UH)^2 - 20N */
        mpz_set_ui(K,H); mpz_mul_ui(K,K,H); mpz_mul_ui(K,K,17*m); mpz_add_ui(K,K,16);
        mpz_sub_ui(Z,Y,20); if(mpz_sgn(Z)<0) continue;          /* no t possible */
        mpz_fdiv_q_ui(Z,Z,m); mpz_sqrt(th,Z);
        mpz_mul(t2,th,th); mpz_mul_ui(t2,t2,m);
        mpz_mul_ui(lo,K,20); mpz_sub(lo,Y,lo);                  /* Y - 20K */
        if(mpz_cmp(t2,lo)<0) continue;
        surv++;
        /* full expansion */
        mpz_set(tt,th);
        while(mpz_sgn(tt)>=0){
          mpz_mul(t2,tt,tt); mpz_mul_ui(t2,t2,m); if(mpz_cmp(t2,lo)<0) break;
          mpz_sub(e,Y,t2);
          if(mpz_divisible_ui_p(e,20)){
            mpz_divexact_ui(e,e,20);
            gmp_printf("CAND L=%d m=%llu H=%llu t=%Zd e=%Zd\n",L,m,H,tt,e);
            if(mpz_sgn(e)>0 && mpz_divisible_p(K,e)){
              for(int p=1;p<=5;p+=4){ int qq=5/p;
                for(int sg=-1;sg<=1;sg+=2){
                  mpz_mul_ui(s,U,H); if(sg>0) mpz_add(s,s,tt); else mpz_sub(s,s,tt);
                  if(!mpz_divisible_ui_p(s,2*p)) continue; mpz_divexact_ui(a,s,2*p);
                  mpz_mul_ui(s,U,H); if(sg>0) mpz_sub(s,s,tt); else mpz_add(s,s,tt);
                  if(!mpz_divisible_ui_p(s,2*qq)) continue; mpz_divexact_ui(b,s,2*qq);
                  if(mpz_sgn(a)<=0||mpz_sgn(b)<=0) continue;
                  mpz_mul(c,a,b); mpz_mul_ui(c,c,m); mpz_sub(c,c,N); if(mpz_cmp(c,e)) continue;
                  mpz_add(c,a,b); if(!mpz_divisible_p(c,e)) continue;
                  full++; gmp_printf("HIT? L=%d p=%d a=%Zd b=%Zd m=%llu e=%Zd\n",L,p,a,b,m,e);
                }
              }
            }
          }
          mpz_sub_ui(tt,tt,1);
        }
      }
    }
    tot+=pairs;
    printf("L=%d pairs=%llu survivors=%llu fullhits=%llu\n",L,pairs,surv,full); fflush(stdout);
  }
  printf("total pairs=%llu\n",tot);
  return 0;
}
