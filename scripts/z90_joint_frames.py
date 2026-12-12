"""R2: exact sorted Gram boundary at denominator n. Finite diagnostics, not a census."""
from functools import lru_cache
from math import gcd, isqrt
from itertools import product
from sympy import divisors, factorint, isprime


@lru_cache(maxsize=50000)
def r3(n):
    if n % 4 == 0:
        return r3(n//4)
    if n % 8 == 7:
        return 0
    count = 0
    for a in range(isqrt(n//3)+1):
        for b in range(a, isqrt((n-a*a)//2)+1):
            c = isqrt(n-a*a-b*b)
            if c*c == n-a*a-b*b:
                count += (1 if a == c else 3 if a == b or b == c else 6) << sum(i != 0 for i in (a,b,c))
    return count


def triples(n, M):
    for x in range(n//M+1, 3*n//M+1):
        g = gcd(M*x-n, n*x)
        k, B = (M*x-n)//g, n*x//g
        for d in divisors(B*B):
            if d > B:
                break
            if (B+d) % k == 0:
                y, z = (B+d)//k, (B+B*B//d)//k
                if y >= x:
                    assert M*x*y*z == n*(x*y+y*z+z*x)
                    yield x, y, z


def weight(n, M, xyz):
    x, y, z = xyz
    g = gcd(n, x, y, z)
    D = gcd(*(a*b*(M**2)-n*M*(a+b) for a,b in [(x,y),(y,z),(x,z)]))
    assert D % (g*g) == 0
    return D, 8*sum(d*r3(D//(d*d)) for d in divisors(g))


def raw_check(n,M,X):
    x,y,z = X
    def vectors(N):
        lim = isqrt(N)
        for a,b,c in product(range(-lim,lim+1), repeat=3):
            d = N-a*a-b*b-c*c
            if d >= 0 and isqrt(d)**2 == d:
                for t in {isqrt(d), -isqrt(d)}:
                    yield a,b,c,t
    total = 0
    for u in vectors(M*x-n):
        for v in vectors(M*y-n):
            if sum(i*j for i,j in zip(u,v)) != -n:
                continue
            # Kernel vector proportional to (1/x,1/y,1/z)
            if all(z*(y*i+x*j) % (x*y) == 0 for i,j in zip(u,v)):
                total += 1
    assert total == weight(n,M,X)[1]


def sample(n, M):
    a = [(xyz,*weight(n,M,xyz)) for xyz in triples(n, M)]
    no = [x for x in a if not x[-1]]
    if n <= 17:
        for X,_,_ in a:
            if M*X[1]-n <= 70:
                raw_check(n,M,X)
    if n%24 == 1 and isprime(n) and M == 4:
        for X,D,w in a:
            f = factorint(D)
            qs = [q for q in f if q%2 and f[q]%2]
            odd = len(qs)==1 and f[qs[0]]%4==1 and qs[0]%8 in (3,5)
            assert w%192 == 0 and bool(w//192 % 2) == odd
            assert not odd or X[1]%n != 0
    print(n, M, len(a), len(a)-len(no), sum(x[-1] for x in a),
          next((x for x in a if x[-1]), '-'), next(iter(no), '-'))


if __name__ == '__main__':
    print('n M triples lifted totalFrames firstLift firstMiss')
    for n in (5, 13, 17, 73, 97, 193, 241, 409, 577, 1009, 2521, 3361, 9, 25, 49, 81, 121, 105, 4545):
        sample(n, 4)
    for n in (11, 17, 131, 241, 409, 577):
        sample(n, 8)
