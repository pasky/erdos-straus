# z107 FREE: all Type I levels e (z84 GEOM_LATTICE Thm 1 (I.b)): e,b>=1, m | 4eb^2+1, m ≡ -p (mod 4eb), m=4ebd-p, d>=1.
# Search bound: 4ebd - p = m <= 4eb^2+1 and d>=1  => 4eb <= p+4eb^2+1 (always); we bound 4eb <= 4p (since m|4eb^2+1 and
# d = (m+p)/(4eb) >=1; Type I needs X=ebd, Y=edt < ... ; we use eb <= p, which covers all solutions since X=ebd<p).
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
