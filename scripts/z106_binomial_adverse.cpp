// Stop on first possible miss of both scaled power strips. Not a census engine.
// Example: g++ -O3 -std=c++17 scripts/z106_binomial_adverse.cpp -o /tmp/binomial
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <numeric>
#include <vector>
using namespace std;

// A zero entry at n >= 2 means prime. Every composite in range has a
// prime divisor below 2^16. The sieve need not store the smallest one.
static vector<uint16_t> sp;
static vector<int> divisors;
static void split(int A) {
    divisors.clear();
    divisors.push_back(1);
    while (A>1) {
        int q=sp[A] ? sp[A] : A;
        size_t length=divisors.size();
        do {
            A/=q;
            size_t start=divisors.size()-length;
            for (size_t j=0;j<length;j++) divisors.push_back(q*divisors[start+j]);
        } while (A%q==0);
    }
}
static bool tower(int d, int a) {
    int L=d/gcd(d,a);  // d | P+a, so (d,P)=(d,a)
    if (L==1) return false;
    int q=sp[L];
    if (!q) return true;
    while (L%q==0) L/=q;
    return L==1;
}
static bool row(int a, int P) {
    const int k=4*a-1, A=P+a;
    split(A);
    for (int d : divisors) {
        if (d==1) continue;
        // Jacobi sign tested on the small multiplier, not the factor.
        if ((A/d+1)%k==0 || (4ULL*d+1)%k==0 ||
            (k%8==7 && ((A/d+2)%k==0 || (8ULL*d+1)%k==0)) ||
            (k%3==2 && ((A/d+3)%k==0 || (12ULL*d+1)%k==0))) {
            if (tower(d,a)) return true;
        }
    }
    return false;
}
int main(int argc, char **argv) {
    long limit=argc>1 ? strtol(argv[1],nullptr,10) : 30000000;
    if (limit<121 || limit>500000000) return 2;
    int X=int(limit);
    sp.resize(X+1);
    for (int q=2;q*q<=X;q++) if (!sp[q])
        for (int t=q*q;t<=X;t+=q) if (!sp[t]) sp[t]=q;
    for (int p=121;p<=X;p+=24) {
        if (sp[p] || (p%5!=1 && p%5!=4) || (p%7!=1 && p%7!=2 && p%7!=4)) continue;
        int a=1;
        while (a<=p/4 && !row(a,p/4)) a++;
        if (a>p/4) { printf("check %d\n",p); return 0; }
    }
    puts("no candidate");
}
