"""Finite analogue of the R1b digit experiment, not the asymptotic boxes."""
from math import gcd, isqrt


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n)+1))


def squarefree(n):
    return all(n % (d*d) for d in range(2, isqrt(n)+1))


def chi(x, p):
    s = pow(x, (p-1)//2, p)
    return -1 if s == p-1 else s


Q = 12000
primes = [q for q in range(Q+3, 2*Q, 4) if prime(q)]


def test(p):
    pool = {q: set() for q in primes if chi(p, q) == -1}
    first = None
    real = 0
    for e in range(1, 9):
        if not squarefree(e):
            continue
        for b in range(3, 19):
            m = 4*e*b
            h = m*b
            for R in range(5, m, 4):
                if not squarefree(R) or chi(R, p) != 1 or (p+h) % R:
                    continue
                for D in (3, 5, 7, 11, 13, 17):
                    if b % D or gcd(e*R, D) != 1 or chi(-e*p, D) != 1:
                        continue
                    for q, digits in pool.items():
                        A = q*R
                        if (A+1) % m:
                            continue
                        a = -h % q
                        assert chi(a, q) == -1
                        if a in digits:
                            continue
                        digits.add(a)
                        n = p + R*D*((a-p)*pow(R*D, -1, q) % q)
                        U = next(2*A*j for j in range(D) if (e*(2*A*j)**2+p) % D == 0)
                        X, Y, M = U+2*b, U-2*b, D*A
                        assert (e*X*X+n) % M == (e*Y*Y+n) % M == 0
                        assert gcd((X-Y)//2, M) == D
                        f, s = (A+1)//m, (n+h)//A
                        d = f*s-b
                        x, y, z = e*b*d, n*e*b*f, n*e*d*f
                        assert min(x, y, z) > 0 and 4*x*y*z == n*(x*y+y*z+z*x)
                        if n == p:
                            real += 1
                            first = first or (q, R, e, b, D)
    sizes = [len(v) for v in pool.values()]
    print(p, len(sizes), sum(bool(k) for k in sizes), sum(sizes), max(sizes), real, first)


for p in (3361, 8813281, 854655481, 11119687681, 3153419441929, 3189177846574333650961):
    test(p)
