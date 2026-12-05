"""Exact worst-case count (tiny groups), proper quotient vs paid-box checks."""
from functools import cache
from itertools import combinations, product
from math import gcd, prod
from sympy import jacobi_symbol, primerange, isprime
from z83_jug_dyadic import prime


def box(k, axes):
    B={1}
    for a,v in axes:
        B={b*pow(a,j,k)%k for b in B for j in range(-v,v+1)}
    return B


def budget(k,B,alphabet):
    t=k-1
    U=frozenset(a for a in alphabet if a<=pow(a,-1,k) or pow(a,-1,k) not in alphabet)
    if t not in B:
        for a in U:
            y=1
            while t*pow(y,-1,k)%k not in B:
                y=y*a%k
                if y==1:return 'inf'
    @cache
    def longest(S):
        if t in S:return 0
        choices=set()
        for a in U:
            T=S|{s*a%k for s in S}|{s*pow(a,-1,k)%k for s in S}
            if t not in T:
                assert S<T
                choices.add(frozenset(T))
        # If T1 is a subset of T2, T1 is at least as hard.
        return 1+max((longest(T) for T in choices if not any(V<T for V in choices)),default=0)
    return longest(frozenset(B))


def arithmetic():
    k=91;H=box(k,[(83,2)]);M={1,121,169,289,361,529}
    neg=[int(l) for l in primerange(3,200) if jacobi_symbol(l,k)==-1]
    for n in (4,5):
        for seq in combinations(neg,n):
            x=83**2*prod(seq);p=4*x-k
            if p%840 not in M or not isprime(p): continue
            C=box(k,[(83,2),(p,1)])
            if n==4 and not C==H:continue
            def good(tup):
                Q=box(k,[(l,1) for l in tup]);return any(-pow(c,-1,k)%k in Q for c in C)
            if good(seq)!=(n==5):continue
            need=next((s for s in range(n+1) if any(good(u) for u in combinations(seq,s))),None)
            if n==5 and (need is None or need<2):continue
            assert prime(p)
            print('k=91',n,'marks',seq,'p',p,'pmod91',p%k,'H',sorted(H),'min distinct marks with p,H',need)
            if n==5:
                for E in product((-1,0,1),repeat=n):
                    for i in range(-2,3):
                        A=83**max(i,0)*prod(l for l,e in zip(seq,E) if e==1)
                        B=83**max(-i,0)*prod(l for l,e in zip(seq,E) if e==-1)
                        if (A+B)%k==0:
                            assert x%(A*B)==0;print('p-free split',A,B);break
                    else:continue
                    break
            break
        else: raise AssertionError(n)


if __name__=='__main__':
    print('k axes m(any negative occurrence), + unsaturated p where listed literally')
    for k,axes in [(7,[(2,1)]),(15,[(2,1)]),(15,[(2,2)]),(23,[(2,1)]),(23,[(2,2)]),(23,[(2,5)]),(31,[(2,1)]),(31,[(2,2)]),(39,[(2,2)]),(63,[(2,3)]),(91,[]),(91,[(83,1)]),(91,[(83,2)])]:
        neg={l for l in range(1,k) if jacobi_symbol(l,k)<0};B=box(k,axes)
        print(k,axes,budget(k,B,neg),flush=True)
    arithmetic()
