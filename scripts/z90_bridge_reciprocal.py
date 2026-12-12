"""Exact reciprocal mask checks; no use of primality of the large shifted inputs."""
from collections import Counter
from math import gcd,lcm,prod
from sympy import divisors, factorint, isprime, n_order


def inspect(p, blocks, ds):
    k=prod(blocks)
    x=(p+k)//4
    assert p%4==1 and gcd(x,k)==1
    assert all(r%4==3 and pow(p,(r-1)//2,r)==r-1 for r in blocks)
    dims=[]
    for r in blocks:
        dims.append(len({a%r for a in ds}))
    full=Counter(sum(1<<j for j,r in enumerate(blocks) if (a+x//a)%r==0)
                 for a in ds if a*a<x)
    ordinary=[]
    for mask in range(1,1<<len(blocks)):
        d=prod(r for j,r in enumerate(blocks) if mask>>j&1)
        z=Counter(a%d for a in ds)
        ordinary.append(sum(v*z[-a%d] for a,v in z.items())//2)
    print(k,len(ds),dims,sorted(full.items()),ordinary)
    return full,ordinary


for p,k in [(3153419441929,6506471),(11119687681,2017151),(8813281,963359),(280636280569,511031)]:
    assert isprime(p)
    blocks=list(factorint(k))
    assert prod(blocks)==k
    inspect(p,blocks,divisors((p+k)//4))

blocks=[19,31,79]
k=prod(blocks)
q=53
assert all(n_order(q,r)==r-1 for r in blocks)
L=lcm(*(r//2 for r in blocks))
assert L==585
hist=[]
orders=[]
for shift,t in enumerate((67842199,8378389)):
    assert isprime(t) and t%k==q**(2*shift)
    X=q**(L-2)*t
    p=4*X-k
    assert p%840==1
    F,O=inspect(p,blocks,[s*q**j for j in range(L-1) for s in (1,t)])
    for mask in range(1,8):
        d=lcm(*(r//2 for j,r in enumerate(blocks) if mask>>j&1))
        assert sum(v for a,v in F.items() if a&mask==mask)==L//d-1+shift
    assert bool(O[-1])==bool(shift)
    hist.append(F)
    orders.append(O)
assert all(y-x==1 for x,y in zip(*orders))
assert hist[0]-hist[1]==Counter({0:1}) and hist[1]-hist[0]==Counter({7:1})
