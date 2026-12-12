# z91 FRESH: R1c replay. Forms [D,2b,E], D>0, b^2-DE=-delta*p, b>0, 2delta|b, 2b|D+1  vs R1a, unordered (m,u,v).
# usage: uv run --offline --no-project python scripts/z91_fresh_forms.py [P=300]
import sys
from z91_fresh_check import primes, typeII_direct

def forms(p):
    F = set()
    for D in range(3, 4 * p + 4, 4):                      # D = 4u-1 with u <= p+1 (covers min(u,v))
        for b in range(2, (D + 1) // 2 + 1, 2):
            if (D + 1) % (2 * b): continue
            for delta in range(1, b // 2 + 1):
                if b % (2 * delta) == 0 and (b * b + delta * p) % D == 0:
                    c = (D + 1) // (2 * b); m = c * c * delta; u = (D + 1) // 4
                    v = ((4 * p * m + 1) // D + 1) // 4
                    F.add((m, min(u, v), max(u, v)))
    return F

if __name__ == "__main__":
    P = int(sys.argv[1]) if len(sys.argv) > 1 else 300
    n = 0
    for p in primes(P):
        if p % 4 != 1 or p <= 5: continue
        T = typeII_direct(p); F = forms(p)
        assert F == T, ("R1c mismatch", p, F ^ T)
        n += 1
    print(f"R1c: {n} primes 5<p<{P}, unordered sets equal to direct Type II")
