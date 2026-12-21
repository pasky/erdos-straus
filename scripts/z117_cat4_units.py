"""Finite controls for a proposed Vandiver/local carry route; no external packages."""

from math import isqrt


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def check(p, ell, z):
    assert prime(p) and prime(ell) and (ell - 1) % p == 0
    assert 1 < z < ell and pow(z, p, ell) == 1
    h = (p - 1) // 2
    a_range = range(1, h + 1)
    factors, paired = [], []
    for a in a_range:
        theta = (1 - pow(z, a, ell)) * (1 - pow(z, p - a, ell))
        factors.append(pow(theta, (ell - 1) // p, ell))
        s = pow(a, -1, p)
        paired.append((a*s - 1)//p + ((p-a)*(p-s) - 1)//p)
    weights = [1] * h
    squares = [a*a % p for a in a_range]
    for _ in range(2, p - 1, 2):
        resolvent = 1
        moment = 0
        for i in range(h):
            w = weights[i] * squares[i] % p
            weights[i] = w
            resolvent = resolvent * pow(factors[i], w, ell) % ell
            moment += paired[i] * w
        assert resolvent != 1 and moment % p != 0
    print(f'p={p} ell={ell} z={z}: {h-1} even unit and carry tests passed')


for row in [(241, 1447, 64), (3361, 53777, 11759), (5569, 22277, 16)]:
    check(*row)
p = 5569
assert sum(pow(a, 938, p*p) for a in range(1, p)) % (p*p) == 0
print('p=5569: sum a^938 = 0 mod p^2')
