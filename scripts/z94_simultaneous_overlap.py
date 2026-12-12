"""Finite stress of the paired conic overlap; see SIMULTANEOUS §§5ff."""
from math import gcd, isqrt


def divisors(n):
    for i in range(1, isqrt(n)+1):
        if n % i == 0:
            yield i
            if i*i < n:
                yield n//i


def reduce_scale(k, e, s):
    # Least g with k | e g². Here k | e s² and g | k, hence g | s.
    return min(d for d in divisors(gcd(k, s)) if e*d*d % k == 0)


def actual(p, b, c, e, h):
    assert (b+c)*(b+p*c) == h*(4*e*b*c-1)
    if h % (b+c):
        return False
    v = h//(b+c)
    assert 4*e*b*c*v == p*c+b+v
    return True


def pairs(p):
    # Deliberately small test primes: O(p log p) scanned (a,d) before filters.
    for a in range(1, isqrt(p)+1):
        for d in range(a+1+(2-p-2*a) % 4, (p-1)//a+1, 4):
            H, rem = divmod(p+1+a+d, 4)
            assert not rem
            k, L = p-a*d, d-a
            delta = L*L-4*k
            if delta <= 0 or H*H % k:
                continue
            for e in divisors(H):
                h = H//e
                for c in range(1, isqrt((L*L*h)//(k*delta))+1):
                    disc = delta*c*c-4*h
                    if disc < 0 or isqrt(disc)**2 != disc:
                        continue
                    s = (L*c-isqrt(disc))//2
                    if L*s < 2*k*c or e*s*s % k or gcd(c,s) != 1:
                        continue
                    g = reduce_scale(k,e,s)
                    X,Y,J = (a+1)*c+s, (a+1)*s+k*c, 4*e*c*s-a-1
                    assert X*Y == h*J and J*(d+1+4*e*c*s) == (4*e*c*c+1)*(4*e*s*s+k)
                    assert k*h % (g*g) == 0
                    left = actual(p, X-c,c,e,h)
                    right = actual(p, (Y-s)//g, s//g,e*g*g//k,k*h//(g*g))
                    assert left == (Y%J == 0) and right == ((k//g)*X % J == 0)
                    F, G = 4*e*c*c+1, 4*e*s*s//k+1
                    j = J//gcd(J, k)
                    assert left == (G%j == 0) and right == (F%j == 0)
                    assert k*abs(F-G) <= 4*H
                    yield a,d,k,e,c,s,g,X,Y,J,left,right


if __name__ == '__main__':
    for p in (37,73,97,193,241,337,409,577,1009,1201,1621,2521,3361,9601,21841,76441,908041):
        packet = list(pairs(p))
        print(p,len(packet),sum(x[-2] or x[-1] for x in packet))
        for test in (lambda x: x[2]>1 and x[-1] and not x[-2], lambda x: not (x[-1] or x[-2])):
            sample = next((x for x in packet if test(x)),None)
            if sample:
                print(' ',sample)
