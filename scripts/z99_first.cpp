// Two tests on the same primes; neither test is assumed necessary for ES.
// g++ -std=c++17 -O3 -Wall -o /tmp/first scripts/z99_first.cpp
#include <cassert>
#include <cstdio>
#include <set>
#include <vector>
using I=long long;
using W=__int128;
constexpr I limit=300000000;

// Jacobi via reciprocity, called only at positive units with odd b.
static int sign(I a,I b) {
    int s=1;
    while (a) {
        int v=__builtin_ctzll(a); a>>=v;
        if ((v&1) && (b%8==3 || b%8==5)) s=-s;
        if (a%4==3 && b%4==3) s=-s;
        I t=b%a; b=a; a=t;
    }
    assert(b==1);
    return s;
}
struct Point {
    I r,x;
    bool operator<(Point other) const {return r*other.x < x*other.r;}
};
static I first(I p) {
    std::set<Point> pts[2];
    I num=4,den=1;
    for (I y=1; y<p && y<=100000; ++y) {
        int t=sign(y,p)>0;
        I v=p%(4*y);
        auto &other=pts[!t];
        if (!other.empty()) {
            auto it=other.lower_bound({4*y-v,y});
            // Equality modulo 4 is impossible: it would imply p|xy
            // or x+y=p with matching characters.
            assert(it==other.end() || it->r*y!=(4*y-v)*it->x);
            if (it==other.begin()) it=other.end();
            I x=(--it)->x;
            I d=p*(x+y)/(4*x*y)+1, n=4*d*x*y-p*(x+y);
            assert(0<n && n<4*x*y && d<p);
            if ((W)n*den <= (W)num*x*y) {
                num=n; den=x*y;
                if ((W)p*d*x*y%n==0) return y;
            }
        }
        bool fresh=pts[t].insert({v,y}).second;
        assert(fresh);
    }
    return 0;
}
static I powmod(I a,I b,I m) {
    I z=1;
    for (a%=m;b;b>>=1,a=a*a%m) if (b&1) z=z*a%m;
    return z;
}
// Tonelli-Shanks, with supplied nonresidue e.
static I root(I p,I e) {
    I s=p-1,t=0;
    while (!(s&1)) {s/=2;++t;}
    I c=powmod(e,s,p), u=powmod(p-5,s,p), v=powmod(p-5,(s+1)/2,p);
    while (u!=1) {
        I j=1,r=u*u%p;
        while (r!=1) {r=r*r%p;++j;}
        assert(j<t);
        I h=powmod(c,1LL<<(t-j-1),p);
        c=h*h%p; v=v*h%p; u=u*c%p; t=j;
    }
    I z=v*e%p;
    assert((z*z+5*e*e)%p==0);
    return z;
}
static I inverse(I a,I m) {
    if (a==1) return 1;
    return m-(m*inverse(m%a,a)-1)/a;
}
// One-copy reflected test. Try both orientations of the short divisor.
static bool short_row(I p,I q) {
    I a=4*q,lo=p/a+1,hi=2*p/a;
    if (lo>hi) return false;
    I k=inverse(a-p%a,a);
    assert((p*k+1)%a==0 && 0<k && k<a);
    I s=a*lo-p, d=(k*s-1)/a;
    for (I w=lo;w<=hi;++w,s+=a,d+=k) {
        I y=w*w;
        for (I i=d;i<=w;i+=s) if (y%i==0) return true;
        for (I i=s-p*w%s;i<=w;i+=s) if (y%i==0) return true;
    }
    return false;
}
static void labels(std::set<I> &qs,I p,I v) {
    if (v<0) v=-v;
    assert(v>0 && v%p);
    for (I a=2;a*a<=v;++a) if (v%a==0) {
        if (sign(a,p)<0) qs.insert(a);
        do {v/=a;} while (v%a==0);
    }
    if (v>1 && sign(v,p)<0) qs.insert(v);
}
int main() {
    std::vector<bool> prime(limit+1,true);
    prime[0]=prime[1]=false;
    for (I i=2;i*i<=limit;++i) if (prime[i])
        for (I j=i*i;j<=limit;j+=i) prime[j]=false;
    I count=0,maxY=0,argmax=0,miss=0;
    for (I p=73;p<=limit;p+=24) {
        if (!prime[p] || sign(5,p)<0 || sign(7,p)<0) continue;
        ++count;
        I y=first(p);
        if (!y) {std::printf("unresolved first record p=%lld\n",p); return 1;}
        if (y>maxY) {maxY=y; argmax=p;}
        I e=11;
        while (sign(e,p)>0) ++e;
        if (short_row(p,e)) continue;
        ++miss;
        I z=root(p,e);
        std::set<I> qs;
        for (I u : {z,p-z}) if (u%e) for (I h : {1,3,-1,-3}) labels(qs,p,2*e+h*u);
        I hit=0;
        for (I q : qs) if (short_row(p,q)) {hit=q; break;}
        std::printf("p=%lld least=%lld replacement=%lld\n",p,e,hit);
        if (!hit) return 1;
    }
    std::printf("count=%lld maxY=%lld at=%lld least_misses=%lld\n",count,maxY,argmax,miss);
}
