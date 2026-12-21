"""Square slack (§7): test necessary norm identities for words of ANY length."""
from math import gcd, isqrt

from z115_crtwind_switch import exits


def states(p):
    """One orientation per state. Ranges for both sheets from the smaller factor."""
    for k in range(3, p, 4):
        D = (p-k)//2
        inv = pow(2, -1, k)
        pinv = pow(2*p, -1, k)
        for w in range(isqrt(D)+1):
            d = 2*w*w-D
            if gcd(d, k) != 1:  # a common factor would divide p*h
                continue
            n = (k*p+d*d)//4
            limit = isqrt(n)
            # h, coefficient of d mod k in the small factor, small=s?
            for h, coef, rev in ((1, inv, False), (p, pinv, False), (p, p*inv, True)):
                for small in range(coef*d % k, limit+1, k):
                    if n % small:
                        continue
                    r, s = small, n//small
                    if rev:
                        if r == s:
                            continue
                        r, s = s, r
                    a, rem = divmod(2*h*r-d, k)
                    b, rem2 = divmod(2*s-h*d, k)
                    assert not (rem or rem2)
                    if min(a, b) > 0:
                        yield k, d, w, h, a, b, r, s


def primitive(p, x, y):
    """Absolute norm of (x+y√p) divided by the square of its O_K content."""
    c = gcd(x-y, 2*y)  # basis 1, (1+√p)/2
    n, rem = divmod(abs(x*x-p*y*y), c*c)
    assert rem == 0 and n > 1 and n % p
    return n


def check(p):
    assert p % 8 == 1
    solutions = set()
    count = diag = comparable = 0
    for k, d, w, h, a, b, r, s in states(p):
        M, A, B = (p+k)//4, (a+1)//2, (b+h)//2
        delta = 4*A*B-h*A-B
        assert a % 2 and b % 2 and (h == 1 or b % p)
        assert k*a*b+d*(a*h+b) == p*h
        assert p*A*A-a*a*w*w == r*delta and p*B*B-b*b*w*w == s*delta
        assert p*A*B+a*b*w*w == delta*(M+w*w) and a*B+b*A == delta
        if not w:
            sol = tuple(sorted((M, p*A, p//h*B)))
            assert sol[0] == M and sol not in solutions
            solutions.add(sol)
            continue
        x = primitive(p, a*w, A)
        y = primitive(p, b*w, B)
        z = primitive(p, M+w*w, w)
        if a*h == b:
            assert a == b == h == 1 and w*w == d
            diag += 1
            continue
        primitive(p, a*b*w*w-p*A*B, (B-h*A)*w)
        count += 1
        lo, hi = sorted((x, y))
        if z == x*y or hi == z*lo:
            comparable += 1
            assert lo % z and z % lo, (p, k, w, h, a, b, x, y, z)
    assert solutions == set(exits(p))
    print(p, len(solutions), diag, count, comparable, 0)


if __name__ == '__main__':
    print('p marks diagonal off_diagonal product_or_ratio survivors')
    for prime in (241, 2521, 3361, 12721, 28921, 51913):
        check(prime)
