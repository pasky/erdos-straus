"""Simultaneous 2/p incidence test. No input from any all-even representation."""
from collections import defaultdict, Counter
from fractions import Fraction
from math import gcd, isqrt
from z92_cover_halves import sources


def assess(p):
    groups = defaultdict(list)
    strata = Counter()
    for (v,k,n),S in sources(p).items():
        for d in S:
            u,w = (n+d)//k, (n+n*n//d)//k
            if v > w:
                continue
            pair = [x for x in (u,v,w) if x%p]
            if not pair:
                assert (u,v,w) == (p,2*p,2*p)
            else:
                if len(pair) == 1:
                    pair = [x for x in (u,v,w) if not x%p]
                r,s = pair
                g = gcd(r,s)
                assert pow((r//g)*(s//g),p//2,p) == (1 if v%4 else p-1)
            g = gcd(p*u*v//w, p*v*w//u, p*u*w//v)
            # sf of this gcd is sf(puvw); g is small here.
            D = g
            for i in range(2, isqrt(g)+1):
                while D%(i*i) == 0:
                    D //= i*i
            T = isqrt(p*u*v*w//D)
            assert T*T*D == p*u*v*w and T%u == T%v == T%w == 0
            A,B,C = T//u,T//v,T//w
            a = (A&-A).bit_length()-1
            assert a >= 1 and B*C%2 == 1 and (B+C)%(2**(a+1)) == 2**a
            assert (2*v-p)*(2*w-p) == p*p+2*D*A*A
            assert 2*D*A*B*C == p*p*(A+B+C)
            assert ((2*v-p)//gcd(p*v,2*v-p)) == k
            assert gcd(p*u*v//w, p*u*w//v) % D == 0
            strata[a] += 1
            groups[D].append((A,a,v,w,u))
    wins = []
    for D,records in groups.items():
        for A,a,v,w,u in records:
            for x in set((v,w)):
                g = gcd(p*x,2*x-p)
                k,N = (2*x-p)//g,p*x//g
                if gcd(k,p)>1:
                    continue
                for H,h,y,z,r in records:
                    if h>=a or (p*p+2*D*H*H)%k:
                        continue
                    den = gcd(A,H)
                    L,R = A//den,H//den
                    if (L+R)%k or N%(2*L*R):
                        continue
                    c = (N//(2*L*R))*((L+R)//k)
                    sol = (x//2,c*L,c*R)
                    assert sum(Fraction(1,i) for i in sol)==Fraction(4,p)
                    wins.append((D,A,H,a,h,x,k,(y,z),sol))
    print(p,dict(strata),len(wins),wins[:1])


for prime in (73,97,193,241,337,409,577,1009,2521,3361,5569,9601,21841):
    assess(prime)
