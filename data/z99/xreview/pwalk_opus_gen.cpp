// Completeness control for the short-walk enumerator (Opus reviewer).
// Brute-force "off-power" P instances: B replaced by an arbitrary odd R (scan a, solve for R) (N=17R^2, U=17R):
//   m a b = 17 R^2 + e, p a + q b = 17 H R, e | a+b, e | K=16+17 m H^2, e==3 mod 4,
//   17 ∤ m a e, gcd(e,R)=1, {p,q}={1,5}, start x=p a <= q b (smaller root of the conic).
// Found by direct square test on the conic discriminant, NOT by the descent.
// Each instance is walked forward (independent implementation of moves X,Y); stops with
// i<=5 Y-moves are printed for membership testing against pwalk_opus_short stop dumps;
// walks with >=6 Y-moves are tested against inequality (4): m^6 H^11 < 320 R.
// usage: pwalk_opus_gen LIM MMAX HMAX MODE   (MODE 0: scan a<=LIM, solve for R; MODE 1: scan odd R<=LIM, solve for x)
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <gmp.h>
typedef unsigned long long u64; typedef __int128 i128;
static i128 isqrt128(i128 n){ if(n<0) return -1; long double d=sqrtl((long double)n); i128 s=(i128)d; while(s*s>n) s--; while((s+1)*(s+1)<=n) s++; return s; }
static u64 gcdu(u64 a,u64 b){while(b){u64 t=a%b;a=b;b=t;}return a;}
int main(int argc,char**argv){
  u64 Amax = argc>1? strtoull(argv[1],0,10):100000ULL; u64 MMAX = argc>2? strtoull(argv[2],0,10):120; u64 HMAX = argc>3? strtoull(argv[3],0,10):6; int MODE = argc>4? atoi(argv[4]):0;
  long inst=0, shortw=0, longw=0, longviol=0, c5fail=0, bothtests=0;
  mpz_t x,R,T,l,r,mm,HH,ee,C,t; mpz_inits(x,R,T,l,r,mm,HH,ee,C,t,NULL);
  for(u64 m=4;m<=MMAX;m+=4){ if(m%17==0) continue;
    u64 Hmax = HMAX;
    for(u64 H=1;H<=Hmax;H++){
      u64 K=16+17*m*H*H;
      for(u64 e=3;e<=K;e+=4){ if(K%e||e%17==0) continue;
        for(int p=1;p<=5;p+=4){ int q=5/p; int D=p-q;
          // mode 0: scan a<=Amax and solve for R;  mode 1: scan odd R<=Amax and solve for x
          u64 lim = (MODE==0)?Amax:(Amax+1)/2;
          for(u64 it=1; it<=lim; it++){
           i128 cand[2]; int nc=0; u64 a0=0;
           if(MODE==0){
            a0=it; if(a0%17==0) continue;
            i128 X=(i128)p*a0;
            i128 disc=(i128)289*m*m*H*H*X*X - (i128)340*((i128)m*X*X+(i128)5*e);
            if(disc<0) continue;
            i128 s=isqrt128(disc);
            if(s*s!=disc) continue;
            for(int sg=-1;sg<=1;sg+=2){ i128 num=(i128)17*m*H*X + sg*s; if(num>0 && num%170==0) cand[nc++]=num/170; }
           } else {
            u64 Rc=2*it-1;
            i128 disc=(i128)m*((i128)289*m*H*H*Rc*Rc - (i128)340*Rc*Rc - (i128)20*e);
            if(disc<0) continue;
            i128 s=isqrt128(disc);
            if(s*s!=disc) continue;
            i128 num=(i128)17*m*H*Rc - s; if(num<=0 || num%(2*m)) continue;
            i128 X=num/(2*m); if(X%p) continue; a0=(u64)(X/p); if(a0%17==0) continue;
            cand[nc++]=Rc;
           }
           for(int ci=0;ci<nc;ci++){
            i128 X=(i128)p*a0;
            i128 Rr=cand[ci]; if(Rr%2==0) continue; u64 R0=(u64)Rr;
            if(gcdu(e,R0)!=1) continue;
            if(2*X > (i128)17*H*R0) continue;
            i128 a=a0; i128 qb=(i128)17*H*R0-X;
            if(qb%q) continue;
            i128 b=qb/q;
            if(b<=0) continue;
            if(((a+b)%e)!=0) continue;
            if((i128)m*a*b != (i128)17*R0*R0+(i128)e){fprintf(stderr,"conic bug\n");return 2;}
            inst++;
            // forward walk with weight tracking; T scaled; beta starts at p
            mpz_set_ui(mm,m); mpz_set_ui(HH,H); mpz_set_ui(ee,e);
            mpz_set_ui(x,(u64)X); mpz_set_ui(R,R0); mpz_set_ui(T,1); int beta=p; int ny=0, nm=0;
            while(nm<200){
              mpz_mul_ui(l,x,2); mpz_mul_ui(r,R,17*H); int xt=mpz_cmp(l,r)>0;
              mpz_mul_ui(l,R,10); mpz_mul_ui(r,x,m*H); int yt=mpz_cmp(l,r)>0;
              if(xt&&yt){bothtests++;break;}
              if(xt){ mpz_mul_ui(r,R,17*H); mpz_sub(x,r,x); }
              else if(yt){ mpz_mul_ui(r,x,m*H); mpz_mul_ui(l,R,5); mpz_sub(R,r,l); mpz_mul_ui(x,x,5); mpz_mul_ui(T,T,5); ny++; }
              else break;
              beta=5/beta; nm++;
              // C integrality and positivity invariant: e C = 17 beta H R - Dcur x
              int Dc=beta-5/beta; mpz_mul_ui(C,R,17*beta*H); if(Dc>0) mpz_submul_ui(C,x,Dc); else mpz_addmul_ui(C,x,-Dc);
              if(!mpz_divisible_ui_p(C,e)||mpz_sgn(C)<=0||mpz_sgn(x)<=0||mpz_sgn(R)<=0){fprintf(stderr,"invariant fail\n");return 3;}
            }
            if(ny<=5 && nm<200){
              shortw++;
              int Dc=beta-5/beta; mpz_mul_ui(C,R,17*beta*H); if(Dc>0) mpz_submul_ui(C,x,Dc); else mpz_addmul_ui(C,x,-Dc); mpz_divexact_ui(C,C,e);
              if(ny>0 && !mpz_divisible_ui_p(C,5)) c5fail++;
              gmp_printf("STOP %d %d %Zd %Zd %llu %llu %llu  start R=%llu p=%d moves=%d\n",ny,beta,x,R,m,H,e,R0,p,nm);
            } else {
              longw++;
              // (4) with k=5: m^6 H^11 < 320 R0
              mpz_ui_pow_ui(l,m,6); mpz_ui_pow_ui(r,H,11); mpz_mul(l,l,r); mpz_set_ui(r,R0); mpz_mul_ui(r,r,320);
              if(mpz_cmp(l,r)>=0){ longviol++; printf("LONGVIOL m=%llu H=%llu e=%llu R=%llu ny=%d\n",m,H,e,R0,ny);}
            }
           }
          }
        }
      }
    }
  }
  printf("instances=%ld short(<=5Y)=%ld long(>=6Y)=%ld long_violating_(4)=%ld stops_i>0_with_5∤C=%ld bothtests=%ld\n",inst,shortw,longw,longviol,c5fail,bothtests);
  return 0;
}
