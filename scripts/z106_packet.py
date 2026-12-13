"""Finite adverse tests for notes/z106/PACKET.md; no claims of range coverage."""
from math import isqrt


def all_b(p):
    # kx=py+1, 0<k<p, 4y | k+p => y<p/2. Includes x>=p.
    for y in range(1, (p + 1) // 2):
        for k in range(-p % (4*y), p, 4*y):
            x, r = divmod(p*y + 1, k)
            if not r:
                d = (p+k)//(4*y)
                assert x > y and 4*d*x*y == p*(x+y)+1
                yield x, y


def partial(p):
    # D=2 with the t congruence and balance, without imposing the scale or twins.
    for x in range(2, p):
        k = pow(x, -1, p)
        y = k*x//p
        if 10*x < 13*y and (p+k) % 8 == 0 and y % 16 == 2:
            if pow(x*y, (p-1)//2, p) == p-1:
                assert k*x == p*y+1
                yield x, y, k


def divisors(n):
    for i in range(1, isqrt(n)+1):
        if n % i == 0:
            yield i
            if i*i < n:
                yield n//i


def exit_at(p, z, kind):
    n = (p*z + 1 if kind == 'I' else p + z) // 4
    assert z % 4 == 3 and z % p
    return next(((u, v) for u in divisors(n) for v in divisors(n//u)
                 if u <= v and (u+v) % z == 0), None)


def check(p):
    assert p % 8 == 1 and all(p % i for i in range(2, isqrt(p)+1))
    b = list(all_b(p))
    cut = list(partial(p))
    assert not any((p+k) % (4*y) == 0 for x, y, k in cut)
    exits = [sum(exit_at(p, x+y, kind) is not None for x,y,k in cut)
             for kind in ('I', 'II')]
    signed = shifted = 0
    for x, y, k in cut:
        t = y//2
        primes = [l for l in divisors(t) if l > 1 and
                  all(l % i for i in range(2, isqrt(l)+1))]
        if not 1 <= len(primes) <= 4 or any(t % (l*l) == 0 for l in primes):
            continue
        if not all(pow(k, (l-1)//2, l) == pow(-p, (l-1)//2, l) for l in primes):
            continue
        signed += 1
        shifted += any(exit_at(p, -p % (8*l), 'II') for l in primes)
    print(p, len(b), sum(10*x < 13*y for x,y in b), len(cut), *exits,
          signed, shifted, cut[:1])


if __name__ == '__main__':
    print('p all_B balanced_B partial I_at_sum II_at_sum signed shifted first_partial')
    for p in (1129, 1801, 2521, 29761, 3361, 409, 577, 5569, 9601, 83449, 102001):
        check(p)
