"""Literal signed-box controls. Factor proposals and p primality proven by the z83 Lucas check."""
from fractions import Fraction
from math import gcd
from pathlib import Path
from z83_jug_dyadic import factors, prime


def first(n, M, cap, anchors, even=True, allow_n=True):
    for k in range((-n) % M, min(2*n, cap)+1, M):
        x = (n+k)//M
        if not k or gcd(n,k)>1 or (even and x%2):
            continue
        # All k in these calls are odd; n is used as ONE label, also for composite controls.
        axes = sorted(factors(x).items())
        if allow_n:
            axes.append((n,1))
        states = {1%k: (0,1,1)}
        for l,v in axes:
            nxt = {}
            for i in range(-v,v+1):
                c = int(bool(i) and l not in (2,n))
                r = pow(l,i,k)
                for z,(s,A,B) in states.items():
                    t=z*r%k
                    if s+c<=anchors and (t not in nxt or s+c<nxt[t][0]):
                        nxt[t]=s+c,A*l**max(i,0),B*l**max(-i,0)
            states=nxt
        if k-1 in states:
            s,A,B=states[k-1]
            D=n*x
            assert D%(A*B)==0 and (A+B)%k==0
            y=D//(A*B)*A*((A+B)//k); z=D//(A*B)*B*((A+B)//k)
            assert sum(Fraction(1,i) for i in (x,y,z))==Fraction(M,n)
            return k,s,A,B
    return '-'


def panel():
    stars=[int(s) for s in Path('data/z58/screens/star_prime_zeros.txt').read_text().splitlines() if s and s[0].isdigit()]
    hard=[2521,3361,21841,76441,113035442521,183783601,2238327841,4367159449,3153419441929,3189177846574333650961]
    r8=[1590284203561,6955940568721]; comp=[105,1465,3865,4545,10305,12145,39361,67425,17401609]
    extras=[56901121,552265561,68489034769]
    print('M=4 even x: n  first(k,s,A,B) s<=1; s<=2; first any-parity p-free strict window (cap=1607)')
    for n in stars+hard+r8+comp+extras+[25,49,121,289,529]:
        if n in stars+hard+r8+extras: assert prime(n)
        print(n, first(n,4,1607,1), first(n,4,1607,2), first(n,4,1607,100,False,False), flush=True)
    print('M=8 any x full coprime window, four complete ranges and two R8 controls k<=1607:')
    for n in [11,17,131,241]+r8: print(n, first(n,8,1607,100,False))


if __name__=='__main__': panel()
