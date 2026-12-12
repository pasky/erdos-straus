# z91 FRESH: exact replays for notes/z91/FRESH.md §1 (R1a, R2). Bounded brute force; asserts on any mismatch.
# usage: uv run --offline --no-project python scripts/z91_fresh_check.py [P1=400] [P2=1500]
import sys
from math import gcd

def primes(n):
    s = bytearray([1]) * n; s[0] = s[1] = 0
    for i in range(2, int(n ** .5) + 1):
        if s[i]: s[i*i::i] = bytearray(len(s[i*i::i]))
    return [i for i in range(n) if s[i]]

def typeII_direct(p):
    """All Type II solutions 4/p = 1/x + 1/(p u) + 1/(p v), p∤x, as unordered (m,u,v), u<=v, m = uv/x."""
    S = set()
    for x in range(p // 4 + 1, 3 * p // 4 + 1):          # smallest denominator <= 3p/4
        h = 4 * x - p
        if h <= 0 or x % p == 0: continue
        for u in range(x // h + 1, 2 * x // h + 1):     # h/x = 1/u + 1/v, u <= v
            r = h * u - x
            if r > 0 and (x * u) % r == 0:
                v = x * u // r
                if (u * v) % x == 0: S.add((u * v // x, u, v))
    return S

def typeII_m(p):
    """R1a: d=4u-1 | 4pm+1, m | u^2, e=(4pm+1)/d ≡ 3 (4); u <= p+1 (complete for min(u,v) by the range lemma)."""
    S = set()
    for u in range(1, p + 2):
        d, uu = 4 * u - 1, u * u
        for m in range(1, uu + 1):
            if uu % m: continue
            N = 4 * p * m + 1
            if N % d == 0 and (N // d) % 4 == 3:
                v = (N // d + 1) // 4
                S.add((m, min(u, v), max(u, v)))
    return S

def star(p):
    return any((p + u + B) % (4 * u * B) == 0 for u in range(1, p + 1) for B in range(1, (p + u) // (4 * u) + 2))

def R2(p):
    if any((p + 1) % d == 0 for d in range(3, p + 2, 4)): return True
    for d in range(2, 2 * p + 3):
        if gcd(d, p) != 1: continue
        r = (-p) % d; k = (-pow(p, -1, d)) % d
        if r and k and r * k == d + 1 and k % 4 == 0: return True
    return False

if __name__ == "__main__":
    P1 = int(sys.argv[1]) if len(sys.argv) > 1 else 400
    P2 = int(sys.argv[2]) if len(sys.argv) > 2 else 1500
    n1 = n2 = sols = 0; zeros = []
    for p in primes(P2):
        if p % 4 != 1 or p <= 5: continue
        if p < P1:
            D = typeII_direct(p); M = typeII_m(p)
            assert D == M, ("R1a mismatch", p, D ^ M)
            n1 += 1; sols += len(D)
        s = star(p)
        assert R2(p) == s, ("R2 mismatch", p)
        if not s: zeros.append(p)
        n2 += 1
    print(f"R1a: {n1} primes 5<p<{P1}, {sols} unordered Type II solutions, sets equal")
    print(f"R2: {n2} primes 5<p<{P2}, agrees with direct (★); (★)-zeros {zeros}")
