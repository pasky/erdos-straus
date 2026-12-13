"""Cross-check the oriented one-donor switch against an independent enumeration of words."""
from math import gcd, isqrt
from sys import argv
from z107_potential_bank import triples


def donors(p, binary):
    out = set()
    deep = 0
    for row in triples(p, binary):
        if sum(row) % 2 == 0:
            continue
        u, = [x for x in row if x % 2]
        v0, w0 = [x for x in row if x % 2 == 0]
        for v,w in [(v0,w0),(w0,v0)]:
            g = gcd(v,w)
            a,b = v//g, w//g
            if g%4 == 0:
                deep += 1
            x,r = divmod(u*(a+b),2*b)
            y,s = divmod(p*(a+b),4*a)
            assert (r == s == 0) == (g%4 == 0 and p%a == 0 and u%b == 0)
            if r or s:
                continue
            z = v//2
            assert 4*x*y*z == p*(x*y + x*z + y*z)
            out.add((u,v,w))
    return out, deep


def divisors(n):
    for i in range(1,isqrt(n)+1):
        if n%i == 0:
            yield i
            if i*i != n:
                yield n//i


def words(p):
    seen={(f+1,(p+1)//f+1) for f in divisors(p+1) if f*f <= p+1}
    seen={(1,a,b) for a,b in seen}
    # kAB=p+A+B, k>=2 and A<=B imply B<=p+1, kAB<=3p+2.
    for i in range(1,p+2):
        if i**3>3*p+2:
            break
        if i>=2:
            for f in divisors(i*p+1):
                g=(i*p+1)//f
                if f<=g and (f+1)%i==(g+1)%i==0:
                    seen.add((i,(f+1)//i,(g+1)//i))
        for b in divisors(p+i):
            if i<=b and ((p+i)//b+1)%i==0:
                k=((p+i)//b+1)//i
                if k>=2:
                    seen.add((k,i,b))
    return sorted(seen)


def switch(p,k,x,y):
    assert p==k*x*y-x-y
    x,y=sorted([x,y],key=lambda n:n%4)
    code=(k%4,x%4,y%4)
    if code==(0,1,2):
        a,b,h=1,k*x-1,y//2
    elif code==(3,2,3):
        a,b,h=1,p*k,x//2
    elif code==(3,1,3):
        a,b,h=p,y,(k*x-1)//2
    elif code==(1,0,3):
        a,b,h=1,k*x-1,p*((k*y-1)//2)
    elif code==(2,0,3):
        a,b,h=p,y,p*(k//2)
    else:
        return None
    g,r=divmod(p*h*(a+b),a*(2*b*h-p))
    assert r==0 and g%4==0 and g>0 and gcd(a,b)==1
    return b*h,a*g,b*g


if __name__=='__main__':
    for p in (73,193,241,337,409,577,1009,2521,3361,5569,9601,21841,29761,59929,120121,285121,876481):
        d,r=donors(p,argv[1]); w=words(p)
        q=[(t,switch(p,*t)) for t in w if switch(p,*t)]
        assert len(q)==len(d) and {v for _,v in q}==d,(p,q,d)
        print(p,'deep orientations',r,'switches',len(q),'example',q[0] if q else '-')
