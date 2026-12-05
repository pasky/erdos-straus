"""Finite checks of the 255 norm construction and q-primary prefix incidence elimination."""
from math import gcd,isqrt,prod
from itertools import product
from sympy import divisors,isprime
from sympy.external.ntheory import jacobi
from sympy.ntheory.modular import crt
from z83_jug_dyadic import prime,factors


def example():
    # Force explicit representation f at five prescribed distinct quotient marks
    # via y=1 and u solving u^2=-15 mod four splitting primes; p subsequently verified prime.
    l=43;B=256*l*l;rs=[23,31,61,91];H={pow(2,j,255) for j in range(8)}
    from sympy import primerange,sqrt_mod
    ps=[next(w for w in primerange(257,10000) if min(w*h%255 for h in H)==a) for a in rs]
    # p square at 3,5 automatically; force square at 7 and 17 via u congruences.
    mods=ps+[7,17,3,5];vals=[int(sqrt_mod(-15,w)) for w in ps]
    for w in [7,17,3,5]:vals.append(next(x for x in range(w) if jacobi(B*(x*x+15)-255,w)==1))
    a,M=map(int,crt(mods,vals));
    for t in range(1000):
        u=a+t*M;p=B*(u*u+15)-255
        if isprime(p):break
    assert prime(p) and p%840 in (1,121,169,289,361,529)
    x=(p+255)//4;seq=[l]+ps
    assert all(x%w==0 and jacobi(w,255)==-1 for w in seq)
    for i in range(-4,5):
        for E in product((-1,0,1),repeat=5):
            A=2**max(i,0)*prod(w for w,e in zip(seq,E) if e==1);C=2**max(-i,0)*prod(w for w,e in zip(seq,E) if e==-1)
            if (A+C)%255==0:
                assert x%(A*C)==0
                print('p',p,'u',u,'marked primes',seq,'split A,C',A,C);return
    raise AssertionError('no split')


def elimination(z,Y):
    # Generates a SUPERSET of b for the two U/2^j orientations. No primality assumption on U.
    possible=set()
    def add(b):
        if 1<=b<=Y//z:possible.add(b)
    def div(n):return map(int,divisors(n))
    for c in range(1,isqrt(8*z)+1):
        for d in div(z+c):
            if (z+c+d)%(c*d)==0:add((z+c+d)//(c*d))
    t=1
    while 4*t<=Y+1:
        for v in range(1,isqrt(3*z)+1):
            for b in div(v+t):add(b)
            for b in div(t*t*v+1):add(b)
        if t**3>z:
            for W in range(1,3*z//t+1):
                for b in div(t*t*W+1):add(b)
        else:
            for w in range(1,isqrt(8*t*z)+1):
                for d in div(t*z+w):
                    if (t*z+w+t*d)%(w*d)==0:add((t*z+w+t*d)//(w*d))
                for c in div(t*(z+w)):
                    if (t*z+c+t*w)%(c*w)==0:add((t*z+c+t*w)//(c*w))
        t*=2
    actual=set()
    for b in range(1,Y//z+1):
        k=z*b
        if k%8!=7:continue
        f=factors((k+1)//4);tw=f.get(2,0)
        for l,v in f.items():
            if l!=2 and any((l**w*2**j+1)%b==0 or (l**w+2**j)%b==0 for w in range(1,v+1) for j in range(tw+1)):actual.add(b);break
    assert actual<=possible
    print('z,Y',z,Y,'direct b',len(actual),'elimination superset',len(possible))


if __name__=='__main__':
    example()
    for z in [11,23,31,121,529]:elimination(z,90000)
