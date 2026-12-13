# z107 FREE §6.2 check: odd solutions of K*u*b - u - b = p (p≡1 mod 4) have K≡3 (4); if b≡3 (4) then
# (e*u, e*u*(K*u-1), p*e*(K*u-1)), e=(K*b-1)/4, is a Type I solution of 4/p (z84 (I.b) at b_z84=1, d=u, m=b, m'=K).
import sys
from fractions import Fraction as F
for p in map(int,sys.argv[1:]):
    n=ok=0; kres=set()
    for u in range(1,p+2):
        for b in range(u,p+2):
            num=p+u+b
            if u*b>num: break  # u*b−u−b is nondecreasing in b
            if num%(u*b): continue
            K=num//(u*b)
            if u%2 and b%2:
                kres.add(K%4)
                for (x,y) in ((u,b),(b,u)):
                    if y%4==3:
                        e=(K*y-1)//4; s=(e*x, e*x*(K*x-1), p*e*(K*x-1))
                        n+=1; ok+= F(1,s[0])+F(1,s[1])+F(1,s[2])==F(4,p) and (K*y-1)%4==0
    print(p,"odd-pair certificates",n,"verified",ok,"K mod 4 on odd pairs",sorted(kres))
