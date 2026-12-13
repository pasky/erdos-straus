# Independent symbolic check of the DESCENT.md identities (Opus reviewer).
import sympy as sp
m,H,e,x,R,T,a,b,B,C,A,u,p,q = sp.symbols('m H e x R T a b B C A u p q')
Q = lambda x,R,T: m*x**2+85*R**2+5*e*T**2-17*m*H*x*R
ok=[]
# conic from the P data: m a b = N+e, N=17B^2, U=17B, p a+q b=U H, pq=5
for (pp,qq) in [(1,5),(5,1)]:
    bb=(17*B*H-pp*a)/qq
    e_=m*a*bb-17*B**2
    ok.append(sp.simplify(Q(pp*a,B,1).subs(e,e_))==0)
    # C initial = 5(a+b)/e : e*C = 17 beta H R - D x with beta=p, D=p-q
    ok.append(sp.simplify(17*pp*H*B-(pp-qq)*pp*a - 5*(a+bb))==0)
    # e | K: m(UH)^2 + 16 N = m (17BH)^2 + 16*17B^2 ; mod e: b=-a+ce... check m(UH)^2+16N = (D a)^2 m + 16N + mult of (a+b)
    D=pp-qq
# moves preserve the form
ok.append(sp.expand(Q(17*H*R-x,R,T)-Q(x,R,T))==0)
ok.append(sp.expand(Q(5*x,m*H*x-5*R,5*T)-25*Q(x,R,T))==0)
for beta in (1,5):
    alpha=5//beta; D=beta-alpha
    K=16+17*m*H**2
    Cf=(17*beta*H*R-D*x)/e
    Af=(D*m*H*x+16*beta*R)/e
    # (2): 16 e C + D x K = 17 H (D m H x + 16 beta R)
    ok.append(sp.expand(16*(17*beta*H*R-D*x)+D*x*K-17*H*(D*m*H*x+16*beta*R))==0)
    # (3a): e*(17 alpha A R - D u + 80 T^2) = 16*Q with u = m x C
    lhs=17*alpha*(D*m*H*x+16*beta*R)*R - D*m*x*(17*beta*H*R-D*x) + 80*e*T**2
    ok.append(sp.expand(lhs-16*Q(x,R,T))==0)
    # (3b): e(u-5 beta T^2) - (m alpha x^2 + 85 beta R^2) = -alpha*Q ... check proportional to Q
    lhs=m*x*(17*beta*H*R-D*x) - 5*beta*e*T**2 - (m*alpha*x**2+85*beta*R**2)
    ok.append(sp.expand(lhs + beta*Q(x,R,T))==0)
    # Y update of C (weights swap): new e C' = 17 alpha H R' + D x' with R'=mHx-5R, x'=5x ; claim C'=alpha(K/e)x-alpha^2 C
    lhs=17*alpha*H*(m*H*x-5*R)-(-D)*5*x
    rhs=alpha*K*x-alpha**2*(17*beta*H*R-D*x)
    ok.append(sp.expand(lhs-rhs)==0)
    # X preserves e C (weights swap): 17 alpha H R - (-D)(17HR-x) = 17 beta H R - D x
    ok.append(sp.expand(17*alpha*H*R+D*(17*H*R-x)-(17*beta*H*R-D*x))==0)
print(ok, all(ok))
