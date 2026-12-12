# z91 FRESH: R1d replay. Type II <-> exists M≡0 (4), k | M/4, d ≡ -1 (mod M), d | p+kM; unordered (m,u,v).
# usage: uv run --offline --no-project python scripts/z91_fresh_unified.py [P=300]
import sys
from z91_fresh_check import primes, typeII_direct

def unified(p):
    F = set()
    for M in range(4, 4 * p + 8, 4):                      # d+1 = 4u >= M, u <= p+1 (covers min(u,v))
        for k in range(1, M // 4 + 1):
            if (M // 4) % k: continue
            n = p + k * M
            for d in range(M - 1, min(n, 4 * p + 3) + 1, M):
                if n % d == 0:
                    delta = M // (4 * k); c = (d + 1) // M; m = c * c * delta; u = (d + 1) // 4
                    v = ((4 * p * m + 1) // d + 1) // 4
                    F.add((m, min(u, v), max(u, v)))
    return F

if __name__ == "__main__":
    P = int(sys.argv[1]) if len(sys.argv) > 1 else 300
    n = 0
    for p in primes(P):
        if p % 4 != 1 or p <= 5: continue
        T = typeII_direct(p); F = unified(p)
        assert F == T, ("R1d mismatch", p, F ^ T)
        n += 1
    print(f"R1d: {n} primes 5<p<{P}, unordered sets equal to direct Type II")
