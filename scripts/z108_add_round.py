"""Finite arithmetic checks for ADD §10, no external inputs."""

from math import isqrt


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def check(a, b, d, p):
    e, rem = divmod(4*a*b*d - 1, p)
    assert rem == 0 and (a+b) % e == 0
    c = (a+b)//e
    x, y, z = a*c*d, b*c*d, p*a*b*d
    assert 4*x*y*z == p*(y*z+x*z+x*y)
    return x, y, z


hard = {1, 121, 169, 289, 361, 529}
for d in (3, 7, 11, 15, 19):
    e = d+4
    hits = []
    for t in (1, -1):
        for c in range(1, 3361):
            if (c*e+t) % 4:
                continue
            num = 3*c*c*d*e + 2*c*d*t - 1
            if num % 4 == 0 and num//4 % 840 in hard:
                hits.append((num//4, c, t))
    print(d, 'residues including both signs', len(hits))
    if d < 19:
        assert not hits
    else:
        p = 2368801
        assert (p, 85, 1) in hits and prime(p) and p % 840 == 1
        b = (85*e+1)//4
        print('edge', p, check(3*b-1, b, d, p))

# Read only the input and prime pair, not the determining factors.
p, r, s = 236881, 226129, 10753
assert all(map(prime, (p, r, s))) and p+1 == r+s and p % 840 == 1
b = (3*p+1 + (3*s-2))//(6*s-4)
a = 3*b-2
d, rem = divmod(3*p+1, 4*a*b)
assert rem == 0 and (a+b) % 3 == 0
triple = check(a, b, d, p)
print('decoded', a, b, d, triple, 'correction', triple[0]-r)
