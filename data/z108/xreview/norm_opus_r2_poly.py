"""Polynomial-level replay of NORM §§9-10 at concrete parameters (ell,F,e,tau)."""
import sympy as sp
from itertools import product
y=sp.symbols('y')
def run(l,F,e,tau):
    t=2*tau; C=20*l**2; H0=e**2*C+e*F
    V=(y**2+H0-t**2)/sp.Integer(2*e*t); p=sp.expand((V**2+C)/F)
    a=sp.expand((e*V+t+y)/(2*e*l)); z=sp.expand((e*V+t-y)/(2*F)); A=sp.expand((a+z)/e)
    s=sp.expand(4*l*a*A-p); s2=sp.expand(4*l*z*A-p); X=sp.expand(l*a*A)
    out={}
    for name,P in [('s',s),("s'",s2),('(s+1)/4',(s+1)/4),('a',a),('A',A),('p',p)]:
        fl=sp.factor_list(sp.Poly(P,y,domain='QQ'))[1]
        out[name]=[f.degree() for f,m in fl for _ in range(m)]
    # direct tests mod s via field arithmetic: remainders
    sP=sp.Poly(s,y,domain='QQ')
    hits=[]
    for h,i,jj in product(range(3),repeat=3):
        R=sp.Poly(sp.expand(l**h*a**i*A**jj),y,domain='QQ')
        if (4*R+1).rem(sP).is_zero: hits.append(('refl',h,i,jj))
        if (sp.Poly(X,y,domain='QQ')+R).rem(sP).is_zero: hits.append(('X+R',h,i,jj))
    # rows at j=a,A: every subproduct of irreducible factors; class -1 needs rem(d, j) a nonzero constant
    bad=[]
    for jn,j in (('a',a),('A',A)):
        jP=sp.Poly(j,y,domain='QQ')
        for rn,P in (('p+4lj2',p+4*l*j**2),('4lj2p+1',4*l*j**2*p+1)):
            fl=sp.factor_list(sp.Poly(sp.expand(P),y,domain='QQ'))[1]
            facs=[f for f,m in fl for _ in range(m)]
            for mask in product((0,1),repeat=len(facs)):
                if not any(mask): continue
                d=sp.Poly(1,y,domain='QQ')
                for f,mk in zip(facs,mask):
                    if mk: d=d*f
                r=d.rem(jP)
                if r.degree()<=0 and not r.is_zero and d.degree()>0:
                    bad.append((jn,rn,d.degree(),mask))
            out[(jn,rn)]=[f.degree() for f in facs]
        # N row at A: divisors d with rem(d,A) proportional... list factor degrees
    Nf=sp.factor_list(sp.Poly(sp.expand(p**2+4*l*A**2),y,domain='QQ'))[1]
    out['N(A)']=[f.degree() for f,m in Nf for _ in range(m)]
    print((l,F,e,tau),out,'mod-s hits',hits,'row const-class subproducts',bad)
for args in [(19,401,131,1009),(31,1021,151,2003),(19,401,131,7)]:
    run(*args)
