# z107 FREE: all Type I levels e (z84 GEOM_LATTICE Thm 1 (I.b)): e,b>=1, m | 4eb^2+1, m ≡ -p (mod 4eb), m=4ebd-p, d>=1.
# Search bound (audit R2): orient b<=t; 4ebd = p(1+b/t)+d/t <= 2p+2 (d<=b+t), so eb <= (p+1)/2 <= p; covers all
# parameters e up to the swap b<->t. This does not claim coverage of every ordered solution.
import sys
from z107_free_typeI import sqfree, least_nonres, divisors
p=int(sys.argv[1]); levels={}
for e in range(1,p+1):
    for b in range(1,p//e+1):
        N=4*e*b*b+1; mod=4*e*b
        for m in divisors(N):
            if (m+p)%mod==0:
                d=(m+p)//mod
                if d>=1: levels.setdefault(e,[]).append((b,m,d))
print(p,"q",least_nonres(p),"levels",sorted(levels)[:15],"sqfree",sorted({sqfree(e) for e in levels})[:15])
