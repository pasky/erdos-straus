// Conditional union bound for the two determinant-11 price-three families.
// All bounds are rounded UP, in units of 10^-12. No floating-point counts.
#include <cassert>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <set>
#include <vector>
using namespace std;
using I = int64_t;
constexpr I K = 10000, W = 10000000, M = 9240, unit = 1000000000000;

I power(I x, I n, I p) {
    I r = 1;
    for (; n; n >>= 1, x = x*x%p) if (n&1) r = r*x%p;
    return r;
}

// Tonelli-Shanks for an odd prime with nonzero square a.
I root(I a, I p) {
    I t = p-1, s = 0;
    while (!(t&1)) { t >>= 1; ++s; }
    I z = 2;
    while (power(z, (p-1)/2, p) != p-1) ++z;
    I c = power(z, t, p), r = power(a, (t+1)/2, p), b = power(a, t, p);
    while (b != 1) {
        I i = 0, h = b;
        while (h != 1) { h = h*h%p; ++i; assert(i < s); }
        I f = power(c, I(1) << (s-i-1), p);
        r = r*f%p; c = f*f%p; b = b*c%p; s = i;
    }
    assert(r*r%p == a);
    return r;
}

int main() {
    vector<I> rem(W+1), den(W+1);
    vector<int> tau(W+1, 1), choices(W+1, 1);
    for (I w = 1; w <= W; ++w) {
        rem[w] = 11*w*w+1;
        den[w] = w*w/gcd(840L, w*w);
    }
    // Sieve both w and F(w)=11w²+1. For F, sieve just its root classes.
    vector<bool> composite(4*W+1);
    for (I p = 2; p <= 4*W; ++p) if (!composite[p]) {
        for (I j = p*p; j <= 4*W; j += p) composite[j] = true;
        for (I w = p; w <= W; w += p) {
            choices[w] *= 2;
            if (p > 11) { assert(den[w]%p == 0); den[w] = den[w]/p*(p-1); }
        }
        if (p == 11) continue;
        I a = p-power(11%p, p-2, p);
        if (p > 2 && power(a, (p-1)/2, p) != 1) continue;
        I r = p == 2 ? 1 : root(a,p);
        assert((11*r*r+1)%p == 0);
        for (I b : {r,p-r}) {
            for (I w = b; w <= W; w += p) {
                int e = 0;
                while (rem[w]%p == 0) { ++e; rem[w] /= p; }
                assert(e > 0);
                tau[w] *= e+1;
            }
            if (p == 2) break;
        }
    }
    I low[2] = {}, high = 0;
    for (I w = 1; w <= W; ++w) {
        if (rem[w] > 1) tau[w] *= 2;
        if (w > K) {
            // At most one of each complementary F-divisor pair; plus unitary N-pairs.
            I num = tau[w]/2 + choices[w];
            high += (num*unit+den[w]-1)/den[w];
            continue;
        }
        I N = 11*w*w, g = gcd(M,N), t = 0;
        set<I> shifts = {1,4};
        for (I d = 1; d*d <= N+1; ++d) {
            if (N%d == 0) shifts.insert(d+N/d);
            if ((N+1)%d == 0) {
                shifts.insert(d); shifts.insert((N+1)/d);
                t += d*d == N+1 ? 1 : 2;
            }
        }
        assert(t == tau[w]);
        for (int j = 0; j < 2; ++j) {
            I a = 1;
            while (a%11 != (j == 0 ? 2 : 6)) a += 840;
            set<I> residues;
            for (I u : shifts) if (gcd(u,N) == 1 && (a+u)%g == 0) residues.insert(u%N);
            assert(I(residues.size()) <= tau[w]/2+choices[w]);
            low[j] += (I(residues.size())*unit+den[w]-1)/den[w];
        }
    }
    cout << "upper bounds in units of 1/" << unit << '\n';
    cout << "w=1.." << K << " p=2,6 mod 11: " << low[0] << ' ' << low[1] << '\n';
    cout << "w=" << K+1 << ".." << W << " both: " << high << '\n';
    assert(low[0] < 72*unit/100 && low[1] < 72*unit/100 && high < 6*unit/100);
}
