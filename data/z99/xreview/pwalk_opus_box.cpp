// Box brute force of stop tuples (Opus reviewer): uses ONLY the defining stop system
//   m x^2 + 85 R^2 + 5 e T^2 = 17 m H x R,  e C = 17 beta H R - D x (C>=1 integer),
//   e | K=16+17 m H^2, e==3 mod 4, 17 ∤ e m x, 2x <= 17HR, 10R <= mHx,
// none of the derived bounds (u<=425T^2/6, |A|R<=10T^2, R odd, 16|A).  Prints every stop in the box
//   4|m<=MB, H<=HB, x<=XB  at T=5^i, for comparison with pwalk_opus_short dumps.
// usage: pwalk_opus_box i MB HB XB
#include <cstdio>
#include <cstdlib>
#include <cmath>
typedef unsigned long long u64; typedef __int128 i128;
static i128 isqrt128(i128 n){ if(n<0) return -1; long double d=sqrtl((long double)n); i128 s=(i128)d; while(s>0&&s*s>n) s--; while((s+1)*(s+1)<=n) s++; return s; }
int main(int argc,char**argv){
  int I=atoi(argv[1]); u64 MB=strtoull(argv[2],0,10), HB=strtoull(argv[3],0,10), XB=strtoull(argv[4],0,10);
  u64 T=1; for(int k=0;k<I;k++) T*=5; i128 T2=(i128)T*T;
  long n=0;
  for(u64 m=4;m<=MB;m+=4){ if(m%17==0) continue;
   for(u64 H=1;H<=HB;H++){ u64 K=16+17*m*H*H;
    u64 dv[4096]; int nd=0; for(u64 d=1;d*d<=K;d++) if(K%d==0){ dv[nd++]=d; if(d*d!=K) dv[nd++]=K/d; }
    for(int di=0;di<nd;di++){ u64 e=dv[di]; if(e%4!=3||e%17==0) continue;
     for(u64 x=1;x<=XB;x++){ if(x%17==0) continue;
      i128 bq=(i128)17*m*H*x; i128 disc=bq*bq-(i128)340*((i128)m*x*x+(i128)5*e*T2);
      if(disc<0) continue; i128 s=isqrt128(disc); if(s*s!=disc) continue;
      for(int sg=-1;sg<=1;sg+=2){ if(sg==1&&s==0) continue; i128 num=bq+sg*s; if(num<=0||num%170) continue; i128 R=num/170;
        if(2*(i128)x > (i128)17*H*R) continue; if(10*R > (i128)m*H*x) continue;
        for(int beta=1;beta<=5;beta+=4){ int D=beta-5/beta; i128 eC=(i128)17*beta*H*R-(i128)D*x; if(eC<=0||eC%e) continue;
          n++; printf("%d %d %llu %lld %llu %llu %llu\n",I,beta,x,(long long)R,m,H,e);
        }
      }
     }
    }
   }
  }
  fprintf(stderr,"box i=%d stops=%ld\n",I,n);
  return 0;
}
