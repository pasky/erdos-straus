"""Exact local checks for z86 CARRY; run from repo root."""
from math import gcd, isqrt


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def divs(n):
    return sorted({e for d in range(1, isqrt(n) + 1) if not n % d for e in (d, n // d)})


def anchors(p):
    q = (p + 2) // 3
    assert p % 24 == 1 and all(map(prime, (p, q, (p+1)//2, (2*p+1)//3, (p+3)//4)))
    assert divs(p+2) == [1, 3, q, 3*q]
    return [(a, (p+2)//a) for a in divs(p+2)]


def check(p):
    """All reduced opposing pairs, including both orientations in II."""
    bases = anchors(p)
    limit = 3*p//4
    table = [[] for _ in range(limit+1)]
    for i in range(1, limit+1):
        for n in range(i, limit+1, i):
            table[n].append(i)
    mins = {}
    counts = [0, 0]
    for x in range(p//4+1, limit+1):
        k = 4*x-p
        D = table[x]
        residues = {}
        for d in D:
            residues.setdefault(d % k, []).append(d)
        for f in D:
            for i, t in enumerate((p*f, f)):
                for e in residues.get(-t % k, ()):
                    if gcd(e, f) > 1:
                        continue
                    assert not x % (e*f)
                    u = (t+e)//k
                    y, z = u*(p*x//t), u*(p*x//e)
                    assert 4*x*y*z == p*(y*z+x*z+x*y)
                    if i:
                        v, d, h = 1, 4*(x//(e*f))*e*e, 4*(x//(e*f))*e*u-1
                    else:
                        v, d, h = f, e, u
                    assert h*k == p*v+d
                    counts[i] += 1
                    for A, B in bases:
                        n, j = v*(k-A), v*B-h
                        assert n and j
                        g = gcd(n, j)
                        H = max(abs(n), abs(j))//g
                        assert H**(2+i)*1000 >= p
                        row = H, k, e, f, A, B
                        mins[i] = min(row, mins.get(i, row))
    print('full', p, counts, mins)


if __name__ == '__main__':
    for p in (266401, 471241, 2031121, 322030801):
        print(p, anchors(p))
    check(266401)
