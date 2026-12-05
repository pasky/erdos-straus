// Independent R1 check of the three exact PC censuses; not an ES search.
// c++ -O3 -std=c++17 scripts/z84_sumprod_r1_crosscheck.cpp -o /tmp/z84-pc-check
// timeout 600 /tmp/z84-pc-check
#include <algorithm>
#include <cstdio>
#include <vector>

namespace {
constexpr int K = 35000, limit = 1900000000, segment = 1 << 20;
int phi[K + 1], seen[K + 1], cell;
std::vector<int> primes;

void init() {
    for (int i = 1; i <= K; ++i) phi[i] = i;
    for (int q = 2; 1LL * q * q <= limit; ++q) {
        bool prime = true;
        for (int a : primes) {
            if (a * a > q) break;
            if (q % a == 0) { prime = false; break; }
        }
        if (!prime) continue;
        primes.push_back(q);
        for (int i = q; i <= K; i += q) phi[i] -= phi[i] / q;
    }
}

std::vector<int> divisors(int x) {
    std::vector<int> ds{1};
    for (int q : primes) {
        if (q * q > x) break;
        if (x % q) continue;
        int n = ds.size(), power = 1;
        do {
            x /= q; power *= q;
            for (int j = 0; j < n; ++j) ds.push_back(ds[j] * power);
        } while (x % q == 0);
    }
    if (x > 1) {
        int n = ds.size();
        for (int j = 0; j < n; ++j) ds.push_back(ds[j] * x);
    }
    return ds;
}

int first(int p, int M) {
    for (int k = M - p % M; k <= std::min<long long>(K, 2LL * p); k += M) {
        if (k == 1) return 1;
        if (k % p == 0) continue;
        auto ds = divisors((p + k) / M);
        if (4 * static_cast<int>(ds.size()) <= phi[k]) continue;
        ++cell;
        int size = 0;
        for (int d : ds) {
            for (int r : {d % k, int(1LL * p * d % k)}) {
                if (seen[r] != cell) { seen[r] = cell; ++size; }
            }
            if (2 * size > phi[k]) return k;
        }
    }
    return -1;
}

struct Count {
    int n = 0, failures = 0, maxk = 0, at = 0;
    void add(int p, int k) {
        ++n;
        if (k < 0) ++failures;
        if (k > maxk) { maxk = k; at = p; }
    }
    void show() const {
        std::printf("n=%d failures=%d max=%d at %d\n", n, failures, maxk, at);
    }
};
}

int main() {
    init();
    bool allowed[840]{};
    for (int r : {1, 121, 169, 289, 361, 529}) allowed[r] = true;
    Count all, mordell, eight;
    for (int base = 0; base <= limit; base += segment) {
        int end = std::min(base + segment - 1, limit);
        std::vector<char> composite(end - base + 1);
        for (int q : primes) {
            if (1LL * q * q > end) break;
            long long lo = std::max(1LL * q * q, ((base + q - 1LL) / q) * q);
            for (int i = int(lo); i <= end; i += q) composite[i - base] = true;
        }
        for (int p = base + 1; p <= end; p += 2) {
            if (p < 3 || composite[p - base]) continue;
            if (p <= 100000000 || allowed[p % 840]) {
                int k = first(p, 4);
                if (k < 0) std::printf("4 %d\n", p);
                if (p <= 100000000) all.add(p, k);
                if (allowed[p % 840]) mordell.add(p, k);
            }
            if (p <= 20000000) {
                int k = first(p, 8);
                if (k < 0) std::printf("8 %d\n", p);
                eight.add(p, k);
            }
        }
    }
    all.show(); mordell.show(); eight.show();
}
