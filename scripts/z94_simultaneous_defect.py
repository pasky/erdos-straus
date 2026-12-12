"""One shared hyperbola coordinate under all nonzero split integral defects."""
from math import gcd, isqrt


def divisors(n):
    for i in range(1, isqrt(n)+1):
        if n%i == 0:
            yield i
            if i*i != n:
                yield n//i


def shared(p):
    for x in range(p//4+1, 3*p//4+1):
        k, L = 4*x-p, p*x
        for i in range(3):
            delta = p**i*((p**(3-i)-1)//4)**2
            for a in divisors(gcd(L*L, delta)):
                if (a+L)%k:
                    continue
                b, other = L*L//a, (L*L+delta*k)//a
                assert (b+L)%k == (other+L)%k == 0
                y,z,z1 = (a+L)//k, (b+L)//k, (other+L)//k
                assert 4*x*y*z == p*(x*y+y*z+z*x)
                assert 4*x*y*z1 == p*(x*y+y*z1+z1*x)+delta
                yield i,x,y,z,a


if __name__ == '__main__':
    p,A,U,z = 3361,47,29851,821
    H = (p-1)//4+A
    c = (U+A*z)//2
    b = H*z-c
    assert U*U-(A*A-H)*z*z == -1 and gcd(b,c)==1
    assert (b+c)*(b+p*c)==H*(4*b*c-1)
    print('unit', H,b,c)
    for p in (73,97,193,241,337,409,577,1009,1201,1621,2521,3361,9601,21841):
        print(p, next(shared(p),None))
