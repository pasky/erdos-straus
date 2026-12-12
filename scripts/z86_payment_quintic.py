"""Integer controls for PAYMENT §§7–9. No large Pell integers are evaluated."""
from functools import cache
from math import gcd, isqrt

# Complete distinct-prime lists for a few n-1 whose trial division would
# take too long. Smaller lists are regenerated. Primality by Lucas criterion.
FACTORS = {
    1112963486964926567: [2, 556481743482463283],
    556481743482463283: [2, 11, 25294624703748331],
    25294624703748331: [2, 3, 5, 7, 17, 223, 461, 743, 92761],
    14088145458035569: [2, 3, 661, 953, 465927377],
    222592698025967821: [2, 3, 5, 401, 3361, 17539, 156943],
    552759903146567: [2, 23, 563, 21343729367],
    21343729367: [2, 10671864683],
    10671864683: [2, 17, 313878373],
    110551994735821: [2, 3, 5, 11, 2521, 4663, 14249],
    35166258149669287: [2, 3, 6053, 95153, 10176109],
    12460897039: [2, 3, 41, 3011, 16823],
    7033251742449869: [2, 13, 1009, 92927, 1442513],
}


@cache
def prove(n):
    if n < 10**9:
        assert n >= 2 and all(n % d for d in range(2, isqrt(n)+1))
        return
    z = n-1
    for p in FACTORS[n]:
        prove(p)
        assert z % p == 0
        while z % p == 0:
            z //= p
    assert z == 1
    assert any(pow(a, n-1, n) == 1 and
               all(pow(a, (n-1)//p, n) != 1 for p in FACTORS[n])
               for a in range(2, 1000))


def ls(a, p):
    prove(p)
    t = pow(a, (p-1)//2, p)
    assert t in (1, p-1)
    return 1 if t == 1 else -1


def pattern(p, D, g):
    R = 2*p*D
    lam = R*R+5*R+5
    H, L, N = lam-4*R, lam//g, lam-R
    assert p % 840 in (1, 121, 169, 289, 361, 529)
    assert D % 4 == 3 and R % 5 == 1 and g % 40 == 9
    assert g*L == lam and N % 5 == 0
    assert min(H, L, g, N//5, D) > 5
    assert len({p, D, g, L, H, N//5}) == 6
    for z in (p, D, g, L, H, N//5):
        prove(z)
    assert ls(g, p) == -1 and ls(L, g) == 1
    assert ls(H*g, D) == ls(L, D) == -1
    assert H % 8 == L % 8 == 7
    # Test all eight possible squarefree splits, using only the two local
    # conditions and deletion of the smaller-unit case.
    candidates = []
    for A in [g, L, H, g*L, g*H, L*H, lam*H]:
        C = lam*H//A
        if all(ls(-C if A % v == 0 else A, v) == 1 for v in (g, L, H)):
            candidates.append(A)
    assert candidates == [H*g]
    print('pattern', p, D, g, 'L', L, 'H', H, 'N/5', N//5)


def local():
    for l, r in [(3, 1), (7, 3), (11, 3), (13, 7), (17, 4), (19, 1),
                 (23, 1), (29, 1), (31, 4), (37, 2)]:
        H = r*r+r+5
        lam = H+4*r
        assert (r*H*lam*(lam-r)) % l != 0
        if l >= 11:
            assert (r+1)*((r+1)*H-2*r) % l != 0 and ls(-H*lam, l) == -1
    for l, r in [(3, 1), (5, 1), (7, 3)]:
        H = r*r+r+5
        B = H+2*r
        X, Y = -H*(1+r)+r, -H+r
        for x in range(l):
            for y in range(l):
                if (x*x-H*(H+4*r)*y*y-1) % l:
                    continue
                if (l == 3 and x == 1) or (l == 5 and y):
                    continue
                s = (-(x-B*y)*X-2*r*y*Y-r)*pow(H, -1, l) % l
                assert s != 0
    print('local checks OK')


if __name__ == '__main__':
    for row in [(1009, 92927, 2822129), (2521, 4663, 85750289),
                (3361, 156943, 14088145458035569)]:
        pattern(*row)
    local()
