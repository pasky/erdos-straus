// Independent record enumeration. Pairs (x,y), x<=y, opposite Legendre signs, p∤xy; best d per pair (minimal) or d=1.
// x restricted to x<=p/2+1 (elementary dominance), y scanned to Y0 for all x, then per-x tail bound from G*.
#include <stdio.h>
#include <stdlib.h>
typedef __int128 i128; typedef long long ll;
ll p; int all; signed char*s;
static inline int gapof(ll x,ll y,ll*d,ll*n){ i128 num=(i128)p*(x+y), den=(i128)4*x*y;
  if(all){ *d=(ll)(num/den)+1; } else { *d=1; if(den<=num) return 0; }
  *n=(ll)((i128)4*(*d)*x*y-num); return 1; }
int main(int argc,char**argv){ p=atoll(argv[1]); all=atoi(argv[2]); ll Y0=atoll(argv[3]);
 s=calloc(p,1); for(ll i=1;i<p;i++) s[i]=-1; for(ll i=1;i<p;i++) s[(i*i)%p]=1;
 ll X=p/2+1;
 // phase 1: G* = min gap over y<=Y0
 ll GN=-1,GQ=1;
 for(ll x=1;x<=X;x++){ int sx=s[x%p]; for(ll y=x;y<=Y0;y++){ if(sx*s[y%p]!=-1) continue; ll d,n; if(!gapof(x,y,&d,&n)) continue;
   if(GN<0 || (i128)n*GQ<(i128)GN*(x*y)){GN=n;GQ=x*y;} } }
 // tail limits
 ll *lim=malloc(sizeof(ll)*(X+1)); ll Ymax=Y0; double work=0;
 for(ll x=1;x<=X;x++){ ll c = all ? (p+4*x-1)/(4*x) : 1; ll m=4*x*c-p; lim[x]=Y0;
   if(m<=0){ lim[x]=-1; continue; } // d=1 infeasible for this x
   i128 den=(i128)m*GQ-(i128)x*GN; if(den<=0){fprintf(stderr,"unbounded x=%lld\n",x); return 1;}
   ll L=(ll)(((i128)p*x*GQ)/den); if(L>lim[x]) lim[x]=L; if(lim[x]>Ymax) Ymax=lim[x]; work+=lim[x]; }
 fprintf(stderr,"p=%lld G*=%lld/%lld Ymax=%lld work=%.3g\n",p,GN,GQ,Ymax,work);
 ll *mn=malloc(8*(Ymax+1)), *mq=malloc(8*(Ymax+1)); int *ct=calloc(Ymax+1,4);
 for(ll y=0;y<=Ymax;y++) mn[y]=-1;
 for(ll x=1;x<=X;x++){ if(lim[x]<0) continue; int sx=s[x%p]; for(ll y=x;y<=lim[x];y++){ if(sx*s[y%p]!=-1) continue; ll d,n; if(!gapof(x,y,&d,&n)) continue;
   ll q=x*y; if(mn[y]<0){mn[y]=n;mq[y]=q;ct[y]=1;continue;} i128 l=(i128)n*mq[y], r=(i128)mn[y]*q;
   if(l<r){mn[y]=n;mq[y]=q;ct[y]=1;} else if(l==r) ct[y]++; } }
 // sweep
 ll bn=-1,bq=1; int recs=0; char*isrec=calloc(Ymax+1,1);
 for(ll y=1;y<=Ymax;y++){ if(mn[y]<0) continue; if(bn<0 || (i128)mn[y]*bq<=(i128)bn*mq[y]){ recs+=ct[y]; isrec[y]=1; bn=mn[y]; bq=mq[y]; } }
 int paid=0; for(ll x=1;x<=X;x++){ if(lim[x]<0) continue; int sx=s[x%p]; for(ll y=x;y<=lim[x];y++){ if(!isrec[y]||sx*s[y%p]!=-1) continue; ll d,n; if(!gapof(x,y,&d,&n)) continue;
   if((i128)n*mq[y]!=(i128)mn[y]*(x*y)) continue; if(((i128)p*d*x*y)%n==0){paid++; printf("  paid x=%lld y=%lld d=%lld n=%lld\n",x,y,d,n);} } }
 printf("p=%lld %s records=%d paid=%d final=%lld/%lld Ymax=%lld\n",p,all?"all":"d=1",recs,paid,bn,bq,Ymax);
}
