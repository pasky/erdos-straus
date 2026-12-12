"""Balanced secondary lifts, z88 EXTRACT R2b. No enumeration of huge spheres."""
from fractions import Fraction
from math import gcd, isqrt
from scripts.z88_extract_digits import rows, splits, prime, factors


def divisors(n):
    ds={1}
    for r in factors(n):
        ds |= {r*x for x in ds}
    return sorted(ds)


def smaller(Y,B):
    # all completions at Y: ratios of divisors of pY via equivalent complementary pair
    return any((d+Y)%B==0 or (4*d+1)%B==0 for d in divisors(Y**2))


def audit(p,row,l,t):
    s,q,B,a,Y=row
    k=(l+t)//s
    e=q*Y//(l*t)
    assert l+t==k*s and e*l*t==q*Y
    sol=(e*k*l,e*k*t,p*q*Y)
    assert min(sol)>0 and sum(Fraction(1,i) for i in sol)==Fraction(4,p)
    C=4*e*k*l-p
    h=a*k*C-B*l
    assert h*(p+C)==k*(C-B)*(a*C-1)
    j,v=divmod((h-a*k*B)*(h-k),l)
    assert not v and 4*a*k*k*h*e*j==(B*(h-a*k*B)+j)*(B*(h-k)+j)
    return (l,t,k,C,h,j)


def detect(p,row):
    s,q,B,a,Y=row
    L=[]
    delta=(a*B)**2+4*B*q
    root=isqrt(delta)
    C,rem=divmod(root+a*B+2,2*a)
    if root**2==delta and not rem and C>B and C%4==3:
        X=a*C-1
        G=gcd(B,X)
        k,l=B//G,X//G
        L.append(audit(p,row,l,k*s-l))
        assert L[-1][3:5]==(C,k)
    def poly(E):
        V=4*a*E-2*B
        return E*V*(1+a*V)
    lo,hi=B//(2*a)+1,Y*B**2+1
    while lo<hi:
        mid=(lo+hi)//2
        if poly(mid)<Y*B**2: lo=mid+1
        else: hi=mid
    if poly(lo)==Y*B**2:
        W=4*a*lo-B
        assert (W**2+4*lo)%B==0
        z=Fraction(W*(1+a*(W-B)),B**2)
        l,k=z.numerator,z.denominator
        L.append(audit(p,row,l,k*s-l))
        assert L[-1][5]==a*k*B**2
    return L


if __name__=='__main__':
    for p,H in ((1140**2+1,108),(4189609,99),(418321,11),(28921,29),(44908983961,55)):
        assert prime(p) and p%840 in (1,121,169,289,361,529)
        checked = set()
        for row in rows(p,H):
            s,q,B,a,Y=row
            if (p==4189609 and B!=99) or (p==44908983961 and B!=55): continue
            if Y%a==0: continue
            checked.add(B)
            out=detect(p,row)
            if p<10**8:
                for l,t in splits(p,row):
                    rec=audit(p,row,l,t)
                    if l+t==s and rec not in out:
                        print('other',p,B,rec)
            if B==99: assert not smaller(Y,B)
            if p==1140**2+1: assert not out
            if p in (4189609,418321,44908983961):assert out
            print(p,B,a,'rank',a//gcd(a,Y),'Y hit',smaller(Y,B),'extracted',out)
        assert checked and (p!=1140**2+1 or len(checked)==7)
    for B,x,y in ((43,1,31),(71,1,54)):
        p=1140**2+1
        Y=(p+B)//4
        z=(p*x+y)//B
        assert p*x+y==B*z and Y%(x*y)==0
        s=(z+x)//y
        assert s*y==z+x
        out=(Y,(Y//x)*z,p*(Y//y)*z)
        assert sum(Fraction(1,i) for i in out)==Fraction(4,p)
        print('transfer',B,s,out)
