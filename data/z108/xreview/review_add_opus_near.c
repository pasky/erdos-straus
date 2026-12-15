// Independent brute force for ADD Thm E pointwise claim: at hard primes p (p mod 840 in six classes),
// any ES denominator x != p has |x-p| >= (sqrt(57/92)-o(1)) sqrt p; and x=p never a denominator.
// For x in [p-W,p+W], test 4/p-1/x = d/N (N=px) as 1/y+1/z via coprime-split criterion:
// exist coprime u,v, uv | N, d | (N/(uv))(u+v).   (different from author's (dy-N)(dz-N)=N^2 test)
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
typedef unsigned long long u64; typedef unsigned __int128 u128;
static int *spf;
static u64 g(u64 a,u64 b){while(b){u64 t=a%b;a=b;b=t;}return a;}
int main(int argc,char**argv){
  if(argc!=3) return 2;
  long P=atol(argv[1]); double Wf=atof(argv[2]);
  if(P<3 || P>3000000 || !(Wf>=0 && Wf<=4)) return 2; // bounded reviewer replay
  long M=P+4*(long)sqrt((double)P)+10;
  spf=calloc(M+1,sizeof(int));
  if(!spf) return 1;
  for(long i=2;i<=M;i++) if(!spf[i]) for(long j=i;j<=M;j+=i) if(!spf[j]) spf[j]=i;
  int hard[840]={0}; hard[1]=hard[121]=hard[169]=hard[289]=hard[361]=hard[529]=1;
  double minr=1e9; long minp=0,minx=0; long nprimes=0,nhits=0,selfhit=0;
  for(long p=3;p<=P;p+=2){ if(spf[p]!=p||!hard[p%840]) continue; nprimes++;
    long W=(long)(Wf*sqrt((double)p))+1;
    for(long x=p-W;x<=p+W;x++){ if(4*x<=p) continue;
      u64 d=4*x-p; u64 N=(u64)p*x;
      // factor N
      u64 pr[40]; int ex[40]; int k=0; long y=x;
      if(x==p){pr[k]=p;ex[k]=2;k++;} else { pr[k]=p;ex[k]=1;k++;
        while(y>1){int q=spf[y];int e=0;while(y%q==0){y/=q;e++;} pr[k]=q;ex[k]=e;k++;}}
      u64 divs[20000]; int nd=1; divs[0]=1;
      for(int i=0;i<k;i++){int cur=nd; u64 m=1; for(int e=1;e<=ex[i];e++){
        if(nd+cur>20000) return 1;
        m*=pr[i]; for(int j=0;j<cur;j++) divs[nd++]=divs[j]*m;}}
      int ok=0;
      for(int i=0;i<nd&&!ok;i++) for(int j=i;j<nd&&!ok;j++){u64 u=divs[i],v=divs[j];
        if(g(u,v)!=1) continue;
        u128 uv=(u128)u*v;
        if(N%uv) continue;
        u128 val=(u128)(N/uv)*(u+v); if(val%d==0) ok=1;}
      if(ok){ nhits++; if(x==p) selfhit++; else { double r=fabs((double)(x-p))/sqrt((double)p); if(r<minr){minr=r;minp=p;minx=x;} } }
    }}
  printf("hard primes %ld, hits within %.2f sqrt p: %ld, x=p hits %ld, min |x-p|/sqrt p = %.5f at p=%ld x=%ld (sqrt(57/92)=%.5f)\n",
    nprimes,Wf,nhits,selfhit,minr,minp,minx,sqrt(57.0/92));
}
