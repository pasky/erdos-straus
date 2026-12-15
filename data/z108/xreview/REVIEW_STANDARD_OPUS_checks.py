"""Opus z108 review: independent arithmetic checks for notes/z108/STANDARD.md (ba24cfb8d)."""
from math import isqrt
B=724634171; E=2648045843; T=207444810506743291
P=15350915980075480561; D=114240; Q=P-D
def mr(n):
    if n<2: return False
    for q in [2,3,5,7,11,13,17,19,23,29,31,37,41]:
        if n%q==0: return n==q
    d=n-1;s=0
    while d%2==0: d//=2;s+=1
    for a in [2,3,5,7,11,13,17,19,23,29,31,37,41]:
        x=pow(a,d,n)
        if x in (1,n-1): continue
        for _ in range(s-1):
            x=x*x%n
            if x==n-1: break
        else: return False
    return True
assert all(n<3317044064679887385961981 for n in (B,E,T,P,Q))
print('prime',[mr(n) for n in (B,E,T,P,Q)])
k=74*B+9; H=(4*E*B*T-1)//P
print('4ebt-1=PH',4*E*B*T-1==P*H, 'H', H, 'k',k, 'kH=4eb^2+1',k*H==4*E*B*B+1,'b+t=2H',B+T==2*H)
print('81e',81*E==296*B-1333,'81t',81*T==32*B*B-229*B+18,'81P',81*P==2368*B*B-16658*B-729,'P=8eb-k',P==8*E*B-k)
def leg(a,p): r=pow(a%p,(p-1)//2,p); return -1 if r==p-1 else r
for p in (P,Q): print(p%840,[leg(r,p) for r in (2,3,5,7,B,E,T)])
print('mod4',B%4,E%4,T%4,'b mod 36',B%36)
def issq(n): return n>=0 and isqrt(n)**2==n
d1=229**2-4*32*18; d2=16658**2+4*2368*729; d3=16658**2+4*2368*(729+81*D)
print('discs',d1,d2,d3,[issq(d) for d in (d1,d2,d3)])
print('9+D',9+D, 3*38083==9+D, '37^2+4D',1369+4*D,677**2)
m=D//2; print(32+229*m+18*m*m, 64*97*9462239, mr(38083), mr(9462239), mr(677), mr(97))
# J symbol
J=1+m*B
def jac(a,n):
    a%=n; r=1
    while a:
        while a%2==0:
            a//=2
            if n%8 in (3,5): r=-r
        a,n=n,a
        if a%4==3 and n%4==3: r=-r
        a%=n
    return r if n==1 else 0
print('(J/t)',jac(J,T),'(Q/t)(P/t)',leg(T,Q)*leg(T,P), 'Pb mod t', (P*B)%T==T-2)
print('Q+3 mod 92',(Q+3)%92, 'P+9=b(8e-74)', P+9==B*(8*E-74))
print('inequalities', k>8*max(E,B), H>4*max(E,B), T*min(E,B)>P)
# e-variable identity check s=1
from fractions import Fraction as F
lin=F(81,4)-F(8*1333,296); lead=4-F(648,296)
for dl in (0,D): print('lin^2',lin**2,'lead*const',lead*(F(1369,4)+dl))
