"""Signed-defect controls for SPLICE §§5–6; no numerical asymptotic claims."""
from collections import Counter
from fractions import Fraction
from math import gcd

from z104_splice import canonical, length, pairs, splice


def donors(p, paid, require_long=True):
    for X in range(p//4+1, p//2+1):
        if X in paid:
            continue
        for a,b in pairs(X):
            x,y = 2*X//b,2*X//a
            if require_long and min(length(p,x),length(p,y))<4:
                continue
            u,v = pow(x,-1,p),pow(y,-1,p)
            c,rem = divmod(u+v-p,2)
            if rem or not c:
                continue
            s,rem = divmod(4*c*X-a-b,p)
            assert not rem and (s-c)*c>0
            assert s == (x*(y*v//p)+y*(x*u//p)-x*y)//gcd(x,y)
            chi = -1 if pow(x*y,(p-1)//2,p)==p-1 else 1
            yield (s,a,b,c,x,y,X,chi)


def contacts(p,rows):
    # First row positive. Add a negative row OR subtract another positive.
    for L in rows:
        s,a,b,c,x,y,X,sign = L
        if s<=0:
            continue
        for R in rows:
            t,h,j,k,z,w,Y,other = R
            eps = 1 if t<0 else -1
            r = s+eps*t
            if r<=0 or 3*r>a+b+eps*(h+j) or X==Y or len({x,y,z,w})<4:
                continue
            Z,rem = divmod(c*X+eps*k*Y,r)
            if rem or Z in (X,Y) or not p<4*Z<2*p:
                continue
            for u,v in ((a+eps*h,b+eps*j),(a+eps*j,b+eps*h)):
                if min(u,v)<=0:
                    continue
                g = gcd(u,v)
                if r%g:
                    continue
                A,B,C = u//g,v//g,r//g
                assert C*(4*Z-p)==A+B
                outneg = pow(A*B,(p-1)//2,p)==p-1
                ok = Z%(A*B)==0
                if ok:
                    assert outneg
                    ans = splice(p,2*Z//B,2*Z//A)
                    assert ans and ans[-1][0]==Z
                    assert sum(Fraction(1,i) for i in ans[-1])==Fraction(4,p)
                yield eps,sign+other,L,R,(A,B,C,Z),outneg,ok


def main():
    for p in (241,1201,3361):
        paid = {z[-1][0] for z in canonical(p)}
        rows = list(donors(p,paid))
        count = Counter()
        for eps,kind,L,R,abc,neg,ok in contacts(p,rows):
            count[eps,kind,neg,ok]+=1
            if p==1201 and ((ok and count[eps,kind,neg,ok]==1) or
                            (neg and not ok and count[eps,kind,neg,ok]==1)):
                print('pass' if ok else 'price miss',eps,kind,L,R,abc)
        if p==3361:
            allpos = [R for R in donors(p,paid,False) if R[0]>0]
            extra = [(L[4:6],R[4:6],abc[-1])
                     for _,_,L,R,abc,_,ok in contacts(p,allpos)
                     if ok and any(length(p,x)<4 for Q in (L,R) for x in Q[4:6])]
            assert extra == [((60,98),(80,116),841)]
            print('3361 after allowing short words, additional difference:',extra)
        for eps in (1,-1):
            print(p,'sum' if eps==1 else 'difference',
                  [(count[eps,k,True,True],count[eps,k,True,False]) for k in (-2,0,2)])


if __name__ == '__main__':
    main()
