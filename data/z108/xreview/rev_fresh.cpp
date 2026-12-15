// Opus reviewer: independent fresh-maximum path (w=x/n) for hard p. Not derived from z102_record_all.cpp.
// Phase 1: brute force all x<y<=Y0 with least lift. Phase 2: for every (x,d) with j=4dx-p>0 the least
// admissible y (w=x/(yj-px) decreases in y), kept if w>W(Y0); pruned by n>=(x+1)j-px.
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <algorithm>
typedef long long ll; typedef __int128 L;
struct C{ ll x,y,d; L n; };
int main(int argc,char**argv){
  ll p=atoll(argv[1]); ll Y0=atoll(argv[2]);
  std::vector<signed char> chi(p,-1); chi[0]=0;
  for(ll i=1;i<=p/2;i++) chi[(L)i*i%p]=1;
  auto ch=[&](ll v)->int{return chi[v%p];};
  std::vector<C> c;
  ll bx=0; L bn=1; // W(Y0)=bx/bn, 0 if empty
  for(ll y=2;y<=Y0;y++) for(ll x=1;x<y;x++){
    if(ch(x)*ch(y)!=-1) continue;
    ll d=(p*(x+y))/(4*x*y)+1; L n=(L)4*d*x*y-(L)p*(x+y);
    c.push_back({x,y,d,n});
    if((L)x*bn>(L)bx*n){bx=x;bn=n;}
  }
  if(!bx){fprintf(stderr,"empty W(Y0)\n");return 1;}
  long long iters=0;
  for(ll x=1;;x++){
    if(x%p==0) continue;
    ll dmin=p/(4*x)+1;
    // stop x when even dmin cannot beat threshold
    {L j=(L)4*dmin*x-p; L nlb=(L)(x+1)*j-(L)p*x; if(nlb<1) nlb=1; if(x>p && (L)x*bn<=(L)bx*nlb) break;}
    for(ll d=dmin;;d++){
      L j=(L)4*d*x-p; L nlb=(L)(x+1)*j-(L)p*x; if(nlb<1) nlb=1;
      if((L)x*bn<=(L)bx*nlb) break;
      if(d%p==0) continue;
      L y=(L)p*x/j+1; if(y<x+1) y=x+1;
      int sx=ch(x);
      while(ch((ll)(y%p))!=-sx) y++;
      L n=y*j-(L)p*x; iters++;
      if((L)x*bn<=(L)bx*n) continue; // must strictly beat W(Y0)
      if(y<=Y0) continue;            // phase 1 covers
      c.push_back({x,(ll)y,d,n});
    }
  }
  std::sort(c.begin(),c.end(),[](const C&a,const C&b){ if(a.y!=b.y) return a.y<b.y; return (L)a.x*b.n>(L)b.x*a.n;});
  ll Wx=0; L Wn=1;
  for(auto&r:c){ if((L)r.x*Wn>(L)Wx*r.n){Wx=r.x;Wn=r.n; printf("%lld %lld %lld %lld\n",r.x,r.y,r.d,(ll)r.n);} }
  fprintf(stderr,"p=%lld cand=%zu iters=%lld\n",p,c.size(),iters);
}
