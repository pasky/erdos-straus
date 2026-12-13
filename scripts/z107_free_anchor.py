# z107 FREE: how often does the restricted Type I family (I.d with e=j-level, z84 Thm 1) at p in M use the least nonresidue
# field t=q, and how often is it empty. Hard primes p<=X.
import sys
from z107_free_typeI import typeI, sqfree, least_nonres
X=int(sys.argv[1]); M={1,121,169,289,361,529}
def isp(n): return n>1 and all(n%d for d in range(2,int(n**.5)+1))
tot=empty=hasq=jminq=0; empt=[]
for p in range(3,X+1):
    if p%840 in M and isp(p):
        s=typeI(p); q=least_nonres(p); tot+=1
        if not s: empty+=1; empt.append(p); continue
        ts={sqfree(j) for j,*_ in s}
        hasq+= q in ts
        jminq+= sqfree(min(j for j,*_ in s))==q
print("hard primes",tot,"restricted-TypeI empty",empty,empt[:20],"t=q present",hasq,"t(jmin)=q",jminq)
