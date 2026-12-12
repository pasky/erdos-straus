// Candidate finder only. Replay all claims separately with exact Python integers.
#include <array>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <vector>
using U = uint64_t;
using V = __uint128_t;
U mul(U a, U b, U m) {return V(a)*b%m;}
U power(U a, U n, U m) {
    U b=1;
    for (; n; n>>=1, a=mul(a,a,m)) if(n&1)b=mul(a,b,m);
    return b;
}
bool probable(U n) {
    U d=n-1;
    while(!(d&1))d/=2;
    for(U a:{2,3,5,7,11,13,17,19,23,29,31,37}) {
        U w=power(a,d,n);
        if(w==1 || w==n-1)continue;
        for(U r=d;r<n/2 && w!=n-1;r*=2)w=mul(w,w,n);
        if(w!=n-1)return false;
    }
    return true;
}
bool ok(int i,int r) {
    if(r==8)return i==1;
    if(r==389)return power(i,194,r)==388;
    return power(i,(r-1)/2,r)==U(r==97?r-1:1) && (i+97)%r &&
           (((i+82)%r==0)==(r==97)) && (((i+1261)%r==0)==(r==41)) &&
           (r!=13 || i==4);
}
bool pass[390][390];
int main(int argc,char **argv) {
    if(argc!=2)return 1;
    U limit=strtoull(argv[1],nullptr,10);
    if(limit>18000000000000000000ULL)return 1;
    U M=1;
    std::vector<U> v={0};
    for(int r:{8,3,5,7,13,41,97,11,17,19,23,29,31}) {
        std::vector<U> next;
        for(U i=0;i<U(r);i++)for(auto x:v)if(ok((i*M+x)%r,r))next.push_back(i*M+x);
        v.swap(next);M*=r;
    }
    constexpr std::array<int,13> rest={37,43,47,53,59,61,67,71,73,79,83,89,389};
    for(int r:rest)for(int i=0;i<r;i++)pass[r][i]=ok(i,r);
    for(U b=0;b<limit;b+=M)for(U x:v){
        U p=b+x;
        if(p>limit)return 0;
        bool good=true;
        for(int r:rest)if(!pass[r][p%r]){good=false;break;}
        if(!good)continue;
        for(int r:{101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191,193,197,199}){
            auto i=p%r;
            if(!i || !((i+97)%r) || !((i+82)%r) || !((i+1261)%r)){good=false;break;}
        }
        if(good && probable(p) && probable((p+82)/97) && probable((p+97)/2) && probable((p+1261)/82)){
            printf("%llu\n",(unsigned long long)p);fflush(stdout);
        }
    }
}
