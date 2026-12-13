// Look for a prime with no strictly increasing x/n at any paid record.
#include <cassert>
#include <cstdio>
#include <set>
#include <vector>
using I=long long;
using W=__int128;
static int chi(I a,I b){
    int s=1;
    for(a%=b;a;){
        int v=__builtin_ctzll(a); a>>=v;
        if ((v&1) && (b%8==3 || b%8==5)) s=-s;
        if (a%4==3 && b%4==3) s=-s;
        I t=b%a; b=a; a=t;
    }
    return b==1?s:0;
}
struct A{
    I r,x;
    bool operator<(A b) const {return r*b.x<x*b.r;}
};
static I test(I p){
    std::set<A> pts[2];
    I u=0,v=1;
    for(I y=1;y<p && y<=250000;++y){
        int t=chi(y,p)>0;
        auto &other=pts[!t];
        if(!other.empty()){
            auto it=other.lower_bound({4*y-p%(4*y),y});
            if(it==other.begin()) it=other.end();
            I x=(--it)->x;
            I d=p*(x+y)/(4*x*y)+1, n=4*d*x*y-p*(x+y);
            if((W)x*v>(W)n*u){
                u=x;v=n;
                if(d%n==0) return y;
            }
        }
        pts[t].insert({p%(4*y),y});
    }
    return 0;
}
int main(){
    constexpr I N=300000000;
    std::vector<bool> prime(N+1,true);
    for(I i=2;i*i<=N;++i) if(prime[i])
        for(I j=i*i;j<=N;j+=i) prime[j]=false;
    I n=0, peak=0, arg=0;
    for(I p=121;p<=N;p+=24){
        if(!prime[p] || chi(5,p)!=1 || chi(7,p)!=1) continue;
        const I y=test(p);
        if(!y){std::printf("unresolved %lld\n",p);return 1;}
        if(y>peak){peak=y;arg=p;}
        ++n;
    }
    std::printf("count=%lld peak=%lld p=%lld\n", n,peak,arg);
}
