"""One-prime relative negative digit tests, z88 EXTRACT §§9–10."""
from fractions import Fraction
from math import gcd, prod
from itertools import product
from scripts.z88_extract_strip import factors, prime


def rows(p,H):
    seen = set()
    for B in range(3,H+1,4):
        if pow(B,(p-1)//2,p) != p-1:
            continue
        a = (-pow(p,-1,B)) % B
        q = (p*a+1)//B
        s = q+a
        Y = (p+B)//4
        assert 4*Y*q == p*s+1 and s%4==3 and s<=p and s not in seen
        assert a*(p+H)<=s*H and pow(q,(p-1)//2,p)==p-1
        seen.add(s)
        yield s,q,B,a,Y


def splits(p,row):
    s,q,B,a,Y = row
    F = list(factors(q))
    n = len(F)
    F.extend(factors(Y))
    found = set()
    for z in product((-1,0,1), repeat=len(F)):
        b = prod(r for r,k in zip(F,z) if k==1)
        t = prod(r for r,k in zip(F,z) if k==-1)
        if b>t or (b+t)%s:
            continue
        if Y%a:
            for i in (-1,0,1):
                c = prod(r for r,k in zip(F,z[:n]) if k!=i)
                assert 4*s <= 4*c*c + c**4*B*B
        d,e = (b+t)//s, Y*q//(b*t)
        out = (e*b*d,e*t*d,p*Y*q)
        assert min(out)>0 and sum(Fraction(1,i) for i in out)==Fraction(4,p)
        found.add((b,t))
    return sorted(found)


def test(p,H,small=False):
    assert prime(p) and p%8==1 and (H+1)**3<p
    data = list(rows(p,H))
    if small:
        brute = set()
        for s in range(3,p+1,4):
            for a in range(1,1+s*H//(p+H)):
                q = s-a
                if (p*s+1)%(4*q)==0 and pow(q,(p-1)//2,p)==p-1:
                    brute.add((s,q))
        assert brute == {(s,q) for s,q,*_ in data}
        for row in data:
            print('row',p,row,splits(p,row))
    print('cost prefix',p,H,len(data),'distinct digits',len({a for _,_,_,a,_ in data}),
          'direct',sum(Y%a==0 for _,_,_,a,Y in data))
    return data


if __name__ == '__main__':
    for p,H in ((1801,11),(3049,12),(15241,21),(28921,29)):
        test(p,H,True)
    p=1140**2+1
    for row in test(p,108):
        print('near',row,splits(p,row))
    test(3153419441929,14000)
