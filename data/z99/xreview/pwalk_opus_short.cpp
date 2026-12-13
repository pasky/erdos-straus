// Independent short-walk enumerator for z99 DESCENT §2 (Opus reviewer, written before reading author scripts).
//
// Stop data at T=5^i (scaled integers): beta in {1,5}, alpha=5/beta, D=beta-alpha,
//   (1)  m x^2 + 85 R^2 + 5 e T^2 = 17 m H x R
//   (1b) e C = 17 beta H R - D x,        C>=1
//   (2)  e A = D m H x + 16 beta R,      A != 0 (A>0 iff beta=5)
//   stop: 2x <= 17 H R, 10 R <= m H x.
// Derived (reviewer's own derivation, see REVIEW_DESCENT_OPUS2.md):
//   17 alpha A R = D u - 80 T^2,  u = m x C,  e (u - 5 beta T^2) = m alpha x^2 + 85 beta R^2,
//   u <= 425 T^2/6,  |A| R <= 10 T^2,  4|m  =>  16 | A R,  e==3 mod 4 => R odd => 16 | A.
// Enumeration order (different from the note): R odd, A=±16A', u determined by (R,A);
// then all factorizations u = x * m * C (4|m, 17 ∤ m x); test g | m alpha x^2 + 85 beta R^2.
// Survivors: full exact GMP check of every condition, then EXACT rational reversal (both last
// moves) and test whether R0/T0 is a power of 17 (any L), plus residue stats mod 17 and 17^5.
//
// usage: pwalk_opus_short i beta [stopsfile]
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cstring>
#include <vector>
#include <gmp.h>
typedef unsigned long long u64;
typedef long long i64;

static uint16_t *spf; static u64 SMAX;
static void sieve(u64 n){
  SMAX=n; spf=(uint16_t*)calloc(n+1,sizeof(uint16_t)); if(!spf){fprintf(stderr,"oom\n");exit(2);}
  for(u64 p=2;p*p<=n;p++) if(!spf[p]) for(u64 k=p*p;k<=n;k+=p) if(!spf[k]) spf[k]=(uint16_t)p;
}
static int fac(u64 n, u64*P, int*E){ // n>=1, n<=SMAX
  int k=0;
  while(n>1){ u64 p=spf[n]?spf[n]:n; int c=0; while(n%p==0){n/=p;c++;}
    // primes may be emitted out of order only if spf is weird; merge anyway
    int j; for(j=0;j<k;j++) if(P[j]==p){E[j]+=c;break;} if(j==k){P[k]=p;E[k]=c;k++;} }
  return k;
}

static int I, BETA, ALPHA, D; static u64 T, T2;
static u64 cnt_pairs=0, cnt_tuples=0, cnt_eint=0, cnt_stops=0, cnt_paths=0, cnt_m17=0, cnt_m17_5=0, cnt_pow17=0, cnt_hits=0, cnt_genuine=0;
static u64 cnt_C5=0, cnt_u20=0, cnt_m17_C5=0, cnt_m17_5_C5=0; static int curC5=0;
static FILE* sf=nullptr;

// state for the current (R,A,u)
static u64 cR, cu, cg, c0; static i64 cA;
static u64 P[32]; static int E[32]; static int np;
static int ex[32];

static void full_check(u64 x, u64 m);

static void enum_m(int j, u64 m, u64 x, u64 rx){
  if(j==np){
    cnt_tuples++;
    if((( (m%cg)*rx + c0) % cg)==0) full_check(x,m);
    return;
  }
  int avail=E[j]-ex[j];
  if(P[j]==17){ enum_m(j+1,m,x,rx); return; }
  int lo = (P[j]==2)?2:0;
  u64 mm=m; for(int t=0;t<lo;t++) mm*=P[j];
  for(int f=lo; f<=avail; f++){ enum_m(j+1,mm,x,rx); mm*=P[j]; }
}
static void enum_x(int j, u64 x){
  if(j==np){
    // need at least 2 factors of 2 left for m
    for(int t=0;t<np;t++) if(P[t]==2 && E[t]-ex[t]<2) return;
    u64 rx = ((ALPHA*(x%cg))%cg) * (x%cg) % cg;
    enum_m(0,1,x,rx); return;
  }
  if(P[j]==17){ ex[j]=0; enum_x(j+1,x); return; }
  u64 xx=x; for(int f=0; f<=E[j]; f++){ ex[j]=f; enum_x(j+1,xx); xx*=P[j]; }
  ex[j]=0;
}

static mpz_t z_e,z_C,z_H,z_t1,z_t2,z_m,z_x,z_R,z_T,z_K,z_A, rx_,rR_,rT_,z_B,z_a,z_b,z_tmp,z_p17;

