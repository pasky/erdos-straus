"""One actual triple outside the signed projection, §11 of notes/z89/OBSTRUCT.md."""
from fractions import Fraction
from math import isqrt
from scripts.z89_obstruct import divisors

p = 200041
assert p % 840 == 121 and all(p%d for d in range(2,isqrt(p)+1))
e,b,t,d = 71,719,34616,1
x,y,z = e*b*d,e*t*d,p*e*b*t
k,H = 4*x-p,(4*(z//p)-1)//p
assert (k,H)==(4155,35335) and k*H==4*e*b*b+1
neg = lambda R: pow(R,(p-1)//2,p)==p-1
for j,V in [(k,x),(H,z//p)]:
    ds=[r for r in divisors(V) if neg(r)]
    assert not any(j<4*r<4*p for r in ds)
    print(j,'negative divisors',sorted(ds))
examples=[(x,y,z),(50025,6671367350,174035670),(310127163038,7751590,50335)]
for triple in examples:
    assert sum(Fraction(1,n) for n in triple)==Fraction(4,p)
# Check every seed directly, without using the divisor criterion or the carry formulas.
hits=[None]*len(examples)
for r in range(1,p):
    if not neg(r):
        continue
    a=-p%(4*r)
    h=(-pow(p,-1,4*r))%(4*r)
    first={(p+a)//4,p*((a+1)//4),p*((p*h+1)//4)}
    for i,tri in enumerate(examples):
        if hits[i] is None and not first.isdisjoint(tri):
            hits[i]=r
print('first seeds',hits)
assert hits[0] is None and all(hits[1:])
