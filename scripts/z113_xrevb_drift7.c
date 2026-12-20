// z113 XREVB: local test of notes/z112/DRIFT.md §7 theorem (10). Usage: gcc -O2 -o /tmp/t7 scripts/z113_xrevb_drift7.c -lm && /tmp/t7 40000
// Local test of DRIFT §7 theorem: for p≡1 mod 8 prime, each t, rows p+t, pt+1.
// B_t = min of the three charges over negative divisors of both rows at t (if any marked).
// If 2<=B_t and t<2B_t: check t odd, t>B_t, and (10) for every negative divisor q of N/S on each marked row,
// n odd, n nonsquare if t≡3 mod 4. Also global B (min over all t) and check marked rows with t<2B.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
typedef long long ll; typedef unsigned long long ull;
static ll pw(ll a, ll e, ll m){ ll r=1%m; a%=m; if(a<0)a+=m; while(e){ if(e&1) r=(__int128)r*a%m; a=(__int128)a*a%m; e>>=1;} return r;}
static int isprime(ll n){ if(n<2) return 0; for(ll d=2;d*d<=n;d++) if(n%d==0) return 0; return 1;}
static ll gcdl(ll a, ll b){ while(b){ ll t=a%b; a=b; b=t;} return a<0?-a:a;}
static ll inv(ll a, ll m){ ll g=m,x=0,x1=1,a1=a%m; if(a1<0)a1+=m; ll b=a1; ll old_r=b, r=m, old_s=1, s=0; while(r){ ll q=old_r/r, t=old_r-q*r; old_r=r; r=t; t=old_s-q*s; old_s=s; s=t;} if(old_r!=1) return -1; old_s%=m; if(old_s<0) old_s+=m; return old_s;}
static ll lpr(ll x, ll t){ ll r=x%t; if(r<0) r+=t; return r==0? t: r;} // least positive residue
int P[6000],np=0; int chi[5000];
ll fp[40]; int fe[40]; int nf;
static void factor(ll n){ nf=0; for(int i=0;i<np && (ll)P[i]*P[i]<=n;i++){ if(n%P[i]==0){ fp[nf]=P[i]; fe[nf]=0; while(n%P[i]==0){ n/=P[i]; fe[nf]++;} nf++;}} if(n>1){fp[nf]=n; fe[nf]=1; nf++;} }
ll p; int Q;
static int chiv(ll q){ ll v=pw(q,(p-1)/2,p); return v==1?1:-1; }
// enumerate divisors with sign
ll dv[200000]; int ds[200000]; int nd;
static void divs(void){ nd=1; dv[0]=1; ds[0]=1; for(int i=0;i<nf;i++){ int c=chiv(fp[i]); int cur=nd; ll pp=1; int s=1; for(int e=1;e<=fe[i];e++){ pp*=fp[i]; s*=c; for(int j=0;j<cur;j++){ dv[nd]=dv[j]*pp; ds[nd]=ds[j]*s; nd++; }}}}
static ll mincharge(ll N, ll t, int *marked){ factor(N); divs(); ll m=1LL<<62; *marked=0; for(int j=0;j<nd;j++) if(ds[j]==-1){ *marked=1; ll q=dv[j]; ll c1=lpr(-q,t); ll iq=inv(q,t); ll c2= (t==1)?1: lpr(-iq,t); ll c3=t/gcdl(t,q+1); ll c=c1<c2?c1:c2; if(c3<c)c=c3; if(c<m)m=c; } return m; }
long fails=0, tests=0, nontriv=0;
static int issq(ll n){ ll r=(ll)sqrtl((long double)n); while(r*r>n) r--; while((r+1)*(r+1)<=n) r++; return r*r==n; }
static void check(ll N, ll t, ll B){ ll j=t-B; double lim = (double)t/j; if(lim>Q) lim=Q; factor(N); ll S=1; for(int i=0;i<nf;i++) if((double)fp[i]<lim) for(int e=0;e<fe[i];e++) S*=fp[i];
  if(N%2==0 && S%2) {printf("S odd p=%lld t=%lld\n",p,t); fails++;}
  ll M=N/S; factor(M); divs(); for(int k=0;k<nd;k++) if(ds[k]==-1){ ll q=dv[k]; tests++; ll c=lpr(q,t); ll b=lpr(inv(S*q%t,t),t); if(t==1){c=b=1;}
     int ok = (c*S<=j) && (b*S<=j) && ((S*c*b-1)%t==0); ll n=(S*c*b-1)/t; ok = ok && n>=1 && (n%2==1) && (j*j>=S*(1+n*t)); if(t%4==3 && issq(n)) ok=0;
     if(!ok){ fails++; if(fails<20) printf("FAIL p=%lld t=%lld B=%lld N=%lld q=%lld S=%lld c=%lld b=%lld n=%lld\n",p,t,B,N,q,S,c,b,n);} } }
int main(int argc,char**argv){ int PMAX=atoi(argv[1]); for(int i=2;i<50000;i++) if(isprime(i)) P[np++]=i;
 for(p=17;p<=PMAX;p+=8){ if(!isprime(p)) continue; Q=2; while(chiv(Q)==1) Q++;
   ll Bg=1LL<<62; ll *Bt=malloc(sizeof(ll)*p); int *mk=malloc(sizeof(int)*p*2);
   for(ll t=1;t<p;t++){ int m1,m2; ll a=mincharge(p+t,t,&m1), b=mincharge(p*t+1,t,&m2); mk[2*t]=m1; mk[2*t+1]=m2; ll m=a<b?a:b; Bt[t]=(m1||m2)?m:-1; if((m1||m2)&&m<Bg)Bg=m; }
   if(Bg>=Q){ printf("B>=Q at p=%lld\n",p); fails++; }
   for(ll t=1;t<p;t++){ if(Bt[t]<0) continue; ll B=Bt[t]; if(B>=2 && t<2*B){ nontriv++; if(t%2==0||t<=B){ printf("parity/size FAIL p=%lld t=%lld B=%lld\n",p,t,B); fails++; continue;} if(mk[2*t]) check(p+t,t,B); if(mk[2*t+1]) check(p*t+1,t,B);} }
   // global version
   if(Bg>=2){ for(ll t=1;t<2*Bg && t<p;t++){ if(Bt[t]<0) continue; if(t%2==0||t<=Bg){printf("global FAIL p=%lld t=%lld\n",p,t); fails++; continue;} if(mk[2*t]) check(p+t,t,Bg); if(mk[2*t+1]) check(p*t+1,t,Bg);} printf("global B=%lld at p=%lld Q=%d\n",Bg,p,Q); }
   free(Bt); free(mk); }
 printf("nontrivial local cases %ld, divisor tests %ld, fails %ld\n",nontriv,tests,fails); return 0; }