// forward walk from (x,R,T,beta) unscaled-positive; returns number of Y moves and final state
static int forward(mpz_t x0, mpz_t R0, mpz_t T0, int beta0, mpz_t m, mpz_t H, int maxmoves, mpz_t xs, mpz_t Rs, mpz_t Ts, int*betas, int* nmoves){
  mpz_t x,R,T,l,r; mpz_inits(x,R,T,l,r,NULL); mpz_set(x,x0); mpz_set(R,R0); mpz_set(T,T0); int beta=beta0; int ny=0, nm=0;
  for(;nm<maxmoves;){
    // X test 2x > 17 H R
    mpz_mul_ui(l,x,2); mpz_mul(r,H,R); mpz_mul_ui(r,r,17);
    int xt = mpz_cmp(l,r)>0;
    mpz_mul_ui(l,R,10); mpz_mul(r,m,H); mpz_mul(r,r,x);
    int yt = mpz_cmp(l,r)>0;
    if(xt&&yt){ fprintf(stderr,"BOTH TESTS\n"); exit(3);}    
    if(xt){ mpz_mul(r,H,R); mpz_mul_ui(r,r,17); mpz_sub(x,r,x); beta=5/beta; nm++; }
    else if(yt){ mpz_mul(r,m,H); mpz_mul(r,r,x); mpz_mul_ui(l,R,5); mpz_sub(R,r,l); mpz_mul_ui(x,x,5); mpz_mul_ui(T,T,5); beta=5/beta; nm++; ny++; }
    else break;
  }
  mpz_set(xs,x); mpz_set(Rs,R); mpz_set(Ts,T); *betas=beta; *nmoves=nm;
  mpz_clears(x,R,T,l,r,NULL); return ny;
}

static void reverse_and_test(u64 x, u64 R, u64 m, int beta){
  // mpz z_H, z_e already set
  int opts = (I==0)?1:2;
  for(int lastY=0; lastY<opts; lastY++){
    mpz_set_ui(rx_,x); mpz_set_ui(rR_,R); mpz_set(rT_,z_T); int b=beta;
    int ny=0; int doY = (I==0)?0:(lastY?1:0); int nX=0;
    if(I>0){
      int moves = lastY ? 2*I-1 : 2*I;
      for(int s=0;s<moves;s++){
        if(doY){ // projective Y: (5x, mHx-5R, 5T)
          mpz_mul(z_t1,z_m,z_H); mpz_mul(z_t1,z_t1,rx_); mpz_mul_ui(z_t2,rR_,5); mpz_sub(rR_,z_t1,z_t2);
          mpz_mul_ui(rx_,rx_,5); mpz_mul_ui(rT_,rT_,5); ny++;
        } else { mpz_mul(z_t1,z_H,rR_); mpz_mul_ui(z_t1,z_t1,17); mpz_sub(rx_,z_t1,rx_); nX++; }
        b=5/b; doY=!doY;
      }
    }
    cnt_paths++;
    if(ny!=I){fprintf(stderr,"ny mismatch\n");exit(4);}    
    // positivity of reversed point (all genuine points are positive)
    int pos = mpz_sgn(rx_)>0 && mpz_sgn(rR_)>0;
    if(mpz_divisible_ui_p(rR_,17)){ cnt_m17++; if(curC5) cnt_m17_C5++; }
    if(mpz_divisible_p(rR_,z_p17)){ cnt_m17_5++; if(curC5) cnt_m17_5_C5++; }
    // exact: R0/T0 a power of 17?
    if(pos && mpz_divisible_p(rR_,rT_)){
      mpz_divexact(z_B,rR_,rT_); mpz_set(z_tmp,z_B); int L1=0; while(mpz_divisible_ui_p(z_tmp,17)){mpz_divexact_ui(z_tmp,z_tmp,17);L1++;}
      if(mpz_cmp_ui(z_tmp,1)==0){
        cnt_pow17++;
        gmp_printf("POW17 i=%d beta_stop=%d lastY=%d L=%d x=%llu R=%llu m=%llu H=%Zd e=%Zd beta0=%d\n",I,beta,lastY,L1+1,x,R,m,z_H,z_e,b);
        // full hit test
        int p=b, q=5/b; mpz_mul_ui(z_t1,rT_,p);
        if(mpz_divisible_p(rx_,z_t1)){
          mpz_divexact(z_a,rx_,z_t1);
          mpz_mul(z_t2,z_B,z_H); mpz_mul_ui(z_t2,z_t2,17); mpz_submul_ui(z_t2,z_a,p);
          if(mpz_sgn(z_t2)>0 && mpz_divisible_ui_p(z_t2,q)){
            mpz_divexact_ui(z_b,z_t2,q);
            mpz_mul(z_t1,z_a,z_b); mpz_mul(z_t1,z_t1,z_m); mpz_mul(z_t2,z_B,z_B); mpz_mul_ui(z_t2,z_t2,17); mpz_add(z_t2,z_t2,z_e);
            mpz_add(z_tmp,z_a,z_b);
            if(mpz_cmp(z_t1,z_t2)==0 && mpz_divisible_p(z_tmp,z_e)){
              cnt_hits++; gmp_printf("HIT L=%d a=%Zd b=%Zd m=%llu e=%Zd p=%d\n",L1+1,z_a,z_b,m,z_e,p);
            }
          }
        }
      }
    }
    // consistency: forward walk from reversed start reproduces this stop with I Y-moves?
    if(pos){
      mpz_t xs,Rs,Ts; mpz_inits(xs,Rs,Ts,NULL); int bs,nm;
      int ny2=forward(rx_,rR_,rT_,b,z_m,z_H,4*I+4,xs,Rs,Ts,&bs,&nm);
      // compare projectively: xs*T == x*Ts etc.
      mpz_mul(z_t1,xs,z_T); mpz_mul_ui(z_t2,Ts,x); int okx=mpz_cmp(z_t1,z_t2)==0;
      mpz_mul(z_t1,Rs,z_T); mpz_mul_ui(z_t2,Ts,R); int okR=mpz_cmp(z_t1,z_t2)==0;
      if(ny2==I && okx && okR && bs==beta) cnt_genuine++;
      mpz_clears(xs,Rs,Ts,NULL);
    }
  }
}

