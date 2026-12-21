// C++20. Non-increasing chamber remainder with both end labels and transpose.
// Bounds and the large-Type-I scan are proved in notes/z116/REMDESC.md.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <map>
#include <set>
#include <vector>
using namespace std;
using I = int64_t;
using W = __int128_t;
constexpr I MAXP = 100000000;
static vector<int> primes;
static vector<bool> composite;
static void init(int limit) {
    composite.resize(limit+1);
    for(int i=2;i<=limit;i++) if(!composite[i]) {
        primes.push_back(i);
        if(I(i)*i<=limit) for(int j=i*i;j<=limit;j+=i) composite[j]=true;
    }
}
static I power(I a, I n, I m) {
    I b=1;
    for(;n;n/=2,a=W(a)*a%m) if(n&1) b=W(a)*b%m;
    return b;
}
static bool prime(I n) { // deterministic below 2^63, first 12 prime bases
    if(n<I(composite.size())) return n>1 && !composite[n];
    if(!(n&1)) return false;
    I d=n-1;
    while(!(d&1)) d/=2;
    for(I a:{2,3,5,7,11,13,17,19,23,29,31,37}) {
        I b=power(a,d,n);
        if(b==1 || b==n-1) continue;
        for(I k=2*d;k<n-1 && b!=n-1;k*=2) b=W(b)*b%n;
        if(b!=n-1) return false;
    }
    return true;
}
// All divisors, or just the squarefree ones. Pure trial division with a prime shortcut.
static vector<I> divs(I n, bool sf=false) {
    assert(n>0);
    vector<I> ds{1};
    for(int d:primes) {
        if(I(d)*d>n || (d==43 && prime(n))) break;
        if(n%d) continue;
        size_t m=ds.size();
        I f=1;
        do {
            f*=d; n/=d;
            if(!sf || f==d) for(size_t j=0;j<m;++j) ds.push_back(ds[j]*f);
        } while(n%d==0);
        if(d>43 && prime(n)) break;
    }
    if(n>1) {
        assert(prime(n));
        size_t m=ds.size();
        for(size_t j=0;j<m;++j) ds.push_back(ds[j]*n);
    }
    return ds;
}
static bool squarefree(I g) {
    for(I d:primes) {
        if(d*d>g) return true;
        if(g%(d*d)==0) return false;
    }
    abort();
}
using Levels=array<I,3>;
struct State {
    int i; I t,g,u,v,e;
    Levels levels(I p) const {
        assert(0<u && u<v && t%4==3 && (u+v)%t==0);
        I c=i?p:1, j=(u+v)/t;
        assert(4*W(g)*(W(u)*v+W(t)*e)==(i?1:p)+W(c)*t);
        Levels z{t, I(4*W(g)*(W(j)*u+e)-c), I(4*W(g)*(W(j)*v+e)-c)};
        for(I a:z) assert(0<a && a<=2*p*p && a%4==3);
        return z;
    }
};
using Frontier=set<I>;
// Initial partial completions: anchor only, all minima.
static I source(I p, Frontier& out) {
    for(I t:primes) if(t%4==3) {
        assert(t*t<=p+8);
        I r=power((t-p%t)*(t+1)/2%t*(t+1)/2%t,(t+1)/4,t);
        if((4*r*r+p)%t!=0) continue;
        I M=(p+t)/4, best=t;
        for(I w:{r,t-r}) for(I u=w;u*u<M;u+=t) {
            I v=t*((M/u+u)/t)-u;
            if(v<=u) break;
            I e=(M-u*v)/t;
            if(e>best) continue;
            if(!e) return 0;
            if(e<best) out.clear();
            best=e;
            for(I z:State{0,t,1,u,v,e}.levels(p)) out.insert(z);
        }
        assert(!out.empty());
        return best;
    }
    abort();
}
// Contact at primary t=z on Type I when the dividend (p*z+1)/4 is large.
// Use k*z*j^2 <= 2*p^2 instead of factoring that dividend.
template<class F> static bool large(I p,I z,I e,F& accept) {
    I bound=2*p*p/z;
    for(I j=1;3*j*j<=bound;j++) for(I k=3;k*j*j<=bound;k+=4) {
        I a=k*z-1, h=a*j/(k+p);
        for(I u=max<I>(1,h);u<=h+e;u++) {
            if(W(k+p)*u*u!=W(a)*(j*u+e) || a%(4*u*u)) continue;
            I g=a/(4*u*u);
            if(g && 2*u<j*z && squarefree(g) && accept(State{1,z,g,u,j*z-u,e})) return true;
        }
    }
    return false;
}
// Enumerate every state of remainder e incident to z until the callback stops.
template<class F> static bool contact(I p,I z,I e,F accept) {
    for(int i=0;i<2;++i) for(bool inv:{false,true}) {
        I P=i?1:p, c=i?p:1;
        if(!i && !inv && 3*z>p+4) continue;
        if(i && !inv && (W(p)*z>W(4)*p*p || 2*p*p/z<4096)) {
            if(large(p,z,e,accept)) return true;
            continue;
        }
        I M=inv?(z+c)/4:(P+c*z)/4;
        for(I g:divs(M,true)) {
            W B=M/g-W(inv?1:z)*e;
            if(B<=0) continue;
            for(I u:divs(I(B))) {
                I t=z,v=B/u;
                if(inv) {
                    W T=P+4*W(g)*u*u;
                    if(T%z || T/z>2*p*p) continue;
                    t=T/z;
                    W V=B/u*t-u;
                    if(V<=0 || V>2*p*p) continue;
                    v=V;
                } else if(v<=u || (u+v)%t) continue;
                if(accept(State{i,t,g,min(u,v),max(u,v),e})) return true;
            }
        }
    }
    return false;
}
static I scan(I p,I& e,size_t& volume) {
    Frontier q,seen;
    e=source(p,q);
    if(!e) return 0;
    for(I depth=1;!q.empty();depth++) {
        Frontier nxt;
        for(I z:q) {
            seen.insert(z);
            for(I ep=0;ep<=e;ep++) if(contact(p,z,ep,[&](State a){
                Levels zs=a.levels(p);
                assert(find(zs.begin(),zs.end(),z)!=zs.end());
                if(ep<e) return true;
                for(I l:zs) if(!seen.count(l) && !q.count(l)) nxt.insert(l);
                return false;
            })) return depth;
        }
        q.swap(nxt);
    }
    volume=seen.size();
    return -1;
}
int main(int argc,char** argv) {
    assert(argc==2);
    I n=atoll(argv[1]);
    assert(n>=100 && n<=MAXP);
    init(max<I>(n,200));
    map<pair<I,I>,I> counts,first;
    map<I,I> sizes;
    I total=0,last=0,stamp=0;
    for(I p:primes) {
        if(p>n) break;
        switch(p%840) {
            case 1: case 121: case 169: case 289: case 361: case 529: break;
            default: continue;
        }
        size_t size=0;
        I e,depth=scan(p,e,size);
        if(!counts[{e,depth}]++) first[{e,depth}]=p;
        if(depth<0) {
            ++sizes[size];
            stamp=(stamp*1000003+p)%1000000007;
            last=p;
        }
        if(++total%10000==0) cerr<<p<<" done "<<total<<'\n';
    }
    cout<<"limit "<<n<<" Mordell "<<total<<"\ne depth count first\n";
    for(auto [k,v]:counts) cout<<k.first<<' '<<k.second<<' '<<v<<' '<<first[k]<<'\n';
    cout<<"closed: labels count\n";
    for(auto [size,num]:sizes) cout<<size<<' '<<num<<'\n';
    cout<<"last "<<last<<" hash "<<stamp<<'\n';
}
