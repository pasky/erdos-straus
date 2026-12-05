"""R2: finite abelian distinct-negative threshold, and the complete k=3(4)
composite list <=255 for a dyadic repair in the p=1 (lcm(840,1024)) fibre.
Tests actual seed, not automatically its generated group. Never count the same
RESIDUE twice. Stopping at size five certifies >5 if a five-letter miss exists.
"""
from itertools import product
from math import gcd
from sympy import isprime
from sympy.external.ntheory import jacobi


def budget(M,B,neg,t,cap):
    # M[x][y] = sum/product index, 0=identity. Multiplication table small.
    inv=[row.index(0) for row in M];start=frozenset(B)
    if t in start:return 0
    def avoids(S,rem,n):
        if not n:return True
        for i in range(len(rem)-n+1):
            a=rem[i];T=S|{M[x][a] for x in S}|{M[x][inv[a]] for x in S}
            if t not in T and avoids(T,rem[i+1:],n-1):return True
        return False
    for n in range(1,cap+1):
        if not avoids(start,neg,n):return n
    return None


def abstract(ds,cap):
    ds=(2,)+tuple(ds);U=list(product(*(range(d) for d in ds)));idx={v:i for i,v in enumerate(U)}
    M=[[idx[tuple((a+b)%d for a,b,d in zip(x,y,ds))] for y in U] for x in U]
    return budget(M,[0],list(range(len(U)//2,len(U))),len(U)//2,cap)


def main():
    for ds in [(),(2,),(3,),(4,),(2,2),(5,),(6,),(7,),(8,),(2,4),(2,2,2),(9,),(11,),(13,),(3,3),(5,5)]:print('A',ds,'budget',abstract(ds,5) or '>5')
    for r in [3,5,7,11,13,17,19,23,29,31]:
        n=next(n for n in range(1,r+1) if (n*n+1)//2>=r)
        if r<=19:assert abstract((r,),n)==n
    print('k literal dyadic seed: (distinct t, repetition t) through 5; saturated dyadic quotient: (distinct t, repetition t)')
    for k in range(3,256,4):
        if isprime(k):continue
        U=[a for a in range(1,k) if gcd(a,k)==1];neg=[a for a in U if jacobi(a,k)<0]
        v=((k+1)&-(k+1)).bit_length()-3
        B={pow(2,j,k) for j in range(-v,v+1)}
        H={h for h in B if all(h*x%k in B for x in B)}
        def data(H,B):
            rep={a:min(a*h%k for h in H) for a in U};R=sorted(set(rep.values()));idx={w:i for i,w in enumerate(R)}
            M=[[idx[rep[a*b%k]] for b in R] for a in R];S={idx[rep[b]] for b in B};D=sorted({idx[rep[a]] for a in neg});t=idx[rep[k-1]]
            n=budget(M,S,D,t,5);nr=None
            if n: # repeated may take longer; stop at depth five
                def bad(S,h):
                    if t in S:return False
                    if not h:return True
                    return any(bad(S|{M[x][a] for x in S}|{M[x][M[a].index(0)] for x in S},h-1) for a in D)
                nr=next((i for i in range(1,6) if not bad(S,i)),None)
            return n or '>5',nr or '>5'
        d,r=data({1},B);e,s=data(H,H)
        print(k,v,len(H),d,r,e,s)

if __name__=='__main__':main()