static void full_check(u64 x, u64 m){
  cnt_eint++;
  // e = (alpha m x^2 + 85 beta R^2)/g
  mpz_set_ui(z_m,m); mpz_set_ui(z_x,x); mpz_set_ui(z_R,cR);
  mpz_mul(z_t1,z_x,z_x); mpz_mul(z_t1,z_t1,z_m); mpz_mul_ui(z_t1,z_t1,ALPHA);
  mpz_mul(z_t2,z_R,z_R); mpz_mul_ui(z_t2,z_t2,85*BETA); mpz_add(z_t1,z_t1,z_t2);
  if(!mpz_divisible_ui_p(z_t1,cg)){fprintf(stderr,"filter bug\n");exit(5);}
  mpz_divexact_ui(z_e,z_t1,cg);
  u64 C = cu/(x*m); if(C*x*m!=cu){fprintf(stderr,"C bug\n");exit(6);}  
  mpz_set_ui(z_C,C);
  // H = (eC + D x)/(17 beta R)
  mpz_mul(z_t1,z_e,z_C); if(D>0) mpz_add_ui(z_t1,z_t1,(u64)D*x); else mpz_sub_ui(z_t1,z_t1,(u64)(-D)*x);
  if(mpz_sgn(z_t1)<=0) return;
  if(!mpz_divisible_ui_p(z_t1,17ULL*BETA*cR)) return;
  mpz_divexact_ui(z_H,z_t1,17ULL*BETA*cR);
  // (1)
  mpz_mul(z_t1,z_x,z_x); mpz_mul(z_t1,z_t1,z_m); mpz_mul(z_t2,z_R,z_R); mpz_mul_ui(z_t2,z_t2,85); mpz_add(z_t1,z_t1,z_t2);
  mpz_mul(z_t2,z_T,z_T); mpz_mul(z_t2,z_t2,z_e); mpz_mul_ui(z_t2,z_t2,5); mpz_add(z_t1,z_t1,z_t2);
  mpz_mul(z_t2,z_m,z_H); mpz_mul(z_t2,z_t2,z_x); mpz_mul(z_t2,z_t2,z_R); mpz_mul_ui(z_t2,z_t2,17);
  if(mpz_cmp(z_t1,z_t2)!=0) return;
  // (2): e A == D m H x + 16 beta R
  mpz_mul(z_t1,z_m,z_H); mpz_mul(z_t1,z_t1,z_x); mpz_mul_si(z_t1,z_t1,D); mpz_add_ui(z_t1,z_t1,16ULL*BETA*cR);
  mpz_mul_si(z_t2,z_e,cA); if(mpz_cmp(z_t1,z_t2)!=0) return;
  // stop conditions
  mpz_mul(z_t1,z_H,z_R); mpz_mul_ui(z_t1,z_t1,17); if(mpz_cmp_ui(z_t1,2*x)<0) return;
  mpz_mul(z_t1,z_m,z_H); mpz_mul(z_t1,z_t1,z_x); if(mpz_cmp_ui(z_t1,10*cR)<0) return;
  // unit / congruence conditions
  if(mpz_fdiv_ui(z_e,4)!=3) return;
  if(mpz_divisible_ui_p(z_e,17)) return;
  if(x%17==0 || m%17==0) return;
  mpz_gcd(z_t1,z_e,z_H); if(mpz_cmp_ui(z_t1,1)!=0) return;
  mpz_mul(z_K,z_H,z_H); mpz_mul(z_K,z_K,z_m); mpz_mul_ui(z_K,z_K,17); mpz_add_ui(z_K,z_K,16);
  if(!mpz_divisible_p(z_K,z_e)) return;
  cnt_stops++;
  curC5 = (C%5==0);
  if(C%5==0) cnt_C5++;
  if(cu%20==0) cnt_u20++;
  if(sf) gmp_fprintf(sf,"%d %d %llu %llu %llu %Zd %Zd %llu %lld %llu\n",I,BETA,x,cR,m,z_H,z_e,C,cA,cu);
  reverse_and_test(x,cR,m,BETA);
}

