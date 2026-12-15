# Independent brute-force check of local orbit counts used in ADD §6.3 and STANDARD §9.
import itertools, random
from fractions import Fraction
def sl2(l):
    return [(a,b,c,d) for a in range(l) for b in range(l) for c in range(l) for d in range(l) if (a*d-b*c)%l==1]
def act(g,F,l):
    a,b,c,d=g; A,B,C=F  # H = g^T F g
    # g = [[a,b],[c,d]]
    H11=(a*a*A+2*a*c*B+c*c*C)%l
    H12=(a*b*A+(a*d+b*c)*B+c*d*C)%l
    H22=(b*b*A+2*b*d*B+d*d*C)%l
    return H11,H12,H22
def leg(x,l):
    x%=l
    if x==0: return 0
    return 1 if pow(x,(l-1)//2,l)==1 else -1
bad=0
for l in [5,7,11,13]:
    G=sl2(l)
    for D in [1,2,3,5,6,10,14]:
        if D%l==0: continue
        F=(1,0,D)  # diag form det D
        from collections import Counter
        cnt=Counter(act(g,F,l) for g in G)
        chi=leg(-D,l)
        allsym=[(A,B,C) for A in range(l) for B in range(l) for C in range(l) if (A*C-B*B-D)%l==0]
        assert set(cnt)==set(allsym) and len(set(cnt.values()))==1 and len(allsym)==l*(l+chi), (l,D)
        # STANDARD: B'=0, A'+B'=0, B'^2+D=0
        e1=[h for h in allsym if h[1]==0]; e2=[h for h in allsym if (h[0]+h[1])%l==0]
        nt=[h for h in allsym if (h[1]**2+D)%l==0]
        assert len(e1)==l-1 and len(e2)==l-1 and not set(e1)&set(e2)
        assert len(nt)==(1+chi)*(2*l-1) and len(set(nt)&(set(e1)|set(e2)))<=2
        # ADD: H=[f,2ad;2ad,de] det d; conds a=0, 4cda-f=0, 3cda-f+1=0 (c arbitrary unit)
        for c in range(1,l):
            if (6*c*D)%l==0: continue
            inv2d=pow(2*D,-1,l)
            conds=[lambda h:(h[1]*inv2d)%l==0, lambda h:(4*c*D*h[1]*inv2d-h[0])%l==0, lambda h:(3*c*D*h[1]*inv2d-h[0]+1)%l==0]
            S=[set(h for h in allsym if cd(h)) for cd in conds]
            for s in S: assert l-1<=len(s)<=2*l
            for i,j in [(0,1),(0,2),(1,2)]: assert len(S[i]&S[j])<=1,(l,D,c,i,j)
    print('ok',l)
# ADD: rank-one at l|d: proportion of g with (g^T F g)_22 == 0 mod l is 1/(l+1)
for l in [3,5,7]:
    G=sl2(l)
    for F in [(1,0,l),(2,1,(l+1)//2 if (l+1)%2==0 else None)]:
        if F[2] is None: continue
        A,B,C=F
        if (A*C-B*B)%l: continue
        p=sum(1 for g in G if act(g,F,l)[2]==0)
        assert Fraction(p,len(G))==Fraction(1,l+1),(l,F,p)
print('rank1 ok')
# STANDARD shear: proportion of g mod m with A' unit and A'+B'==0 mod m is <= 1/m (m=4s)
for m in [4,8,12]:
    G=sl2(m)
    for F in [(1,0,1),(1,0,3),(2,1,2),(3,1,5)]:
        n=sum(1 for g in G if (lambda h: __import__('math').gcd(h[0],m)==1 and (h[0]+h[1])%m==0)(act(g,F,m)))
        assert Fraction(n,len(G))<=Fraction(1,m),(m,F,n,len(G))
print('shear ok')
# Algebraic identities
for _ in range(2000):
    a,d,c=random.randint(1,10**6),random.randint(1,50),random.randint(1,50)
    w=4*a*a*d+1
    for f in [w]+[q for q in range(3,200,4) if w%q==0]:
        e=w//f; H11,H12,H22=f,2*a*d,d*e
        assert H11*H22-H12*H12==d
        r=3*a*c*d-f+1
        assert (4*(r-1)**2+9*c*c*d)%f==0
print('identities ok')
