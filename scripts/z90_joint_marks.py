"""Complete normal-phase markings at a prescribed prime discriminant."""
from collections import Counter
from math import gcd
from sympy import divisors, primerange


def marks(p,D,old=False):
    q=D//gcd(2,D)
    assert p%8 == 1 and q%8 in (3,5) and gcd(p,D)==1
    for g in range(1, (p+D+4)//4+1, 2 if old else 1):
        if gcd(g,p)>1:
            continue
        N = p*p+4*g*g*D
        for A in divisors(N):
            if A*A>=N:
                break
            if (p+A)%(4*g):
                continue
            B=N//A
            assert (p+B)%(4*g)==0
            X,Y=(p+A)//(4*g),(p+B)//(4*g)
            if (D%2==0 and X%2) or gcd(X*Y,p)>1:
                continue
            H=(X+Y)//g
            assert g*H==X+Y and p*H+D==4*X*Y
            assert H*A==4*X*X+D and H*B==4*Y*Y+D
            roots=[n for n in range(q//2+1) if (8*n*n+H)%q==0]
            assert len(roots)==1 and pow(-2*A,(q-1)//2,q)==1
            assert (roots[0]==0)==(X%q==0)
            yield (roots[0],H,g,X,Y)


def second(p,q):
    # Orientation x not a multiple of p, y a multiple of p; no x<y cut.
    for g in range(1,(p+1)*(q+1)//4+1):
        if g%p==0: continue
        N=p+4*g*g*q
        for A in divisors(N):
            if (A+p)%(4*g) or A%p==0:continue
            B=N//A
            assert (B+1)%(4*g)==0
            X,V=(A+p)//(4*g),(B+1)//(4*g)
            H=4*X*V-q
            assert H*g==X+p*V and A*H==4*X*X+p*q
            if pow(A,(p-1)//2,p)!=1: continue
            roots=[n for n in range(q//2+1) if (8*n*n+H)%q==0]
            assert len(roots)==1 and pow(-2*A,(q-1)//2,q)==1
            assert (roots[0]==0)==(X%q==0)
            yield (roots[0],H,g,X,V)


def profiles(p,q):
    assert pow(q,(p-1)//2,p)==p-1
    sets=[list(marks(p,q)),list(marks(p,2*q)),
          [a for a in second(p,q) if a[2]*q<a[3]]]
    for mode,seq in enumerate(sets):
        for a,H,g,X,Y in seq:
            if a: continue
            x=g*X
            y=g*Y*(p if mode==2 else 1)
            z=(p*((p*(H//((mode+1)*q))+1)//4) if mode!=2 else p*((H//q+1)//4))
            assert x<y<z and 4*x*y*z==p*(x*y+y*z+z*x)
    return [Counter(x[0] for x in seq) for seq in sets]


def rank(R):
    basis={}
    for r in R:
        while r:
            i=r.bit_length()
            if i in basis: r^=basis[i]
            else:
                basis[i]=r
                break
    return len(basis)


def nonlinear():
    rows={2:[],3:[]}
    for p in primerange(73,12000):
        r=p%5
        if p%24!=1 or r not in rows or rank(rows[r])==21: continue
        bits=[seq[a]%2 for seq in profiles(p,5) for a in (1,2)]
        terms=bits+[x*y for i,x in enumerate(bits) for y in bits[:i]]
        rows[r].append(sum(t<<i for i,t in enumerate(terms)))
        if rank(rows[r])==21: print('full rank',r,p,len(rows[r]))
    print('ranks',*(rank(v) for v in rows.values()))


if __name__=='__main__':
    for p,q in ((73,5),(97,5),(193,5),(241,11),(1249,11),(3361,11),(3361,13)):
        print(p,q,[sorted(s.items()) for s in profiles(p,q)])
    nonlinear()
