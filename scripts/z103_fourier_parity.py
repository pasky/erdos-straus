"""R3 finite checks. No external packages. Composite Sylow split + two adverse inputs."""
from collections import Counter
from itertools import product
from math import gcd, isqrt, prod

from z103_fourier import factors
from z103_fourier_lp import box, phi, proj


def chart(n,t,I):
    assert gcd(n,t)==1 and t%4==3 and n%4==1
    return (n*t+1 if I else n+t)//4


def split(t):
    h=phi(t)//2
    two=h&-h
    odd=h//two
    power=odd*pow(odd,-1,two)
    def sp(x):
        y=proj(t,pow(x,power,t))
        return y,proj(t,x*pow(y,-1,t))
    return sp


def mark(x,t):
    b=0
    for p in factors(t):
        b^=int(pow(x,(p-1)//2,p)==p-1)
    return b


def flip(S,k):
    if k in S:
        S.remove(k)
    else:
        S.add(k)


def derivative(t,qs,choices):
    # Odd-component Laurent derivative, keeping both Sylow labels until the
    # diagonal extraction. The correction forgets odd coordinates entirely.
    sp=split(t)
    P={(1,1,1)};R=set();A={(1,1)};B=set()
    for q,js in zip(qs,choices):
        terms=[]
        for j in js:
            y,x=sp(q**j); m=(j%2)*mark(q,t)
            terms.append((y,1,x,m,m))
            if j:terms.append((1,y,pow(x,-1,t),m,0))
        W,Z,U,V=set(),set(),set(),set()
        for a,b,x,m,d in terms:
            for i,j,z in P:
                k=(proj(t,i*a),proj(t,j*b),proj(t,z*x))
                flip(W,k)
                if m:flip(Z,k)
            for i,j,z in R:
                flip(Z,(proj(t,i*a),proj(t,j*b),proj(t,z*x)))
            for i,j in A:
                k=(proj(t,i*a),proj(t,j*b))
                flip(U,k)
                if d:flip(V,k)
            for i,j in B:
                flip(V,(proj(t,i*a),proj(t,j*b)))
        P,R,A,B=W,Z,U,V
    trace=set(); correction={i for i,j in B if i==j}
    for i,j,x in R:
        if i!=j:continue
        assert x!=1 and (i,j,proj(t,pow(x,-1,t))) in R
        if x<proj(t,pow(x,-1,t)):flip(trace,i)
    return trace,correction


def audit(t,K):
    f=Counter(factors(K));qs=list(f);L=list(f.values());sp=split(t)
    def val(a):return prod(q**j for q,j in zip(qs,a))
    def boxes(a):return product(*(range(v+1) for v in a))
    any_hit=False;seen=set();strict=set();even_collision=False
    for a in boxes(L):
        N=val(a)
        ds=[val(b) for b in boxes(a)]
        pairs=[u for u in ds if u<N//u and (u+N//u)%t==0]
        unitary={u for u in pairs if gcd(u,N//u)==1}
        T,C=derivative(t,qs,[[j] for j in a])
        parity=set()
        for u in unitary:flip(parity,sp(u)[0])
        assert T^C==parity
        fixed=set()
        if mark(N,t):
            fibres=Counter(sp(x)[0] for x in {proj(t,d) for d in ds})
            fixed={i for i,n in fibres.items() if n%2 and proj(t,i*i)==sp(N)[0]}
        assert fixed=={sp(u)[0] for u in pairs}
        if fixed!=parity:even_collision=True
        seen ^= parity
        if list(a)!=L:
            strict ^= parity
            any_hit |= bool(fixed)
    T,C=derivative(t,qs,[range(k+1) for k in L])
    assert seen==T^C
    # Sum after removing the whole monomial, not the box of all submonomials.
    H,J=derivative(t,qs,[[k] for k in L]);assert strict==seen^H^J
    return sorted(T),sorted(C),sorted(strict),any_hit,even_collision


def strict_rows(p,I):
    # Separate direct arithmetic enumeration, no projective counts or log tables.
    out=[]
    limit=2*p//3 if I else (p+1)//3
    for e in range(2,limit+1):
        for u in range(1,(limit//e if I else isqrt(limit//e))+1):
            if I:
                for k in range(1,limit//(e*u)+1):
                    r=4*e*u*k-p
                    if r<=0 or (4*e*u*u+1)%r:continue
                    t=(4*e*u*u+1)//r;v=k*t-u
                    if v>=u and gcd(u,v)==1 and t%p:
                        assert 4*e*u*v==p*t+1
                        out.append((t,u,v))
            else:
                for v in range(max(u,p//(4*e*u)+1),limit//(e*u)+1):
                    t=4*e*u*v-p
                    if (u+v)%t==0 and gcd(u,v)==1:out.append((t,u,v))
    return out


def check_shared(p,A,I):
    assert all(r%4==1 for r in factors((p+1)//2))
    for t,u,v in sorted(A):
        d=u*v
        budget=chart(p,t,False)
        q=Counter(factors(budget//d))
        for w in box(tuple(q),tuple(q.values())):
            D=d*w
            assert -p%(4*D)==t
            b=pow(-p,-1,4*D)
            usable=[i*j for s,i,j in I if s==b and D%(i*j)==0]
            print('reciprocal',p,t,d,D,b,sorted(usable))
            assert not usable or (p,t,D,b,usable)==(2521,31,58,15,[29])


def main():
    assert not [(b,d) for b in range(1,30) for d in range(b,3361//(4*b-2)+1)
                if 4*b*d>3361 and (b+d)%(4*b*d-3361)==0]
    for p in (2521,3361):
        assert p%840==1 and factors(p)==(p,)
        rows=[strict_rows(p,I) for I in (False,True)]
        check_shared(p,*rows)
        for I in (False,True):
            hits=Counter(t for t,u,v in rows[I])
            print(p,'I' if I else 'A',sorted(hits.items()),'all/prime parity',sum(hits.values())%2,
                  sum(n for t,n in hits.items() if factors(t)==(t,))%2)
            for t,n in hits.items():
                tr,co,odd,ok,_=audit(t,chart(p,t,I))
                assert ok and len(odd)%2==n%2
    for p,t,I in [(73,3,False),(3361,3,False),(3361,39,False),(3361,119,True),
                  (2521,83,True),(8089,3,False),(8089,59,False),(3466849,43,False),(22071059353921,355,False)]:
        print('trace,corr,strict,hit,raw!=unitary',p,t,I,audit(t,chart(p,t,I)))
    for n in (9,25,121,841):
        for t in (3,7,11,15,23,39):
            if gcd(n,t)>1:continue
            for I in (False,True):
                tr,co,odd,ok,_=audit(t,chart(n,t,I));assert not (tr or co or odd or ok)


if __name__=='__main__':
    main()
