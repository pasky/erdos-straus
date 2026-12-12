"""Direct integer row checks and floating cotangent errors (BRIDGE §§11–12)."""
from math import gcd,isqrt,log,pi,tan


def divs(x):
    ds=[1]
    for r in range(2,isqrt(x)+1):
        if r*r>x:
            break
        u,n=1,len(ds)
        while x%r==0:
            x//=r
            u*=r
            ds.extend(a*u for a in ds[:n])
    if x>1:
        ds.extend(a*x for a in ds[:])
    return ds


def pooled(p,d):
    assert d%4==3 and gcd(d,p)==1
    c = p*pow(4,-1,d)%d
    f=[0]*d
    def add(a,w,v):
        v[a%d]+=w
        v[-a%d]-=w
    for k in range(d,p,4*d):
        if 2*k>p:
            for a in divs((p+k)//4):
                add(a,1,f)
    t=[0]*d
    for a in range(1,isqrt(p//2)+1):
        if gcd(a,d)>1:
            continue
        start=max(p//(2*d)+1,-((p-4*a*a)//d))
        h=start+((-p*pow(d,-1,4*a)-start)%(4*a))
        cnt=max(0,1+((p-1)//d-h)//(4*a))
        mid=int(h*d==4*a*a-p and cnt>0)
        for b in [a,c*pow(a,-1,d)]:
            add(b,2*cnt-mid,t)
    assert t==[2*x for x in f]
    def b(x):
        return pi/d/tan(pi*(x%d)/d)
    err=sum(abs(f[x]*8*d/p-b(x)-b(c*pow(x,-1,d))) for x in range(1,d) if gcd(x,d)==1)
    print('pool',p,d,'l1',err,'scaled',err*p**0.5/d)


def packet(p):
    H=int(log(p))
    D=int(p**.75)
    ok=bad=0
    for d in range(D+((3-D)%4),D+1600,4):
        hlist=list(range(1,H+1,4))
        rows={h:divs((p+d*h)//4) for h in hlist}
        def good():
            for h,A in rows.items():
                for j,B in rows.items():
                    for l in (1,2,3,5,7,11,13,17,19):
                        if gcd(l,d*h*j)>1:
                            continue
                        m=d*gcd(h,j)
                        r={x%m for x in B}
                        v={l*x%m for x in A}
                        if len(r)!=len(B) or len(v)!=len(A) or any(-a%m in r for a in v):
                            return False
                        cnt=sum(x*l in B for x in A)+(j!=h)*sum(x*l in A for x in B)
                        if cnt!=len(v&r):
                            return False
            return True
        if good():
            ok+=1
        else:
            bad+=1
    print('packet',p,ok,bad)


for d in (43,103,211,431):
    pooled(8813281,d)
packet(8813281)
