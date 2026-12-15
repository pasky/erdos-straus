/* z108 FAMILY: independent re-implementation (own code, written from the paper's Lemma "Finite computation",
   family 385 Beal paper §2) of the 2^57 search: no primitive x^i+y^j=z^k<2^57, i,j,k>=3, at most one equals 3.
   S = {1} ∪ {b^e < N : b>=2, e>=4};  T = S ∪ {b^3 : 1<=b<2^19}.  For u<=v in S, w in {u+v, v-u}: hit if w in T.
   Expected (paper): |S|=23299, |T|=546773, pairs 271433350, hits 167 (sum) / 258 (diff), primitive 0.
   Build: gcc -O2 -o /tmp/beal57 scripts/z108_family_beal57.c */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef uint64_t u64;
static int cmp(const void*a,const void*b){u64 x=*(u64*)a,y=*(u64*)b;return x<y?-1:x>y;}
static u64 gcd(u64 a,u64 b){while(b){u64 t=a%b;a=b;b=t;}return a;}
static u64 *T; static size_t nT;
static int inT(u64 w){size_t lo=0,hi=nT;while(lo<hi){size_t m=(lo+hi)/2;if(T[m]<w)lo=m+1;else hi=m;}return lo<nT&&T[lo]==w;}
int main(void){
  const u64 N=(u64)1<<57; size_t cap=1<<20, nS=0; u64 *S=malloc(cap*8);
  S[nS++]=1;
  for(u64 b=2; ; b++){ u64 p=b*b*b*b; if(p>=N || p/b/b/b!=b) break;
    for(;;){ S[nS++]=p; if(p > (N-1)/b) break; p*=b; } }
  qsort(S,nS,8,cmp); size_t k=0; for(size_t i=0;i<nS;i++) if(!k||S[i]!=S[k-1]) S[k++]=S[i]; nS=k;
  T=malloc((nS+(1<<19))*8); nT=0; for(size_t i=0;i<nS;i++) T[nT++]=S[i];
  for(u64 b=1;b<((u64)1<<19);b++) T[nT++]=b*b*b;
  qsort(T,nT,8,cmp); k=0; for(size_t i=0;i<nT;i++) if(!k||T[i]!=T[k-1]) T[k++]=T[i]; nT=k;
  u64 pairs=0,hs=0,hd=0,ps=0,pd=0;
  for(size_t j=0;j<nS;j++) for(size_t i=0;i<=j;i++){ u64 u=S[i],v=S[j]; pairs++;
    if(inT(u+v)){hs++; if(gcd(u,v)==1){ps++; printf("PRIMITIVE sum %llu %llu\n",(unsigned long long)u,(unsigned long long)v);}}
    if(v>u && inT(v-u)){hd++; if(gcd(u,v)==1){pd++; printf("PRIMITIVE diff %llu %llu\n",(unsigned long long)u,(unsigned long long)v);}} }
  printf("|S|=%zu |T|=%zu pairs=%llu sum_hits=%llu diff_hits=%llu primitive=%llu/%llu\n",nS,nT,
    (unsigned long long)pairs,(unsigned long long)hs,(unsigned long long)hd,(unsigned long long)ps,(unsigned long long)pd);
  return 0; }
