"""WINDSEMI §14: exact period-product comparisons and coefficient checks."""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd
from pathlib import Path

from z114_eisen_theta import jacobi,phi
from z116_windsemi_labels import cost
from z116_windsemi_null import HARD,STAR


def periods(n,q):
    s=cost(n,q)
    r=pow(q,-1,n)
    t=(q*r-1)//n
    z=9-phi((q,t,n,r))-s
    return q*s-n,t+q*z   # 4U,4V


def path(q,k):
    # First column gives the R,L word by subtractive Euclid, ending in L.
    a,b=k,q
    word=[]
    while a and b:
        if a>b:
            word.append('R')
            a-=b
        else:
            word.append('L')
            b-=a
    assert a==1 and not b
    u,v=1,2
    c,d=0,1
    for w in word:
        if w=='L':
            if d%2==0:
                u+=1
            else:
                v+=1
            c+=d
        else:
            if c%2==0:
                u-=1
            else:
                v-=1
            d+=c
    assert c==q and d==pow(k,-1,q)
    return u*q+k,v*q+d


def atlas():
    counts=Counter()
    second=(0,)
    for C in range(1,151):
        q=4*C-1
        for k in range(1,q):
            if gcd(k,q)>1:
                continue
            n=(3-k)%4*q-k
            while n<=q:
                n+=4*q
            assert n%4==1
            U,V=periods(n,q)
            assert (U,V)==path(q,k)
            if min(U,V)<=0:
                counts['nonpositive']+=1
                continue
            Q=Fraction(U*V,(q+1)**3)
            w=pow(k,-1,q)
            if k==1 or (k*w==q+1 and w%2==0):
                assert Q==1
                counts['peak']+=1
            else:
                assert 16*Q<=9
                second=max(second,(Q,q,k))
                counts['nonpeak']+=1
    print('all unit classes at C<=150',sorted(counts.items()),'second',second)


def coefficients():
    # Coefficients in a grid polynomial of multidegree <=3: exact interpolation
    # by tensor products of the four univariate cardinal polynomials on 0..3.
    weights=((6,-11,6,-1),(0,18,-15,3),(0,-9,12,-3),(0,2,-3,1))
    for i,j in product(range(4),repeat=2):
        assert sum(t*j**r for r,t in enumerate(weights[i]))==6*(i==j)
    for n in (3,5):
        grid=list(product(range(4),repeat=n))
        for base in product((1,2),repeat=n):
            if n==3 and base[:2]==(1,1):
                base=(1,3,base[-1])  # R exponent 1 with a odd already pays
            c,d=0,1
            slots=[]
            for i,z in enumerate(base):
                if i%2:
                    slots.append(c%2)
                    d+=c*z
                else:
                    slots.append(d%2)
                    c+=d*z
            if c%2==0:
                continue
            if all(slots[::2]) and sum(z for z,s in zip(base[1::2],slots[1::2]) if not s)>=2:
                continue   # u<0 regardless of lengths
            val={}
            for point in grid:
                k,t,q,w=1,0,0,1
                h=[1,2]
                for i,(z,x,s) in enumerate(zip(base,point,slots)):
                    if i%2:
                        t+=k*(z+x)
                        w+=q*(z+x)
                        h[s]-=z
                    else:
                        k+=t*(z+x)
                        q+=w*(z+x)
                        h[s]+=z+x
                u,v=h
                val[point]=9*(q+1)**3-16*(q*u+k)*(q*v+w)
            for j in range(n):
                def term(point):
                    s=sum(weights[i][point[j]]*val[point[:j]+(i,)+point[j+1:]] for i in range(4))
                    assert s%6==0
                    return s//6
                val={point:term(point) for point in grid}
            small=min(val.values())
            assert small>=0
            assert all(t>0 or (power==(0,)*n and base==(1,2,2)) for power,t in val.items())
            print('row',''.join(map(str,base)),'coeff min/max',small,max(val.values()))


def first(n):
    for q in range(3,min(400001,n),4):
        k=-n%q
        if not k or (q+1)%(2*k) or jacobi(n,q)!=-1:
            continue
        U,V=periods(n%(4*q)+4*q,q)  # same path, avoid a long subtractive K loop
        assert U*V==(q+1)**3
        w=(q+1)//k
        if w%4==0:
            a,b,c,D=k,(n+k)//q,1,w//4
        else:
            a,b,c,D=1,(n*w+1)//q,w,k//4
        assert 4*D*a*b*c==n*c+a+b
        return q,k,w,a,b,c,D
    return ()


def screened(name):
    path=Path(f'data/z58/screens/{name}.txt')
    return tuple(int(s.split()[0]) for s in path.read_text().splitlines() if s and s[0].isdigit())


def main():
    coefficients()
    atlas()
    L=HARD+STAR+(76441,2238327841,4367159449)+screened('gstar_zeros')+screened('r8_zeros_1e10')
    print('n: first negative peak q k (q+1)/k; then a b c D')
    for n in dict.fromkeys(L):
        t=first(n)
        assert t and (n not in STAR or t[5]>1)
        print(n,*t)
    L=(9,25,49,121,625,105,1465,3865,4545,10305,12145,39361,67425)
    for n in L:
        assert not first(n)
    print('misses (q<n)',*L)


if __name__=='__main__':
    main()
