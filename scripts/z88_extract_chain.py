"""Transfers from the opposite product on the first two chain levels."""
from fractions import Fraction
from math import gcd,isqrt
from scripts.z88_extract_balanced import divisors, prime, smaller
from scripts.z88_extract_digits import splits


def twin(p,B,z,m):
    assert prime(p) and p%840 in (1,121,169,289,361,529)
    U=B-m*z
    assert U>0 and (p*z-1)%B==0 and (p*z+1)%U==0
    r=(p*z-1)//B
    V=p-m*r
    s=(B+U)//m
    assert m*s==B+U and V%4==3 and (p+V)%(4*m*U)==0
    e=(p+V)//(4*m*U)
    assert 4*e*B*U==p*s+1
    sol=(m*e*B,m*e*U,p*e*B*U)
    assert min(sol)>0 and sum(Fraction(1,i) for i in sol)==Fraction(4,p)
    print('twin',p,B,z,m,U,V,s,e,sol)


def all_two(p):
    # Reduced k=2, both endpoint letters odd. Exhaust all small e or small U.
    found=set()
    cap=isqrt(p)
    for U in range(1,cap+1,2):
        for B in divisors(p*U+2):
            if B>U and (p*(B+U)+2)%(8*B*U)==0:
                found.add((B,U))
    for e in range(1,cap+1):
        for D in divisors(p*p+16*e):
            U,r=divmod(p+D,8*e)
            if r or U%2==0: continue
            B,r=divmod(p*U+2,D)
            if not r and B>U and B%2:found.add((B,U))
    return sorted(found)


def redistribute(p,B,Q):
    assert prime(p) and p%840 in (1,121,169,289,361,529)
    assert pow(B,(p-1)//2,p)==p-1
    z=pow(p,-1,B)
    U,V=B-2*z,p-2*((p*z-1)//B)
    d,S=(p+B)//8,(U+V)//2
    assert 4*d*V==p*S+1 and d%U and V>U**2 and gcd(U,V)==1
    R=V//Q
    assert Q*R==V and Q>1 and R>1 and gcd(Q,R)==1
    l=Q*((U*pow(Q,-1,R))%R)
    t=V+U-l
    m=l*t//V
    assert m*V==l*t and m>U and d%m==0
    e=d//m
    C=4*e*2*l-p
    h=U*C-B*l
    assert C*t==p*l+2 and h*t==(B*l-2)*(l-U)
    sol=(2*e*l,2*e*t,p*d*V)
    assert sum(Fraction(1,i) for i in sol)==Fraction(4,p)
    print('CRT',p,B,z,U,V,d,l,t,m,e,S,C,sol)


if __name__=='__main__':
    redistribute(14401,191,13)
    redistribute(19609,319,19)
    p,B,z=314329,47,20
    Y=(p+B)//4
    assert pow(B,(p-1)//2,p)==p-1 and not smaller(Y,B)
    for L in (1,2):
        U,V=B-L*z,p-L*((p*z-1)//B)
        d=Y//L
        S=(U+V)//L
        assert U>0 and L*d==Y and 4*d*V==p*S+1 and d%U
        assert not splits(p,(S,V,B,U,d))
        print('miss',p,B,L,U,V,S,d)
    twin(p,B,z,2)
    twin(1140**2+1,5603,2792,2)
    assert all_two(1201)==[]
    twin(1201,155,151,1)
    for p in (1201,1801,3361,1140**2+1,471241):
        D=divisors(3*p+2)
        a=any(i%24==19 for i in D)
        b=any(i%4==3 for i in D) and any(pow(i,(p-1)//2,p)==p-1 for i in D)
        assert a==b
        print('U=3',p,a)
