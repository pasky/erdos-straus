"""Round two of TRACE: verify four actual field exits. No ES lookup table."""

from math import gcd

from z126_trace import all_es, bank, check, divisors, factors, prime, reduced, shift


def first_fresh(p, K, n, h):
    for q in range(7, 1000, 4):
        if not prime(q) or not n % q:
            continue
        if (all(pow(z, q//2, q) == q-1 for z in (p, h, p+1))
                and pow(K, q//2, q) == 1):
            return q
    raise ValueError('example exceeds the small search cap')


def pair(p, i):
    n = p+1
    x = y = n//2
    for _ in range(i):
        x, y = y, (4*n-2)*y-x-n*p
    # Check the adjacent-sum identity at this actual integer pair.
    assert 4*n*x*y == (x+y)*(x+y+p*n)
    return x, y


def slot_miss(p, U):
    F = 4*U-p
    return all((d+U) % F and (4*d+1) % F for d in divisors(U, 2))


def launch(p, K, n, h, x, y, r):
    assert prime(p) and p % 24 == 1
    assert all(e == 1 for _, e in factors(K))
    assert x+y == n*h*r and 4*K*x*y == p*h+r*r and gcd(r, h) == 1
    assert x <= y and r <= 2*K*n*h*x and r > 1
    assert all(slot_miss(p, K*n*r*end) for end in (x, y))
    return first_fresh(p, K, n, h)


def pay(p, A, B, inverse):
    m = 4*A*B
    g = (-pow(p, -1, m) if inverse else -p) % m
    C, rem = divmod(A+B, g)
    D, rem2 = divmod(p*g+1 if inverse else p+g, m)
    assert rem == rem2 == 0
    den = (D*C*A, D*C*B, p*D*A*B) if inverse else (D*A*B, p*D*C*A, p*D*C*B)
    check(p, *den)
    print(p, 'I' if inverse else 'II', (A, B), g, den)


def stress(p):
    def pure(a, b):
        d = gcd(a, b)
        return all(q >= 7 and q % 4 == 3 and
                   pow(p, q//2, q) == pow(p+1, q//2, q) == q-1
                   for q, _ in factors((a//d)*(b//d)))

    count = 0
    for triple in all_es(p):
        units = [u for u in triple if u % p]
        other = [u//p for u in triple if not u % p]
        if len(units) == 1:
            assert not pure(*other)
        else:
            assert len(units) == 2 and not pure(*units)
            assert all(not pure(u, other[0]) for u in units)
        count += 1
    assert count
    print(p, count, 'sorted triples, none with a pure (10) ratio')


def main():
    p = 20161
    q = launch(p, 43, 5, 23, 8, 337, 3)
    assert q == 71 and (p+3)//4 == q*q
    assert reduced(p, 43, 5, 23) == [(8, 337, 3)]
    assert all(u % q == 0 for u in pair(p, 35))
    pay(p, 1, q, False)

    p = 2521
    q = launch(p, 38, 1, 7, 1, 118, 17)
    assert q == 43
    _, H = bank(p, 38, 1, 7, *shift(38, 1, 7, 1, 118, 17, 3))
    assert H % 29 == 0
    # L^j in the quadratic algebra L² - (4p+2)L + 1 = 0 modulo q.
    a, b = 1, 0
    for j in range(1, 8):
        a, b = (-b) % q, (a+(4*p+2)*b) % q
        assert ((a, b) == (q-1, 0)) == (j == 7)
    x, y = pair(p, 91)
    assert x % (27*q) == y % q == 0
    pay(p, 27, q, True)

    p = 753001
    for x, y, r in [(10, 2044937, 1717), (13, 1570916, 1319)]:
        q = launch(p, 11, 1, 1191, x, y, r)
        assert q == 19
    x, y = pair(p, 9)
    assert x % q == y % (3*q) == 0
    pay(p, 3, q, True)

    p, q = 3361, 29
    assert pow(p, q//2, q) == pow(p+1, q//2, q) == q-1
    assert all(u % q == 0 for u in pair(p, 14))
    pay(p, 1, q, False)
    stress(p)
    stress(2521)


if __name__ == '__main__':
    main()