int main(int argc,char**argv){
  if(argc<3){fprintf(stderr,"usage: i beta [stopsfile]\n");return 1;}
  I=atoi(argv[1]); BETA=atoi(argv[2]); ALPHA=5/BETA; D=BETA-ALPHA;
  if(!(BETA==1||BETA==5)) return 1;
  if(argc>3){ sf=fopen(argv[3],"w"); }
  T=1; for(int k=0;k<I;k++) T*=5; T2=T*T;
  u64 UMAX = (425*T2)/6;           // u <= 425 T^2/6
  sieve(UMAX/4+1);
  mpz_inits(z_e,z_C,z_H,z_t1,z_t2,z_m,z_x,z_R,z_T,z_K,z_A,rx_,rR_,rT_,z_B,z_a,z_b,z_tmp,z_p17,NULL);
  mpz_set_ui(z_T,T); mpz_ui_pow_ui(z_p17,17,5);
  u64 Rmax = (10*T2)/16;
  for(u64 R=1; R<=Rmax; R+=2){
    u64 Apmax = (10*T2)/(16*R);
    u64 Apmin;
    if(BETA==5){ // u = 20T^2 + 68 A' R, need u > 25 T^2, u<=UMAX
      Apmin = (5*T2)/(68*R)+1; u64 cap=(UMAX-20*T2)/(68*R); if(cap<Apmax) Apmax=cap;
    } else {     // u = 340 A' R - 20 T^2, need u > 5T^2
      Apmin = (25*T2)/(340*R)+1; u64 cap=(UMAX+20*T2)/(340*R); if(cap<Apmax) Apmax=cap;
    }
    for(u64 Ap=Apmin; Ap<=Apmax; Ap++){
      u64 u; i64 A;
      if(BETA==5){ u=20*T2+68*Ap*R; A=16*(i64)Ap; }
      else { u=340*Ap*R-20*T2; A=-16*(i64)Ap; }
      // sanity: 17 alpha A R == D u - 80 T^2
      if((i64)(17*ALPHA)*A*(i64)R != (i64)D*(i64)u - 80*(i64)T2){fprintf(stderr,"u identity\n");return 7;}
      if(u<=5ULL*BETA*T2 || u>UMAX){fprintf(stderr,"range\n");return 8;}
      cnt_pairs++;
      cR=R; cu=u; cA=A; cg=u-5ULL*BETA*T2;
      c0 = (unsigned __int128)(85ULL*BETA) * R % cg * R % cg;
      if(u%4){fprintf(stderr,"u mod 4\n");return 9;}
      np=fac(u/4,P,E);
      int j2=-1; for(int t=0;t<np;t++) if(P[t]==2) j2=t;
      if(j2<0){P[np]=2;E[np]=2;np++;} else E[j2]+=2;
      memset(ex,0,sizeof(ex));
      enum_x(0,1);
    }
  }
  printf("i=%d T=%llu beta=%d pairs=%llu tuples=%llu e_integral=%llu stops=%llu (C%%5==0:%llu u%%20==0:%llu) paths=%llu genuine_paths=%llu R0%%17==0:%llu R0%%17^5==0:%llu R0/T0=17^k:%llu HITS=%llu | among C%%5==0 stops: R0%%17==0:%llu R0%%17^5==0:%llu\n",
    I,T,BETA,cnt_pairs,cnt_tuples,cnt_eint,cnt_stops,cnt_C5,cnt_u20,cnt_paths,cnt_genuine,cnt_m17,cnt_m17_5,cnt_pow17,cnt_hits,cnt_m17_C5,cnt_m17_5_C5);
  if(sf) fclose(sf);
  return 0;
}
