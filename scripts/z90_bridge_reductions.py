"""Finite good reductions of the R3b point, separate from the global rank question."""
from math import gcd,isqrt,prod
from sympy import divisors, factorint, sqrt_mod, isprime


def hit(n,q):
    ds=divisors(n)
    t={a%q:a for a in ds}
    for a in ds:
        if -a%q in t:
            b=t[-a%q]
            c=gcd(a,b)
            if c%q:
                return (a//c,b//c)
    return None


def add(a,b,l,D):
    if a is None: return b
    if b is None: return a
    x,y=a; u,v=b
    if x==u and (y+v)%l==0: return None
    t=((v-y)*pow(u-x,-1,l) if u!=x else (3*x*x-D*D)*pow(2*y,-1,l))%l
    z=(t*t-x-u)%l
    return z,(t*(x-z)-y)%l


def times(a,n,l,D):
    w=None
    while n:
        if n%2: w=add(a,w,l,D)
        n//=2
        a=add(a,a,l,D)
    return w


def mul(a,b):
    return (a[0]*b[0]+2*a[1]*b[1],a[0]*b[1]+a[1]*b[0])


def prime_norm(p):
    for y in range(1,2*isqrt(p)+5):
        x=isqrt(p+2*y*y)
        if x*x==p+2*y*y:
            return (x,y)
    raise ValueError(p)


def orient(p,q,split):
    u,v=prime_norm(p)
    a,b=prime_norm(q)
    out=[]
    for w in (v,-v):
        for h in (b,-b):
            if split:
                if (u-w-h)%4: continue
            elif (u*h+w*a-1)%4: continue
            t=-u*pow(w,-1,p)%p
            c=(1+t*pow(2,-1,p))%p
            cs=c*(u-w*t)%p
            val=(a+h*t if split else a-h*t)%p
            if pow(val*cs,(p-1)//2,p)==1:
                out.append(((u,w),(a,h)))
    assert len(out)==1
    return out[0]


def trial(p,q,r,s,a,b,split):
    assert p%8==1 and q%8==7 and isprime(p) and isprime(q)
    assert pow(q,(p-1)//2,p)==p-1 and pow(p,(q-1)//2,q)==q-1
    D=p*q
    K=(p+q if split else 1+D)//4
    x=2*r*s; y=r*r-s*s; z=r*r+s*s
    assert x*x-y*y==D*(a*b)**2
    assert (pow(1+int(sqrt_mod(2,p)),(p-1)//2,p)==p-1)==split
    pi,rho=orient(p,q,split)
    for l,(v,t),C in [(p,pi,s if split else r),(q,rho,r)]:
        assert ((r+s)*t-C*v)%l==0
    saved=1; marks=[]
    for l,e in factorint(K).items():
        if l==2:
            saved*=gcd(s,2**e)
            continue
        W=None if x%l==0 else (-D*y*y*pow(x,-2,l)%l,D*D*y*z*a*b*pow(x,-3,l)%l)
        if W:
            X,Y=W
            assert (Y*Y-X**3+D*D*X)%l==0
        n=l+1
        if l%4==1:
            n+=sum(1 if v==1 else (-1 if v else 0) for i in range(l)
                   for v in [pow((i**3-D*D*i)%l,(l-1)//2,l)])
        assert times(W,n,l,D) is None
        odd=times(W,n//(n&-n),l,D) is None
        if l%8==3: assert odd
        if l%16==7:
            t=int(sqrt_mod(2,l)); u=(z+t*x)%l or (z-t*x)%l
            assert u and odd==(pow(u,(l-1)//2,l)==1)
            pred=mul(mul(pi,rho),(-1,1))
            for i in [t,-t]:
                assert pow((pred[0]+i*pred[1])*u,(l-1)//2,l)==1
        if odd: saved*=l**e
        marks.append((l,odd))
    g=gcd(K,r*s)
    assert saved%g==0
    return K,g,saved,marks


stats=[0]*6
shown=set()
for r in range(1,151,2):
    for s in range(2,151,2):
        if gcd(r,s)!=1: continue
        A=r*r+2*r*s-s*s; B=4*r*s-A
        if min(A,B)<1: continue
        sf=lambda N:[int(l) for l,e in factorint(N).items() if e%2]
        f,g=sf(A),sf(B)
        if len(f)>1 or len(f)+len(g)!=2: continue
        p,q=sorted(f+g,key=lambda n:n%8)
        if p%8!=1 or q%8!=7 or pow(q,(p-1)//2,p)!=p-1: continue
        split=bool(f)
        a=isqrt(A//(p if split else 1));b=isqrt(B//(q if split else p*q))
        K,G,H,marks=trial(p,q,r,s,a,b,split)
        good=hit(K,q); raw=hit(G,q); inherited=hit(H,q)
        stats[0]+=1
        stats[1]+=H>G
        stats[2]+=bool(raw);stats[3]+=bool(inherited);stats[4]+=bool(good)
        stats[5]+=sum(1 for l,_ in marks if l%16==7)
        for name,val in [('gain',inherited and not raw),('loss',good and not inherited),
                         ('7+',any(l%16==7 and j for l,j in marks)),('7-',any(l%16==7 and not j for l,j in marks))]:
            if val and name not in shown:
                print(name,p,q,r,s,a,b,K,G,H,marks,good,raw,inherited);shown.add(name)
print(stats)
for p,q,r,s,a,b in [(3049,31,215,514,1,119),(3697,79,43,44,1,7)]:
    K,G,H,marks=trial(p,q,r,s,a,b,True)
    print('orbit',p,q,K,G,H,marks,hit(K,q),hit(H,q))
for p,q,split in [(3049,31,True),(577,79,False)]:
    pi,rho=orient(p,q,split)
    x,y=mul(mul(pi,rho),(-1,1))
    P,Q=(p,q) if split else (1,p*q)
    K=(P+Q)//4
    assert K%7==0 and K%49!=0 and pow(P,3,7)==pow(-Q,3,7)==1
    assert all(pow(x+t*y,3,7)==6 for t in (3,-3))
    assert hit(K,q) and not hit(K//7,q)
    print('global 7-loss',p,q,pi,rho,K,hit(K,q))
for p,q in [(1009,23),(125329,311),(11119687681,239)]:
    assert isprime(p) and isprime(q) and pow(q,(p-1)//2,p)==p-1
    assert pow(1+int(sqrt_mod(2,p)),(p-1)//2,p)==p-1
    K=(p+q)//4
    H=prod(l**e for l,e in factorint(K).items() if l%4!=1 or pow(p,(l-1)//2,l)==1)
    print('local',p,q,K,H,hit(K,q),hit(H,q))

p,q,m=1009,2087,23
assert isprime(q) and q%8==7 and pow(q,(p-1)//2,p)==p-1
assert (p+q)//4==774 and (p+m)//4==258 and (q-m)%(4*3*43)==0
assert (3+43)%m==0 and 3*q>p+4
