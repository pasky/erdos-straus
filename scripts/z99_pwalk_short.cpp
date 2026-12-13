// P at 5 or 1/5 over 17. Short rational walks, see notes/z99/DESCENT.md.
// This enumerates necessary conditions, not sufficient conditions for a hit.
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <vector>
using I = long long;
using W = __int128;

// A zero entry above 1 denotes a prime. At T<=3125 all factored
// numbers are < 130 million; their smallest proper prime fits uint16_t.
static std::vector<uint16_t> spf;
static void build(I n) {
    spf.assign(n + 1, 0);
    for (I p=2; p*p<=n; ++p) if (!spf[p])
        for (I j=p*p; j<=n; j+=p) if (!spf[j]) spf[j]=p;
}
static void divisors(I n, std::vector<I> &v) {
    assert(n>0 && n<(I)spf.size());
    v.clear(); v.push_back(1);
    while (n>1) {
        I p=spf[n] ? spf[n] : n, k=v.size(), t=1;
        do {
            n/=p; t*=p;
            for (I j=0; j<k; ++j) v.push_back(v[j]*t);
        } while (n%p==0);
    }
}
static void search(I T) {
    I tested=0, stops=0, one=0, survivors=0;
    std::vector<I> ds, rs, ms;
    const I scale = (T==1 ? 1 : 5);
    for (I b : {1,5}) {
        const I a=6-b, D=b-a;
        for (I u=4*scale; 6*u<=425*T*T; u+=4*scale) {
            const I den=u-5*b*T*T, num=D*u-80*T*T;
            if (den<=0 || num==0 || num%(17*a)) continue;
            const I P=std::abs(num/(17*a));
            divisors(P,rs);
            divisors(u/(4*scale),ds);
            // j=m*x/4. The quotient u/(4*j) is C.
            for (I j : ds) {
                if (j%17==0) continue;
                const I C=u/(4*j);
                divisors(j,ms);
                for (I d : ms) {
                    const I m=4*d, x=j/d, q0=m*a*x*x;
                    for (I R : rs) {
                        if (R>10*T*T) continue;
                        ++tested;
                        const I q=q0+85*b*R*R;
                        if (q%den) continue;
                        I e=q/den;
                        if (e%4!=3 || e%17==0) continue;
                        W f=(W)e*C+D*x;
                        I g=17*b*R;
                        if (f<=0 || f%g) continue;
                        W H=f/g;
                        if (17*H*R<2*x || m*H*x<10*R) continue;
                        assert(m*H <= (W)4000*T*T*T*T);
                        if ((17*m*H*H+16)%e) continue;
                        ++stops;
                        // Undo either possible last reflection. X,Y carry a
                        // common extra factor 5 for each inverse R-move.
                        constexpr I M=1419857; // 17^5
                        for (int lastX=0; lastX<=(T>1); ++lastX) {
                            I X=x%M, Y=R%M;
                            for (I t=T; t>1; t/=5) {
                                if (lastX || t<T) X=(17*H*Y-X)%M;
                                Y=(m*H*X-5*Y)%M; X=5*X%M;
                            }
                            if (Y%17==0) ++one;
                            if (Y==0) {
                                ++survivors;
                                std::printf("candidate T=%lld b=%lld m=%lld H=%lld e=%lld x=%lld R=%lld lastX=%d\n",T,b,m,(I)H,e,x,R,lastX);
                            }
                        }
                    }
                }
            }
        }
    }
    std::printf("T=%lld tuples=%lld stops=%lld mod17=%lld mod17^5=%lld\n",T,tested,stops,one,survivors);
    std::fflush(stdout);
    assert(survivors==0);
}
int main(int argc, char **argv) {
    assert(argc==2);
    I k=std::atoll(argv[1]);
    assert(0<=k && k<=5);
    I top=1;
    for (int i=0; i<k; ++i) top*=5;
    build(18*top*top+1);
    for (I T=1; T<=top; T*=5) search(T);
}
