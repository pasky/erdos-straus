"""Finite CRT digit sieve for the Dickson prefix theorem. No Dickson prime assumed in output.
Each exceptional residue tested with the full separate prime/cofactor exponent ranges.
"""
from functools import lru_cache
from math import gcd,prod
from z84_cap_to_zero_chords import factors


def box(m,letters,E):
    rs={1%m}
    for t,b,odd in letters:
        js=[*range(-b,b+1)]+([b+2*i for i in range(1,E+1)] if odd else [])
        ds={pow(t,i,m) for i in js};rs={r*d%m for r in rs for d in ds}
    return rs

@lru_cache(None)
def small(m,E):return box(m,[(s,b,s!=2) for s,b in factors((m+1)//4)],E)


def digits(q,E,Y):
    assert Y<q*q
    left={c for c in range(1,q) if pow(c,(q-1)//2,q)==q-1}
    for m in range(3,Y+1,4):
        if m%q==0:
            j=m//q
            for c in list(left):
                p=c if j==1 else c+q*((1-c)*pow(q,-1,j)%j)
                # Moving coprime window: tail p mod m also appears separately from p.
                hit=box(m,[(p,1,False),(p,1,True)],E)
                if any(-pow(d,-1,m)%m in hit for d in small(m,E)):left.remove(c)
        else:
            if -m%q not in left and -pow(m,-1,q)%q not in left:continue
            hit=box(m,[(q,1,True),(pow(q,-1,m),1,True)],E)
            if any(-pow(d,-1,m)%m in hit for d in small(m,E)):
                left.discard(-m%q);left.discard(-pow(m,-1,q)%q)
    return sorted(left)


def crt(rs):
    a=0;m=1
    for s,b in rs:
        a+=m*((b-a)*pow(m,-1,s)%s);m*=s
    return a,m


def semantic(q,c,E,Y):
    # Directly form the actual cofactor *integers* at the composite CRT representative.
    # Treat tail as one letter; this is a tuple model test, not a prime factorization.
    qs=q*q;v=next(c+j*q for j in range(q) if all((c+j*q+m)%qs and ((c+j*q)*m+1)%qs for m in range(3,Y+1,4)))
    rs=[]
    for t in range(2,max(3*Y,q)+1):
        if t==q or factors(t)!=[(t,1)]:continue
        h=1
        while h<16*(Y+1)**2:h*=t
        rs.append((h,1))
    P,L=crt([(qs,v)]+rs); assert gcd(P,L)==1
    count=0
    for m in range(3,Y+1,4):
        A=(m+1)//4
        for i,B0 in enumerate(((P+m)//4,(P*m+1)//4,A)):
            coeff=[];W=B0
            for s,_ in factors(A)+([] if A%q==0 else [(q,1)]):
                b=0
                while W%s==0:b+=1;W//=s
                if b:coeff.append((s,b,s%2==1))
            if i<2:
                assert gcd(W,L)==1
                coeff.append((W%m,1,True))
            else:assert W==1
            if i!=1:coeff.append((P%m,1,False))
            assert m-1 not in box(m,coeff,E)
            count+=1
    return v,count


def colors(q,Y):
    # Reverse enumeration of (4), fixed E=1. Compare incidence levels, not
    # only surviving q-digits. Factor only small integers a and V, not (4).
    from fractions import Fraction as F
    found=set();target=set();h=4; bound=(Y+1)//4
    for m in range(3,Y+1,4):
        if m%q==0 or (m+1)%q==0:continue
        hits=box(m,[(q,1,True),(pow(q,-1,m),1,True)],1)
        if any(-pow(w,-1,m)%m in hits for w in small(m,1)):target.add(m)
    for a in range(1,bound+1):
        if a%q==0:continue
        f=factors(a);P=prod(s**i for s,i in f if i>=2);u=a//P
        if u**h*P**(h-1)>bound**(h-1):continue
        words=[F(1)]
        for s,b in f:words=[w*F(s)**i for w in words for i in [*range(-b,b+1)]+([b+2] if s%2 else [])]
        for V in range(1,bound//a+1):
            if V%q==0 or gcd(a,V)>1 or any(b!=1 for _,b in factors(V)):continue
            m=4*a*V-1
            if m%q==0:continue
            for j in ([-1,0,1,3] if V%2 else [-1,0,1]):
                if any((1+F(q)**i*w*F(4*a)**(-j)).numerator%m==0 for i in (-3,-1,1,3) for w in words):
                    found.add(m);break
    assert found==target,(found-target,target-found)
    print('color elimination vs forward incidences',q,Y,len(found))


def main():
    colors(127,381);colors(379,1895)
    for q,E,k in [(127,1,3),(379,1,5),(1009,1,7),(4001,2,7)]:
        Y=q*k;cs=digits(q,E,Y)
        print(q,E,Y,'good negative digits',len(cs),'first',cs[:5],flush=True)
        if cs and q<=379:print('q2 lift, modeled full boxes',semantic(q,cs[0],E,Y),flush=True)

if __name__=='__main__':main()
