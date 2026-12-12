"""Critical values at all static h, without looking for an ES solution."""
from collections import defaultdict
from math import isqrt,gcd
from z92_cover_halves import square_divisors


def trace(p):
    assert p%8==1 and all(p%d for d in range(2,isqrt(p)+1))
    H = defaultdict(lambda: {1:set(),-1:set()})
    for a in range(1,(3*p+1)//4+1):
        for s in (-1,1):
            for h in square_divisors(2*a-s):
                if h%4!=3:
                    continue
                b,r = divmod(p*h+1,4*a)
                if r or b<a:
                    continue
                assert (a+b-s)%h==0
                H[h][s].update([a,b])
    return H


def assess(p):
    H = trace(p)
    assert (p-1)//2 in H[p-2][1] and (p+1)//2 in H[p+2][-1]
    overlap = [h for h,R in H.items() if R[1] and R[-1]]
    full = []
    weak = []
    for h in overlap:
        for a in H[h][1]:
            for b in H[h][-1]:
                if (a+b)%h==0:
                    g = gcd(a,b)
                    assert ((p*h+1)//4)%(a*b//(g*g))==0
                    (weak if (2*a-1)%h else full).append((h,a,b))
    print(p,sum(bool(R[1]) for R in H.values()),sum(bool(R[-1]) for R in H.values()),overlap[:8],full[:1],weak[:1],flush=True)
    return H

if __name__=='__main__':
    for p in (17,73,97,193,241,409,433,577,1321,2521,3361,5569,9601,14281,21841):
        H=assess(p)
        if p in (193,433):
            print('63',H[63])
        if p==193:
            N=(p*63+1)//4
            residues={i%63 for i in range(1,N+1) if N%i==0}
            assert all(-i%63 not in residues for i in residues)
        if p==3361:
            for s in (-1,1):
                print(s,sorted(h for h,R in H.items() if R[s]))
            assert all(not R[1] or not R[-1] for R in H.values())
