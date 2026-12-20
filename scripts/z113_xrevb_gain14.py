# z113 XREVB independent replay (see data/z112/xreview/*_OPUS.md)
import cmath, math
from fractions import Fraction
p,k=679415689,67
A=[0,1,2,3,4,34,35,36]
s=0.0
for h in range(1,k):
    z=sum(cmath.exp(2j*math.pi*h*i/k) for i in A); s+=math.log(abs(z))
prod=math.exp(s); print("float |prod|",prod)
# exact resultant Res(Phi_67, P_A) via polynomial remainder sequence over Fractions
def polymod(a,b):
    a=a[:]
    while len(a)>=len(b) and any(a):
        c=Fraction(a[-1])/b[-1]; sh=len(a)-len(b)
        for i,bi in enumerate(b): a[sh+i]-=c*bi
        while a and a[-1]==0: a.pop()
    return a
def res(a,b):
    # resultant of a,b (coeff lists low->high), using Euclid
    if len(b)==1: return Fraction(b[0])**(len(a)-1)
    da,db=len(a)-1,len(b)-1
    r=polymod(a,b)
    if not r: return 0
    dr=len(r)-1
    # Res(a,b)=(-1)^{da*db} lc(b)^{da-dr} Res(b,r)
    return (-1)**(da*db)*Fraction(b[-1])**(da-dr)*res(b,r)
Phi=[1]*k
P=[0]*(max(A)+1)
for i in A: P[i]=1
R=res(Phi,P); print("exact Res",R)
N2=Fraction(abs(R))**2
lhs=N2*66**33; rhs=Fraction(192)**33
print("test2:",lhs>rhs, float(lhs/rhs))
# divisor classes of D0
D0=19*83*37*71; divs=[d for d in range(1,D0+1) if D0%d==0] if False else None
from itertools import product
cl=sorted({(a*b*c*d)%k for a in(1,19) for b in(1,83) for c in(1,37) for d in(1,71)})
diffs=sorted({(i-j)%k for i in A for j in A if i!=j})
pos=[d for d in diffs if pow(d,33,k)==1]
print("pos lifts",pos, set(pos)<=set(cl), all(((d in pos) != ((k-d)%k in pos)) for d in diffs))
print("x",(p+k)//4, (p+k)%4, ((p+k)//4)%D0, ((p+k)//4)//D0, pow(p,33,k))
