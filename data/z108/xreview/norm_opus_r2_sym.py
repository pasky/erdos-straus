import sympy as sp
y,t,e,F,l=sp.symbols('y t e F ell',positive=True)
C=20*l**2; H0=e**2*C+e*F
V=(y**2+H0-t**2)/(2*e*t); p=(V**2+C)/F
a=(e*V+t+y)/(2*e*l); z=(e*V+t-y)/(2*F); A=(a+z)/e
chk=lambda ex: sp.simplify(sp.expand(sp.together(ex)))
print('square id', chk((e*V+t)**2-y**2-e*F*(p*e+1)))
print('4laz', chk(4*l*a*z-(p*e+1)))
s=4*l*a*A-p; s2=4*l*z*A-p
print('s', chk(s-(4*l*a**2+1)/e), "s'", chk(s2-(4*l*z**2+1)/e))
print('N=ss\'', chk(p**2+4*l*A**2-s*s2))
B=F+e*l; D=F-e*l
print('a via A', chk(a-(y+e*F*A)/B))
print('A formula', chk(A-(B*(y**2+t**2+H0)+2*D*t*y)/(4*e**2*l*F*t)))
print('a formula', chk(a-((y+t)**2+H0)/(4*e*l*t)), 'z formula', chk(z-((y-t)**2+H0)/(4*F*t)))
# y quadratic over Q(a): y^2+2ty+(H0+t^2-4 e l t a)=0
print('y min poly', chk(y**2+2*t*y+H0+t**2-4*e*l*t*a))
# minimum of A
ymin=-D*t/B
print('A min', chk(A.subs(y,ymin)-(t/(e*B)+B*H0/(4*e**2*l*F*t))))
# p(0)/p4
P=sp.Poly(sp.expand(p*1),y); p4=P.coeff_monomial(y**4); p0=P.coeff_monomial(1)
print('p4', chk(p4-1/(4*e**2*t**2*F)), 'p0/p4', chk(p0/p4-((H0-t**2)**2+4*e**2*t**2*C)))
k=4*l*p4*(t**2+H0)**2-4*l*p0
print('k', chk(k-4*l/e))
# quartic forms
print('s form', chk(s*e*4*e**2*l*t**2 - (((y+t)**2+H0)**2+4*e**2*l*t**2)))
print("s' form", chk(s2*e*4*F**2*t**2 - (l*((y-t)**2+H0)**2+4*F**2*t**2)))
print('(s+1)/4 form', chk((s+1)/4*16*e**3*l*t**2 - (((y+t)**2+H0)**2+4*e**2*l*t**2*(1+e))))
# limits
Y=sp.symbols('Y',positive=True)
print('s/p lim', sp.limit((s/p).subs(y,Y),Y,sp.oo), ' 4lA^2/p lim', sp.factor(sp.limit((4*l*A**2/p).subs(y,Y),Y,sp.oo)))
