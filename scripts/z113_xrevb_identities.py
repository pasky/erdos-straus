# z113 XREVB independent replay (see data/z112/xreview/*_OPUS.md)
from sympy import symbols, simplify, together, factor
a,b,a1,b1,e,F=symbols('a b a1 b1 e F',positive=True)
u=(1+e*a*b)/(a1*b1)
p=F*(e*a*b+u*a1*b1)/(a*a1+b*b1)
d=(F*u*a1-p*b)/a; s=(p*a-F*u*b1)/b
for name,ex in [("ds",d*s-(e*u*F**2-p**2)),("p1",e*d*a**2-u*s*a1**2-p),("p2",u*d*b1**2-e*s*b**2-p),
  ("id1",None)]:
    if ex is not None: print(name, simplify(together(ex)))
# §10 identities: Delta A^2+4p^2T=(2p^2B-C0A)^2 ; (H-4p^2)(A+B)^2+4T=H(A-B)^2 on conic p^2(A+B)^2-HAB=T
A,B,H,P=symbols('A B H P',positive=True)
T=P**2*(A+B)**2-H*A*B; C0=H-2*P**2; Dl=H*(H-4*P**2)
print("id1",simplify(Dl*A**2+4*P**2*T-(2*P**2*B-C0*A)**2))
print("id2",simplify((H-4*P**2)*(A+B)**2+4*T-H*(A-B)**2))
# GAIN2 §11 / DRIFT §11: S=H0 e I+^2 = R0 + C with h e a'b' = 1+kP, I+=ab'+ba', I-=ab'-ba', R0=ab kP, C=ab+H0 e I-^2, H0=h/4
aa,bb,ap,bp,ee,h=symbols('aa bb ap bp ee h',positive=True)
kP=(h*ee*ap*bp-1)
S=(h/4)*ee*(aa*bp+bb*ap)**2; R0=aa*bb*kP; C=aa*bb+(h/4)*ee*(aa*bp-bb*ap)**2
print("S=R0+C", simplify(S-R0-C))
