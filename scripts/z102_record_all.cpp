// All-d all-height record enumeration. Input: primes 73..300000000, p=1 (24).
#include <algorithm>
#include <cassert>
#include <cstdio>
#include <cstdlib>
#include <iterator>
#include <map>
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
struct Row{
    I x,y,d,n;
    bool operator<(Row r) const {return (W)n*r.x*r.y < (W)r.n*x*y;}
};
static std::map<I,Row> front;
static void insert(Row r){
    auto t=front.upper_bound(r.y);
    if(t!=front.begin() && std::prev(t)->second<r) return;
    while(t!=front.end() && r<t->second) t=front.erase(t);
    front[r.y]=r; // two different x < p cannot tie at fixed y
}
static void all(I p){
    assert(p>=73 && p<=300000000 && p%24==1);
    for(I i=2;i*i<=p;++i) assert(p%i);
    front.clear();
    I B=std::min<I>(2000,p/2), z=B-1;
    while(chi(z,p)==chi(B,p)) --z;
    assert(z>=1);
    for(I y=2;y<=B;++y) for(I x=1;x<y;++x){
        if(chi(x*y,p)!=-1) continue;
        I d=p*(x+y)/(4*x*y)+1;
        insert({x,y,d,4*d*x*y-p*(x+y)});
    }
    // best[i], when present, is an admissible row with y strictly below 2^i.
    Row best[62]{};
    for(auto [y,r]:front) for(int i=1;i<62;i++) if(y<(1LL<<i)) best[i]=r;
    for(I x=1;x<=p/2+1;x++){
        I hi=x<=z ? (p*(x+z))/(4*x*z) : p/(2*(x-1));
        for(I d=hi;d>p/(4*x);--d){
            I j=4*d*x-p, y=std::max(x+1,p*x/j+1), n=y*j-p*x;
            assert(n>0 && n<=100000000000LL && y<=p*p);
            const auto &a=best[63-__builtin_clzll(y)];
            if(a.n && a < Row{x,y,d,n}) continue;
            int s=chi(x,p);
            while(s*chi(y,p)!=-1) {++y; n+=j;}
            assert(n<=100000000000LL && y<=p*p);
            if(y<=B) continue;
            Row r{x,y,d,n};
            insert(r);
            for(int i=64-__builtin_clzll(y);i<62;i++)
                if(!best[i].n || r<best[i]) best[i]=r;
        }
    }
    for(auto [y,r]:front) std::printf("%lld %lld %lld %lld\n",r.x,y,r.d,r.n);
}
int main(int argc,char **argv){ assert(argc==2); all(atoll(argv[1])); }
