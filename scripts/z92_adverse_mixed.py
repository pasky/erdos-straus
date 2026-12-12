"""Exact fundamental norm-one units and two mixed-root examples at p=3361."""
from math import gcd, isqrt


def first_unit(M):
    a0 = isqrt(M)
    assert M > 100 and M % 4 == 1 and a0*a0 < M
    a, q, m = a0, 1, 0
    u, r, v, s = 1, 0, 0, 1
    for i in range(5000):
        u,r,v,s = a*u+r, u, a*v+s, v
        val = u*u-M*v*v
        if val in (1,4):
            h = isqrt(val)
            assert (u-v) % h == 0
            # Only the very next convergent could have smaller v/h
            # with a changed denominator h=2.
            m=q*a-m
            q=(M-m*m)//q
            a=(a0+m)//q
            uu,vv=a*u+r,a*v+s
            assert h*vv>=2*v or uu*uu-M*vv*vv!=4
            return i,u,v,h
        m = q*a-m
        assert (M-m*m) % q == 0
        q = (M-m*m)//q
        a = (a0+m)//q
    raise AssertionError('no unit in range')


def example(b,c,sign):
    p=3361
    assert pow(c,p//2,p)==p-1 and b%4==c%4==3 and 0<b<p
    E=b*c-p
    M=b*c*p
    j,U,V,h=first_unit(M)
    print('b,c,E,M',b,c,E,M, 'index, denominator, U bits',j,h,U.bit_length())
    regular = (c+1)**2 % (4*E)==0
    minus = (c-1)**2 % E==0
    assert regular == (sign == 1) and minus == (sign == -1)
    if b == 39:
        t_min = min((abs(b+p*t),t) for t in range(-4*b,4*b+1)
                    if t != 1 and t % 4 == 1 and (t*t-1) % (8*b) == 0)
        assert t_min[1] == 25 and E*(p*c-b)*(U-h) >= 2*c*h*t_min[0]**2
    print('regular', regular,'minus',minus)
    paid = 0
    for direction in (-1,1):
        n0,W0=b+sign*p,c+sign
        N=U*n0+direction*p*b*V*W0
        W=U*W0+direction*c*V*n0
        assert N % h == W % h == 0
        N //= h
        W //= h
        assert c*N*N-p*b*W*W==E*(b-p*c)
        if W*W%(4*E):
            print('direction',direction,'unpaid W mod 4',W%4)
            continue
        paid += 1
        D = W*W//E
        a = (1+p*D)//c
        assert a>0 and a%4==3 and a*c==1+p*D
        F = a*b-p
        assert F>0 and N*N==E*F and W*W==D*E and isqrt(D*F)**2==D*F
        if (N-b)%p:
            N=-N
        assert (N-b)%p==0
        t = (N-b)//p
        assert t%4==1 and (t*t-1)%(8*b)==0
        assert t%b not in (1,b-1)
        print('direction',direction,'t mod b, split, bits',t%b,gcd(b,t-1),gcd(b,t+1),t.bit_length())
    assert paid == (2 if sign == 1 else 1)


if __name__ == '__main__':
    example(39,99,1)
    example(51,43031,-1)
