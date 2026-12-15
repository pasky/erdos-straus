from fractions import Fraction as F
from math import lcm, gcd
p=12049; out=(1125135620,4002,12180); d=(6072,770385,2250271240)
r1=(6025,80125850,772413194); r2=(6026,26327065,299899610)
print(sum(F(1,x) for x in out)==F(4,p), sum(F(1,x) for x in d)==F(2,p), sum(x%2 for x in d))
print(F(lcm(*d),lcm(*out)))
J=lcm(*r1,*r2); print([q for q in (3,29) if J%q==0], [sum(F(1,x) for x in r)==F(2,p) for r in (r1,r2)])
print(F(2*r1[1],p),F(2*r2[1],p), F(2*r1[1],2*r2[1]))
