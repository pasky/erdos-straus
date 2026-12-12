"""R2b: fixed-input sign switches, 2-payment and certified fresh-factor tests."""
from fractions import Fraction
from math import gcd, isqrt, prod


def phi(x):
    return x**4-x**3+x*x-x+1


def prime(x):
    if x < 10**13:
        return x >= 2 and all(x%d for d in range(2,1+isqrt(x)))
    factors = {
        2130327223515761665891948598864441: [2,2,2,5,37,41,109,16349,64921,117529,48073,53709559],
        165009908520478653740879882510291: [2,5,653,9013,5039,1432491479,388410592781],
    }[x]
    # Full Lucas order criterion, potentially different witness per prime divisor.
    return prod(factors)==x-1 and all(prime(q) and any(
        pow(a,x-1,x)==1 and gcd(pow(a,(x-1)//q,x)-1,x)==1 for a in range(2,128))
        for q in set(factors))


def reseed(p, w, factors):
    assert prime(p) and all(map(prime,factors)) and prod(factors)==phi(w)
    ds = [1]
    for q in factors:
        ds += [d*q for d in ds]
    seeds = [g for g in ds if (p*g+1)%w==0]
    print('new core candidates',p,w,seeds)
    assert not seeds


def unit(D, modulus=None):
    u = isqrt(D)
    r, den, c, X, x, Y, y = 0,1,u,1,u,0,1
    for n in range(1,60001):
        r = c*den-r
        den = (D-r*r)//den
        if den==1 and n%2==0:
            assert (x*x-D*y*y-1)%modulus==0 if modulus else x*x-D*y*y==1
            return n,x,y
        c = (u+r)//den
        X,x,Y,y = x,c*x+X,y,c*y+Y
        if modulus:
            x,y=x%modulus,y%modulus
    raise ValueError('outside convergent budget')


def sign_miss():
    p = 2521
    assert prime(p)
    for a in range(1,isqrt(p+1)+1):
        if (p+1)%a:
            continue
        b = (p+1)//a
        L = (a+b)**2+a+b-1
        H = L-4*p
        D = L*H
        assert gcd(H,p)==1 and D%8==5 and isqrt(D)**2 < D
        steps,x,y = unit(D,H)
        assert x%H!=H-1
        print('miss',p,a,b,H,steps,x%H)


def reroute():
    p,a,b,G = 2521,107,26176,1111
    assert a*b==p*G+1 and phi(a)%G==0 and prime(p)
    L = ((a+b)**2-a-b-1)//G
    assert L == 621755 and L%p and L*G==(a+b)**2-a-b-1
    H,B,N = L-4*p,L-2*p,L-p
    D = L*H
    M = 1024*H*N
    steps,x,y = unit(D,M)
    u,z = 1,0
    for _ in range(4):
        u,z = (u*x-D*z*y)%M,(z*x-u*y)%M
    assert u%H==1
    X,Y = H*a+p,H*b+p
    s,r = divmod(((u-B*z)*X+2*p*z*Y-p)%M,H)
    t,j = divmod(((u+B*z)*Y-2*p*z*X-p)%M,H)
    assert r==j==0 and gcd(s-1,t,N)==2 and gcd(s,t-1,N)==1
    assert s%4==3 and t%64==48
    print('reroute',p,L,steps,s%1024,t%1024)


def turn(p,a,n,v):
    b = (p+1)//a
    assert prime(p) and a*b==p+1 and p%840 in [1,121,169,289,361,529]
    L = (a+b)**2+a+b-1
    H,B = L-4*p,L-2*p
    D = L*H
    steps,x,y = unit(D)
    assert n%2 and x%H==H-1
    if n<0:
        y = -y
    u,z = 1,0
    for _ in range(abs(n)):
        u,z = x*u+D*y*z,x*z+y*u
    X,Y = p-H*a,p-H*b
    s,r = divmod(-(u-B*z)*X-2*p*z*Y-p,H)
    t,j = divmod(2*p*z*X-(u+B*z)*Y-p,H)
    assert not r and not j and min(s,t)>0
    g = (s*t-1)//p
    assert p*g+1==s*t and g*L==(s+t)**2-s-t-1
    assert phi(s)%g==phi(t)%g==0 and gcd(s,t-1)==1 and gcd(s-1,t)==2**v
    assert (s-1)%(2**(v+1))==2**v and t%(4*2**(4*v))==3*2**(4*v)
    k = s*(t+1)-1
    w = k//(2**v)
    assert w%2 and gcd(w,p*t)==1
    f = (t+1)*g
    m,d = divmod(1+k**5, f)
    K,l = divmod(p+m,4)
    assert not d and not l and K%k==0
    y = p*K*f
    Z = Fraction(y,k**5)
    assert Z.denominator == w**4 and Z==Fraction(p*(k**4+t),4*k**4)
    assert Fraction(1,K)+Fraction(1,y)+1/Z == Fraction(4,p)
    print('turn',p,a,b,L,steps,n,s%1024,t%1024,w.bit_length(),
          'square divisors q² (2≤q<300, q prime)',[q for q in range(2,300) if prime(q) and w%(q*q)==0])


if __name__ == '__main__':
    sign_miss()
    reroute()
    turn(1009,101,-5,1)
    turn(4729,55,25,2)
    reseed(110881,859335,[31,14251,218745911,5642902151])
    reseed(12103561,214838237,[2130327223515761665891948598864441])
    reseed(2359316048161,962352598593,[90505451,57431761,165009908520478653740879882510291])
