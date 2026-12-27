"""UNWIND: §7 fan transition intervals, §9 markers and §§9,12 two-tape examples."""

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


def shear(runs):
    a, b, c, d = 1, 0, 0, 1
    for i, t in enumerate(runs):
        if i % 2:
            b -= 2*t*a
            d -= 2*t*c
        else:
            a += 2*t*b
            c += 2*t*d
    assert a*d-b*c == 1
    return a, b, c, d


def negative(q, n):
    out = []
    while n:
        t = -(-q//n)
        if t % 2:
            return None
        out.append(t//2)
        q, n = n, t*n-q
    return out


def gaps(p):
    # Remove exactly the open gaps of length >= 1/p, the only ones which
    # can block a marker. Endpoints of the gap are Farey neighbors. The
    # landing set counts an interval swallowed even with equality at both ends.
    todo = [(0, 1, 1, 0, 1)]  # map (a+b*x)/(q-r*x), next split index j
    result = []
    while todo:
        a, b, q, r, j = todo.pop()
        d = 2*j*q-r
        if d*(d+q) > p:
            continue
        lo = Fraction((2*j+1)*a+b, d+q)
        hi = Fraction(2*j*a+b, d)
        assert hi-lo == Fraction(1, d*(d+q))
        result.append((lo, hi))
        todo.append((a, b, q, r, j+1))
        todo.append((2*j*a+b, -a, d, q, 1))
    return result


def marker_checks(primes):
    seen = active = left = 0
    for p in primes:
        holes = gaps(p)
        for q in range(3, isqrt(p)+1, 2):
            for n in range(2, q, 2):
                c = -p*n % (2*q)
                if c >= q or gcd(q, n) != 1:
                    continue
                u = (p*n+c)//(2*q)
                start, stop = Fraction(2*u-1, p), Fraction(2*u, p)
                ok = not any(l <= start and stop <= h for l, h in holes)
                runs = negative(q, n)
                assert ok == bool(runs)
                seen += 1
                if ok:
                    active += 1
                    a, b, r, d = shear(runs)
                    assert Fraction(b, d) == Fraction(n, q)
                    left += (q-c)*(q+abs(r)) > p
    print('short marker candidates, active, not compulsory:', seen, active, left)
    for p, first, second in [
        (269, [18, 4, 1], [4, 1, 72]),
        (269, [18]+[1]*55+[2], [4, 2]+[1]*6+[45]),
        (1877, [626, 1, 1], [1, 1, 626]),
        (1877, [626, 1, 2, 235, 2], [1, 1, 1096, 1, 235]),
        (24481, [2226, 1, 1, 511, 1, 1, 1, 1, 1], [3, 1, 418, 1, 10201]),
        (33601, [3055, 1, 1, 468, 4, 1, 1, 1, 1], [3, 1, 2296, 1, 13534]),
    ]:
        assert all(p % t for t in range(2, isqrt(p)+1))
        a, b, c, d = shear(first)
        assert c % p == 0 and shear(second) == (d, c//p, p*b, a)
        winding, remainder = divmod(len(first)+len(second)-2, 4)
        assert not remainder
        if p > 269:
            u, v, third = first[:3]
            s, t = second[:2]
            q = 4*s*t-1
            w = q*u-p*t
            r = 4*v*w-q
            assert p > 200*v*v*q*q and pow(q, (p-1)//2, p) == p-1
            assert 0 < 2*w < q and r > 0
            assert third == (w if winding == 1 else w//r+1)
            if p == 33601:
                assert negative(q, 2*w) is None
        print(p, 'f matrix and winding:', (a, b, c, d), winding)


def main():
    total = hits = 0
    successes = []
    primes = [n for n in range(5, 1001, 4) if all(n % t for t in range(2, isqrt(n)+1))] + [3361]
    for p in primes:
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
    marker_checks(primes)


if __name__ == '__main__':
    main()
