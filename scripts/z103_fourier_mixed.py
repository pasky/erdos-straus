"""Exact scalar witnesses and simultaneous-shift dual for the even-D example."""
from fractions import Fraction as F
from math import gcd, isqrt, prod

from z103_fourier import SCALE, cosine
from z103_fourier_lp import box, phi, prime, proj, proper

P = 22071059353921
T, M = 355, 2995297
A, C, V, B = 41, 761, 569, 310801
Q = 176854289
X, Y = 91, 214
MOMENTS = ((11,2,0,-3),(4,-2,-2,-2))


def mul(n):
    return MOMENTS[n//7][min(n%7,7-n%7)]


def lo(k):
    return -F(cosine(7,7-2*k),SCALE)


def hi(k):
    return F(cosine(7,2*k),SCALE)


def mass(y,j,low):
    def term(k):
        a = mul(k)+y*mul(k+7)
        return a*(lo(k*j) if (a>0)==low else hi(k*j))
    return (mul(0)+y*mul(7)+2*sum(term(k) for k in (1,2,3)))/154


def score_squared_lower(y,j):
    if j==0:
        return F(0)
    terms = [2-2*y*(hi(i*j) if y>0 else lo(i*j)) for i in (1,2)]
    terms.append(2-2*hi(4*j))
    assert min(terms)>0
    return prod(terms)


def check_scalar():
    scale = 10**5
    score = 0
    for y in (1,-1):
        for j in range(7):
            lower,upper = mass(y,j,True),mass(y,j,False)
            assert 0<lower<=upper<1
            score += isqrt(int(lower*score_squared_lower(y,j)*scale**2))
    print('single-shift lower bound',F(score,scale))
    assert score>818*scale//100


def main():
    for q in (A,C,V,B,Q,34849,659723):
        prime(q)
    assert P-1 == 2**6*3*5*34849*659723 and pow(11,P-1,P)==1
    assert all(gcd(pow(11,(P-1)//q,P)-1,P)==1 for q in (2,3,5,34849,659723))
    t2=T*M
    K=(P+T)//4
    J=(P+t2)//4
    assert P%840==361 and K==A*C*V*B and J==A*C*Q and gcd(K,J)==A*C
    assert X**7%T==1 and Y**2%T==1 and V%T==Y
    residues = {(s*(Y**i)*X**j)%T:(s,i,j) for s in (1,-1) for i in (0,1) for j in range(7)}
    assert len(residues)==28
    assert [residues[q%T] for q in (A,C,B,Q)]==[(-1,1,5),(-1,1,1),(-1,1,4),(-1,0,4)]
    assert phi(T)==280 and phi(t2)%280==0
    print('P',P,'levels',T,t2,'inflation index',phi(t2)//280)
    def moment(v):
        s,i,j=residues[v]
        return s*F(mul(7*i+j),11)
    lower=proper(T,(A,C,V,B),(1,)*4,moment)
    upper_ds=box((A,C,Q),(1,)*3)
    assert len({proj(t2,d) for d in upper_ds})==8
    # The upper proper Gram is genuine since the projective map is injective.
    assert len(lower)==14
    for d in box((A,C),(1,1)):
        assert K%(d*V)==0 and J%d==0 and (J//d-K//d)%T==0
    check_scalar()
    # Average the two shifts. The y=-1 sector drops; for y=1 the three
    # conjugate pairs of powers exhaust all nontrivial seventh roots.
    assert {i*j%7 for i in (1,2,4) for j in (1,-1)}==set(range(1,7))
    energy = F(6*7,14)
    print('mixed energy',energy,'tau(K)*energy',16*energy,'required',8**2)
    assert 16*energy<8**2


if __name__=='__main__':
    main()
