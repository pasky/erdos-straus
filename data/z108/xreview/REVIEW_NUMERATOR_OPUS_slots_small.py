# Reviewer: small-scale independent probe of Thm F mechanism (outside its p>=1e6 hypothesis) + exception check.
import sys; sys.path.insert(0,'.')
from itertools import combinations
from REVIEW_NUMERATOR_OPUS_xcheck import all_triples, isprime
from fractions import Fraction as F
res={}
for P in range(3001, 9000, 2):
    if not isprime(P): continue
    for s in (-1, 1, -3, 3, -7, 7):   # s = 5P-4Q
        if (5*P - s) % 4: continue
        Q=(5*P-s)//4
        if not isprime(Q): continue
        a={c for t in all_triples(4,P) for c in combinations(t,2)}
        b={c for t in all_triples(5,Q) for c in combinations(t,2)}
        res.setdefault(s,[0,0]); res[s][0]+=1; res[s][1]+= bool(a&b)
        if s==-1:
            B=Q-P; assert F(1,2*B)*2+F(1,P*B)==F(4,P) and F(1,2*B)*2+F(1,Q*B)==F(5,Q)
print(res)
