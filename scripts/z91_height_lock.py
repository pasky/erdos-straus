"""Check honest level misses on a decreasing link, without concealing any digit."""
from sympy import divisors, isprime, primerange


def hit(n, t):
    s = {d % t for d in divisors(n)}
    return not s.isdisjoint({-d % t for d in s})


def tests(p, t):
    assert t % 4 == 3 and t % p
    return (hit(p*((p+t)//4), t), hit(p*((1+t)//4), t), hit((p*t+1)//4, t))


p, q, z, y = 99961, 19, 99923, 16657
assert all(map(isprime, (p, q, z, y)))
assert p % 840 == 1 and p-2*q == z and p+z == 12*y
assert all(pow(r,(p-1)//2,p)==1 for r in primerange(2,q))
assert all(pow(r,(p-1)//2,p)==p-1 for r in (q,z,y))
print('p least Z Y', p,q,z,y)
for r in (z,y):
    s = pow(-p, -1, 4*r)
    print('seed inverse hits',r,s,tests(p,s))
    rows = [(b,tests(p,b*r)) for b in range(1,q*q+1) if b*r % 4 == 3]
    print('positive multipliers',len(rows),'hits',*[sum(flags[j] for _, flags in rows) for j in range(3)])
    print('any hits',[(b, flags) for b,flags in rows if any(flags)])
