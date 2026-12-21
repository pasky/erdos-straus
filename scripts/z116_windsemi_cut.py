"""WINDSEMI §15: the arithmetic of cut redistribution, exact HJ<=4 screen."""
from collections import Counter
from math import gcd,isqrt,lcm

from z114_eisen_theta import jacobi
from z116_windsemi_null import HARD,STAR


def records(p,x):
    a,b,c,d=0,1,p,x
    while d:
        yield d,b
        r=(c+d-1)//d
        a,b=b,r*b-a
        c,d=d,r*d-c


def window(start,n):
    # Only O(sqrt(p)) successive shifted levels are needed (fewer than 132200).
    data=[[start+i,[]] for i in range(n+1)]
    for m in range(2,isqrt(start+n)+1):
        for i in range(-start%m,n+1,m):
            if data[i][0]%m:
                continue
            e=0
            while data[i][0]%m==0:
                data[i][0]//=m
                e+=1
            data[i][1].append((m,e))
    for a,F in data:
        if a>1:
            F.append((a,1))
        D=[1]
        for m,e in F:
            D=[d*m**j for j in range(e+1) for d in D]
        yield D


def short(p):
    H=set()
    # r=2 p=ab-1; r=3 p=a b d-a-d; r=4 p+t=d(tc-a), t=ab-1
    for t,D in enumerate(window(p,1+isqrt(4*p))):
        if t==0:
            continue
        for d in D:
            if d==1:
                continue
            v=(p+t)//d
            a=-v%t
            if t==1:
                if v>=2 and jacobi(d,p)<0:
                    H.add((2,min(d,v)))
            elif a==1 and v+1>=2*t and jacobi(v,p)<0:
                H.add((3,min((v+1)//t*d-1,v)))
            if a>=2 and (t+1)%a==0 and (t+1)//a>=2 and v+a>=2*t:
                b=(t+1)//a
                c=(v+a)//t
                q=(b*c-1)*d-b
                if jacobi(q,p)<0:
                    H.add((4,min(q,v)))
    out=sorted((z,min(x,p-pow(x,-1,p)),x,list(records(p,x))) for z,x in H)
    assert len({r for z,r,x,R in out})==len(out)
    assert all(len(R)==z and jacobi(x,p)<0 for z,r,x,R in out)
    if p<100000:
        brute=set()
        for x in range(1,p):
            if x>pow(x,-1,p) or jacobi(x,p)>0:
                continue
            for j,_ in enumerate(records(p,x),1):
                if j==5:
                    break
            if j<5:
                brute.add((j,x))
        assert H==brute
    return out


def meet(p,A,B):
    # Best number (0,1,2) of interior cuts in a common split, -1 if disjoint.
    val=-1
    for a,b in A:
        for i,j in B:
            for c,d in ((i,j),(j,i)):
                u,v=lcm(a,c),lcm(b,d)
                if u+v>p or gcd(u,v)>1:
                    continue
                k=u*(p*pow(u,-1,v)%v or v)
                if k>=p:
                    continue
                # At most the first and last split can have k=a,c or p-k=b,d.
                for K in (k,k+u*v):
                    if K>=p:
                        break
                    r=1<a<K and 1<b<p-K
                    s=1<c<K and 1<d<p-K
                    val=max(val,int(r)+int(s))
                    if val==2:
                        return val
    return val


def cuts(p,q):
    x,y,u,v=1,1,q,p-q
    while True:
        yield x,y,u,v
        if u>v:
            y+=x
            u-=v
        elif u<v:
            x+=y
            v-=u
        else:
            return


def direct(p,x):
    out={}
    for a,b,u,v in cuts(p,x):
        k=min(a*u,b*v)
        out[k]=max(int(min(a,b,u,v)>1),out.get(k,-1))
    return out


def panel(p):
    H=short(p)
    if p<10000:
        T={x:direct(p,x) for z,r,x,R in H}
        for z,r,x,R in H:
            for t,s,y,S in H:
                assert meet(p,R,S)==max((T[x][a]+T[y][a] for a in T[x] if a in T[y]),default=-1)
    M=Counter()
    least=[]
    for i,(z,r,x,R) in enumerate(H):
        if z!=4:
            continue
        best=max((meet(p,R,S) for t,_,_,S in H if t<4),default=-1)
        if not least:
            least=[x,best]
        if best<1:
            same=any(meet(p,R,S)>=1 for t,_,_,S in H[:i] if t==4)
            if not same:
                M['fail']+=1
            else:
                M['same']+=1
        else:
            M[best]+=1
    print(p,len(H)-sum(M.values()),sum(M.values()),*least,M[2],M[1],M['same'],M['fail'])


if __name__=='__main__':
    print('p short r4 least-x best-at-least to-short-both to-short-one needs-tie fail')
    for p in dict.fromkeys(HARD+STAR+(76441,2238327841,4367159449)):
        panel(p)
    for p,x,y,k in ((5569,938,328,2244),(409,84,59,136)):
        for a in (x,y):
            T=next(T for T in cuts(p,a) if min(T[0]*T[2],T[1]*T[3])==k)
            assert jacobi(a,p)<0
            print('escape',p,k,a,T,'HJ',len(list(records(p,a))))
    for p in (105,4545):
        print('composite',p,min((len(list(records(p,x))),x) for x in range(1,p) if jacobi(x,p)<0))
