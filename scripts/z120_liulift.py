"""Small exact falsifiers for notes/z120/LIULIFT.md; standard library only."""
from fractions import Fraction
from math import gcd, isqrt, prod


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def square_divisors(x):
    factors, r = [1], 2
    while r * r <= x:
        v = 0
        while x % r == 0:
            x //= r
            v += 1
        if v:
            factors = [d * r**i for d in factors for i in range(2 * v + 1)]
        r += 1
    if x > 1:
        factors = [d * x**i for d in factors for i in range(3)]
    return factors


def equation(p, triple, numerator=4):
    assert all(x > 0 for x in triple)
    assert sum(Fraction(1, x) for x in triple) == Fraction(numerator, p)


def triples(p, numerator=4):
    # Least-denominator enumeration; p is prime, numerator >= 4, so x < p.
    hits = set()
    for x in range(p // numerator + 1, 3 * p // numerator + 1):
        t, b = numerator * x - p, p * x
        for w in square_divisors(x):
            for d in (w, p * w, p * p * w):
                if d > b or (d + b) % t:
                    continue
                y, z = (b + d) // t, (b + b * b // d) // t
                if y >= x:
                    equation(p, (x, y, z), numerator)
                    hits.add((x, y, z))
    return hits


def levels(p, triple):
    return tuple((Fraction(4, p) - Fraction(1, x)).numerator for x in triple)


def check(p, g, a, t, ell, s):
    assert all(prime(w) for w in (p, a, t, ell, s))
    assert p % 4 == 1 and pow(g, (p - 1) // 2, p) == p - 1
    assert a * a < t < ell < s and t % 4 == 3
    assert gcd(a, 2 * p * g * t) == 1 and s % (4 * g * a * a) == 1
    c, rem = divmod(p + t, 4 * g * a)
    assert rem == 0 and gcd(a, c) == 1 and c % ell
    A, n = a * ell, p * s * s
    h, rem = divmod(4 * g * A * A + 1, t)
    assert rem == 0 and (n + t) % (ell * ell)
    C, rem = divmod(n + t, 4 * g * A)
    assert rem == 0 and gcd(A, C) == 1
    B, rem = divmod(n * A + C, t)
    assert rem == 0
    x = g * A * C
    twist = (x, g * B * C, n * g * A * B)
    equation(n, twist)
    assert gcd(*twist) == g and gcd(twist[0] * twist[1], n) == 1
    assert levels(n, twist) == (t, (n * n + 4 * g * C * C) // t, h)
    scaled = {twist[2] // (s * s)}
    labels = set(levels(n, twist))
    if n % t == 1:
        other = (x, n * (x + g * A * A) // t, n * (x + g * C * C) // t)
        equation(n, other)
        assert all(y % n == 0 for y in other[1:])
        assert levels(n, other) == (t, (n + 4 * g * A * A) // t, (n + 4 * g * C * C) // t)
        labels.update(levels(n, other))
        scaled.update(y // (s * s) for y in other[1:])
    x0 = (p + t) // 4
    y0 = p * (x0 + p * g * A**2) // t
    z0 = Fraction(p * x0 * ell**2 + g * c**2, t * ell**2)
    equation(p, (x0, y0, z0))
    assert z0.denominator == ell**2 and (x0 * y0) % ell
    hits = triples(p)
    old = set().union(*(levels(p, w) for w in hits))
    retained = set().union(*hits) & scaled
    g_hit = any(gcd(*w) == g and sum(y % p == 0 for y in w) == 1 for w in hits)
    print(p, 'g', g, 'n-types', 'I+II' if n % t == 1 else 'I', 'solutions', len(hits),
          'old gcd', int(g_hit), 'levels retained', sorted(labels & old),
          'scaled slots retained', sorted(retained))


def certify_11(p, certificate):
    assert prod(certificate) == p - 1 and all(map(prime, certificate))
    assert pow(11, p - 1, p) == 1
    assert all(gcd(pow(11, (p - 1) // w, p) - 1, p) == 1 for w in set(certificate))
    assert p % 840 == 1 and pow(11, (p - 1) // 2, p) == p - 1


def second_pass():
    p = 12907316211316801
    certify_11(p, [2] * 6 + [3, 5, 5, 7, 13, 23, 227, 5659781])
    q, t, a, ell, s = 11, 23, 3, 233, 4872781
    large = (2143, 2203, 3109, 3331)
    x = (p + t) // 4
    assert all(w > 4 * t**2 and prime(w) for w in large)
    assert x == 6 * q * prod(large) and p % t == 1
    for u in (1, 2, 3, 6):
        for w in (1, *large):
            assert (4*q*(u*w)**2 + 1) % t != 0

    def pair(n, label):
        xx = (n + t) // 4
        c, rem = divmod(xx, q * label)
        assert n % t == 1 and rem == 0 and gcd(label, c) == 1
        b, rem = divmod(n * label + c, t)
        assert rem == 0 and (label + c) % t == 0
        ii = (xx, n*q*label*((label+c)//t), n*q*c*((label+c)//t))
        for hit in [(xx, q*b*c, n*q*label*b), ii]:
            equation(n, hit)
            assert gcd(*hit) == q and gcd(xx, n) == 1

    assert prime(ell) and prime(s) and (p*s*s+t) % ell**2 != 0
    assert s % (4*q*a*a*t) == 1 and (4*q*(a*ell)**2 + 1) % t == 0
    pair(p*s*s, a*ell)
    pair(p, a*large[0]*large[1])
    print('two-prime replacement', p, t, 'no one-prime replacement')

    d, a, ell = 9, 199, 33013
    A, Q = a*ell, q*a*ell
    assert prime(a) and prime(ell) and A % d == 1 and (4*q*A*A + 1) % d == 0
    for r in (732740594371, 732451532543):
        assert prime(r) and Q**151 > r**100 > Q**151 // 2**100
        assert pow(-q, (r-1)//2, r) == 1
        t = d*r
        c, rem = divmod(p+t, 4*Q)
        assert rem == 0 and gcd(A, c) == 1 and (4*q*A*A+1) % r
        # All positive divisors of p*x, x=q*A*c; overlaps of factors allowed.
        residues = {j % t for j in square_divisors(c) if c % j == 0}
        for w in (p, q, a, ell):
            residues |= {w*j % t for j in residues}
        assert not any((-j) % t in residues for j in residues)
        print('paid at d', d, 'direct miss at t', t, 'divisor residues', len(residues))


def exceptional_repair():
    p = 8151280647513361
    certify_11(p, [2] * 4 + [3, 5, 7, 31, 156514605367])
    q, d, a, ell = 11, 9, 199, 33353
    R, S, r = 17, 1642610, 413417433311
    A, C, t = a*ell, R*S, d*r
    assert all(map(prime, (a, ell, R, r)))
    assert p**14 < a**100 <= 2**100*p**14 and p**28 <= ell**100 <= 2**100*p**28
    assert p**3 <= d**100 <= p**12 and r**100 <= (q*A)**151 < (2*r)**100
    assert d % 4 == 1 and t % 4 == 3 and gcd(d, r) == 1 and pow(-q, (r-1)//2, r) == 1
    assert gcd(A, C) == gcd(A*R, S) == 1 and 4*q*A*C == p+t
    assert (4*q*A*A+1) % d == 0 and (4*q*A*A+1) % r != 0
    assert R*R % d == 1 and (4*q*(A*R)**2+1) % t == (p*p+4*q*S*S) % t == 0
    b, rem = divmod(p*A*R+S, t)
    hit = (q*A*R*S, q*b*S, p*q*A*R*b)
    assert rem == 0 and gcd(*hit) == q and gcd(hit[0]*hit[1], p) == 1
    equation(p, hit)
    print('exceptional repair', p, 'R', R, 'complement', S, 'level', t)


if __name__ == '__main__':
    for row in [(17, 6, 5, 103, 7753, 353631001), (241, 14, 3, 599, 21377, 72073),
                (409, 7, 3, 11, 23, 7057), (2521, 11, 3, 383, 6529, 5146494013),
                (2689, 13, 3, 3083, 6011, 167077), (3361, 11, 3, 71, 193, 16852177),
                (9769, 19, 3, 4139, 21727, 727777), (19441, 43, 3, 167, 26111, 351397)]:
        check(*row)
    for p in (131, 241):
        assert not triples(p, 8)
    print('numerator 8: no solutions at 131, 241')
    second_pass()
    exceptional_repair()
