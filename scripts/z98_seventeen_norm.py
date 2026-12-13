"""Direct checks in the real quadratic orders of SEVENTEEN §10."""
from math import gcd, isqrt
from scripts.z98_seventeen_mix import prime, rows


def witnesses(p, r, e, f):
    B = 2*e*r
    D = B*(B*f*f+1)
    for y in range(1,1+p*p//(4*B)):
        h = p*p+4*D*y*y
        x = isqrt(h)
        if x*x != h:
            continue
        s = x-2*B*f*y
        a = f*s-y
        if a <= 0:
            continue
        assert s == p-2*r
        X,Y,Z = e*a*y,p*e*a*f,p*e*y*f
        assert 4*X*Y*Z == p*(X*Y+Y*Z+Z*X)
        yield x,y,a,s


for p,r,e,f in [(2521,1249,2,7),(68209,33937,1,1),(96769,48259,7,2)]:
    assert prime(p) and prime(r) and p<3*r and 2*r<p
    print('norm', p,r,e,f,list(witnesses(p,r,e,f)))

p = 3361
# Even before any split filter this exhausts every possible r of a payment.
assert prime(p)
for a,b,e,f in rows(p):
    r = (p-(a+b)//f)//2
    print('output',p,a,b,e,f,r)
    assert not prime(r)
for r,e,f in [(1679,29,10),(1661,5,1)]:
    B = 2*e*r
    valid = [s for s in range(1,p,2) if (p*p-s*s)%(4*B)==0
             and f*s <= (p*p-s*s)//(4*B)+1]
    assert valid == [p-2*r]
    print('composite single root', r, valid, list(witnesses(p,r,e,f)))

r = 1123
B = Q = 2*r
D = B*(Q+1)
assert prime(r) and p<3*r and 2*r<p and pow(D,(p-1)//2,p) == 1
assert not list(witnesses(p,r,1,1))
d = 23583
c = D//d
assert c*d == D and gcd(c,d) == 1 and d%8 == 7
for q in (3,7,107,1123):
    assert prime(q) and pow(-p*(d if d%q else -4*c),(q-1)//2,q)==1
assert D == 2*3*7*107*1123
points = []
for z in range(1,90):
    for x in range(1+isqrt(p*Q*z*z//d)):
        y = isqrt((d*x*x+p*z*z)//(4*c))
        if 4*c*y*y == d*x*x+p*z*z:
            points.append((z,x,y))
print('reduced points through 89', points)
assert points == [(89,549,2887)]
assert 18427791*250 == 2*33937*(2*33937+1)
assert 18427791-4*250*136**2 == -68209
