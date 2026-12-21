"""WINDSEMI: inverse-label lift, complete two-candidate decoder and collisions."""
from collections import Counter, defaultdict
from math import gcd

from z116_windsemi_null import HARD,STAR,divs,I
from z114_eisen_theta import solutions,phi


def K(a,b):
    z,w = 0,1
    while b:
        a=(a+b)%(2*b)-b
        if not a:
            break
        if a<0:
            a,w=-a,-w
        z+=w
        w=-w
        a,b=b,a
    return z


def cost(p,q):
    # q odd; S=4T+3. Use q+p even to run K.
    return 3-K(q+p,p)


def candidates(p,q):
    C=(q+1)//4
    s=cost(p,q)
    U=(q*s-p)//4
    r=pow(q,-1,p)
    t=(q*r-1)//p
    K0=9-s-phi((q,t,p,r))
    V,rmd=divmod(t+q*K0,4)
    assert not rmd
    out=set()
    if U>0 and C*C%U==0:
        out.add(U)
    if V>0 and C*C%V==0:
        out.add(C*C//V)
    return out


def check_classes():
    counts=Counter()
    for C in range(1,201):
        q=4*C-1
        classes=defaultdict(set)
        for u in divs(C*C):
            classes[-4*u%q].add(u)
        for a in range(1,q):
            if gcd(a,q)>1:
                continue
            p=a+q*(1+(a-2)%4)
            assert p>q and p%4==1
            ds=classes[a]
            assert ds==candidates(p,q)
            for d in ds:
                g=gcd(d,C)
                x,c,D=d//g,C//g,g*g//d
                assert x*x*D==d and (q*cost(p,q)-p)//4 == d+(c%2==0)*q*D
            if len(ds)==2:
                odd=max(ds)
                g=gcd(odd,C)
                a,c,D=odd//g,C//g,g*g//odd
                E=(odd-min(ds))//q
                assert c%2==1 and D*a*a-E*c*c-4*E*D*a*c == -E
                while a:
                    assert D*a*a-E*c*c-4*E*D*a*c == -E
                    x=a-4*E*c
                    y=c-4*D*x
                    assert 0<=x<a and 0<y<=c
                    a,c=x,y
                assert c==1
            counts[len(ds)]+=1
    print('all unit classes, 1<=C<=200:',sorted(counts.items()))


def emptyword(a,b):
    # Unique nonnegative word U satisfying U(1,1)=(a,b).
    w=''
    while a!=b:
        if a>b:
            a-=b
            w+='R'
        else:
            b-=a
            w+='L'
    assert a==1
    return w


def LR(w):
    a,b,c,d=I
    for t in w:
        if t=='L':
            a,c=a+b,c+d
        else:
            b,d=a+b,c+d
    return a,b,c,d


def wrapped(q,p,e,a,c,D,r):
    v,r0=divmod(r,p)
    assert v==c//a
    if not v:
        return
    s=c-v*a
    if s:
        Z='L'*(e-1)+'R'+'L'*(v-1)
        U=emptyword(s,a)
        W=U.translate(str.maketrans('LR','RL'))
        w=Z+W+'R'+'L'*(4*D-1)+'R'+U[::-1]
    else:
        # In the reversed-orientation argument only v multiple of 4 is used.
        if v<2:
            return
        w='L'*(e-1)+'R'+'L'*(v-2)+'R'+'L'*(4*D-1)
    assert LR(w)==(q,(q*r0-1)//p,p,r0)


def panel():
    for p in dict.fromkeys((41,101)+HARD+STAR+(9,25,49,121,625,4545)):
        if p in STAR and p>100000:
            # Witness only: use a small q; do not make a multiplicity claim.
            q=next(q for q in range(3,400,4) if candidates(p,q))
            print('witness',p,q,sorted(candidates(p,q)))
            continue
        L=defaultdict(list)
        brute=set()
        for a,b,c,D in solutions(p):
            if a>b or gcd(a,b)>1:
                continue
            e=(a+b)//c
            q,r=4*D*a*c-1,4*D*b*c-1
            assert gcd(q,p)==1 and q<p and r%p==pow(q,-1,p)
            assert cost(p,q)==e+4*D*(c%2==0)
            assert cost(p,q)==3+sum((-1)**((j+(j*q%p))%2) for j in range(1,p))
            assert phi((q,4*D*c*c,p,r))==9-e-4*D
            wrapped(q,p,e,a,c,D,r)
            L[min(q,r%p)].append((q,r,c%2))
            brute.add((q,D*a*a))
            if r<p:
                brute.add((r,D*b*b))
        decoded={(q,h) for q in range(3,p,4) if gcd(p,q)==1 for h in candidates(p,q)}
        assert brute==decoded
        for row in L.values():
            assert len({z for _,_,z in row})==len(row)
            assert set.intersection(*({q,r} for q,r,_ in row))
        print('full',p,'labels',len(L),'doubles',sum(len(row)==2 for row in L.values()))


if __name__=='__main__':
    check_classes()
    panel()
