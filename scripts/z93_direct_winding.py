"""Finite power-orbit checks for DIRECT §4, direct sums on small groups."""
from math import gcd

for H,p,t in [(44,17,10),(1456,18553,24)]:
    assert gcd(H,p)==1 and all(p%d for d in range(2,p) if d*d<=p)
    D = [d for d in range(1,H+1) if H%d==0]
    assert next(j for j in range(1,t+1) if pow(p,j,4*H)==1)==t
    miss = []
    for j in range(t):
        r = pow(p,j,4*H)
        if not any((a+b+r*c)%(4*H)==0 or (r*(a+b)+c)%(4*H)==0
                   for a in D for b in D for c in D):
            miss.append(j)
    print(H,p,t,miss)
    assert [j for j in miss if j%2]==[1,t-1]
