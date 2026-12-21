"""z115 LADIC: independent divisor test for both Hardy congruences, including nonprimitive indices."""
from math import gcd, isqrt
from z115_ladic_trace import hardy


def divs(n):
    ds = set()
    for k in range(1, isqrt(n)+1):
        if n%k == 0:
            ds.update((k,n//k))
    return ds


def compare(p,L,bound):
    js = {}
    for i in range(1,bound+1):
        if gcd(i,p)!=1:
            continue
        j = hardy(p,i,L)
        assert j == hardy(pow(p,-1,L*i),i,L)
        js[i] = j
    dv = [divs(n) for n in range(2*bound+1)]
    tot, c1, c2, cop1, cop2 = 0,0,0,0,0
    for i,a in js.items():
        for y,b in js.items():
            if i>y:
                continue
            tot += 1
            g = gcd(i,y)
            n, m = (i+y)//g, L*i*y//g
            for u,v in ((p,1),(1,p)):
                w = u*(i+y)+v*(a+b)
                match = w%(L*i*y) == 0
                hits = [e for e in dv[n] if (v+u*e)%m==0]
                assert match == bool(hits), (p,L,i,y,u,v,a,b,hits)
                if match:
                    assert w>0 and a+b>0 and hits==[(i+y)//(a+b)]
                    if u==p:
                        c1 += 1
                        cop1 += g==1
                    else:
                        c2 += 1
                        cop2 += g==1
    print(p,L,bound,tot,c1,cop1,c2,cop2)


if __name__ == '__main__':
    print('level L height pairs I primitive-I II primitive-II')
    for p in (13,17,29,41,73,113,193,241,281,409,625,2521,3361,4545):
        for L in (4,8):
            if p%L==1:
                compare(p,L,200 if p < 150 else 500)
