"""AP supply at the n=5 example. Factor proposals from SymPy, certified here."""
from fractions import Fraction
from functools import cache
from math import gcd, prod
from sympy import factorint


@cache
def factors(n):
    if n == 1:
        return ()
    if n == 2:
        return (2,)
    fs = tuple(int(t) for t, m in factorint(n).items() for _ in range(m))
    assert prod(fs) == n
    for t in set(fs):
        certify(t)
    return fs


@cache
def certify(n):
    if n == 2:
        return
    # Lucas: the indicated unit has order n-1.
    primes = set(factors(n-1))
    assert any(pow(x, n-1, n) == 1 and
               all(pow(x, (n-1)//l, n) != 1 for l in primes)
               for x in range(2, 500))


def divs(n):
    out = {1}
    for t in factors(n):
        out |= {x*t for x in out}
    return out


def check_miss():
    p = 3361
    certify(p)
    assert factors(p-2) == (3359,)
    assert all(t % 8 != 7 for t in divs(p+2))
    candidates = []
    for a in range(1, (p-3)//2 + 1):
        u, v, n = 1, 2*a, 1
        while v+u <= p-2:
            if n % 2 and v+u == p-2:
                candidates.append((a, n, v-u))
                assert (p+2) % (v-u)
            n += 1
            u, v = v, u+2*a*v
    print('3361, second condition only:', candidates)


def check():
    a, n = 17, 5
    u, v = 0, 1
    for _ in range(n):
        u, v = v, u + 2*a*v
    D, h = v*v-u*u, a*u*u
    Q = 8679
    p = D*Q - 4*h
    certify(p)
    assert p % 840 in (1, 121, 169, 289, 361, 529)
    print('p, class, u, v, h, D, Q:', p, p % 840, u, v, h, D, Q)
    assert (p+2) % (v-u) == (p-2) % (v+u) == 0
    assert gcd(p, h) == 1 and D % 4 == 3 and ((D+1)//4)**2 % h == 0
    X = (p+Q)//4
    triple = X, p*(X+h)//Q, p*(X+X*X//h)//Q
    assert sum(Fraction(1, t) for t in triple) == Fraction(4, p)
    print('solution:', triple)
    assert all(t % 8 in (1, 3) for t in factors(p+2))
    assert not any((p-2) % (t+2) == 0 for t in divs(p+2))
    for sign in (1, -1):
        roots = [(t+sign)//2 for t in divs(p+2*sign) if (t-sign) % 4 == 0]
        for H in roots:
            assert all(d % 4 != 3 or ((d+1)//4)**2 % H for d in divs(p+4*H))
        print('sign, factors, missed H count:', sign, factors(p+sign*2), len(roots))


if __name__ == '__main__':
    check_miss()
    check()
