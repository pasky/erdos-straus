"""UNWIND §7: small-prime interval audit by the two actual fan transitions."""

from fractions import Fraction
from math import gcd, isqrt


def exits(p, u, v):
    # p² stands in for infinity. Keep unions of closed intervals, including ties.
    # At most (u+1)(v+1) <= 4uv <= 2p states. Only two rows are live.
    inf = p*p
    row = [[] for _ in range(v+1)]
    row[0] = [(0, inf)]
    result = []
    for i in range(u+1):
        x = 2*i+1
        after = [[] for _ in range(v+1)]
        for j in range(v+1):
            y = 2*j+1
            steps = union(row[j])
            if x*y >= p:
                result.extend(steps)
                continue
            for a, b in steps:
                if i < u:
                    lo, hi = max(a, Fraction(y-2, x)), min(b, Fraction(y, x))
                    if lo <= hi:
                        after[j].append((lo, hi))
                if j < v:
                    lo, hi = max(a, Fraction(y, x)), min(b, Fraction(y, x-2) if i else inf)
                    if lo <= hi:
                        row[j+1].append((lo, hi))
        row = after
    return union(result)


def union(segments):
    out = []
    for a, b in sorted(segments):
        if out and a <= out[-1][1]:
            out[-1] = out[-1][0], max(b, out[-1][1])
        else:
            out.append((a, b))
    return out


def formula(p, u, v):
    def last(x):
        n = (p-1)//x
        return max(0, n if n % 2 else n-1)
    x, y = 2*u+1, 2*v+1
    return Fraction(last(x), x), Fraction(y, last(y)) if last(y) else p*p


def tuples(p):
    for d0 in range(1, (p+2)//4+1):
        a = 1
        while (4*d0*a-1)*a <= p+a:
            for b in range(max(a, p//(4*d0*a)+1), (p+a)//(4*d0*a-1)+1):
                d, r = divmod(a+b, 4*d0*a*b-p)
                if not r:
                    for k in range(1, isqrt(d0)+1):
                        m, r0 = divmod(d0, k)
                        if not r0 and gcd(k, m) == 1:
                            yield a, b, d, k, m
            a += 1


def main():
    total = hits = 0
    successes = []
    for p in [n for n in range(5, 1001, 4) if all(n % t for t in range(2, isqrt(n)+1))] + [3361]:
        best = None
        for a, b, d, k, m in tuples(p):
            total += 1
            x = exits(p, k*b, m*a)
            y = exits(p, k*a, m*b)
            assert x == [formula(p, k*b, m*a)] and y == [formula(p, k*a, m*b)]
            dilation = max(Fraction(1), Fraction(max(x[0][0], y[0][0]), min(x[0][1], y[0][1])))
            root = (2*k*a+1)*(2*m*a+3) >= p
            listed = k == 1 and (
                (b == a+1 and (m <= 3 or (m == 4 and d == 1))) or
                (b == a+2 and m == 1) or
                (a, b, d, m) == (1, 2, 1, 5))
            assert (dilation == 1) == root == listed, (p, a, b, d, k, m)
            hits += root
            best = dilation if best is None else min(best, dilation)
        if best == 1:
            successes.append(p)
        if p in (37, 193, 241, 409, 3361):
            print('p, minimum dilation:', p, best)
    print('tuples with split, synchronized:', total, hits)
    print('synchronized primes:', *successes)


if __name__ == '__main__':
    main()
