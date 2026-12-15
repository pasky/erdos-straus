# Reviewer sanity replay for notes/z109/CLOCK.md §§4–5 (b2ab70414). Finite checks only; not a proof check.
import random
from sympy import primerange, legendre_symbol, isprime
from fractions import Fraction as F
# (1) §5 payment identity: p≡1 (4), k≡3 (4), q≡-1 (k), q | p+k  =>  4/p = 1/X + q/(u p X) + 1/(u p X)
random.seed(1); n=0
for k in [7,11,19,23,31,43]:
    for q in [q for q in primerange(5,3000) if q%k==k-1][:15]:
        for t in range(1,6):
            # force q|p+k with p+k = 4*q*s; keep p≡1 (4)
            s=random.randint(1,10**6); p=4*q*s-k
            if p%4!=1: continue
            X=(p+k)//4; u=(q+1)//k; assert X%q==0
            assert F(4,p)==F(1,X)+F(1,u*p*X//q)+F(1,u*p*X); n+=1
print('payment identity ok',n)
# (2) §5 example X=z^2+3, p=4z^2+9: psi_k forces 4z^2=-(k+9); need -(k+9) square mod q. k=3 => never for q≡2 (3).
assert all(legendre_symbol(-12%q,q)==-1 for q in primerange(5,200000) if q%3==2)
for k in [7,11,19,23,31,43,47,59]:
    Q=[q for q in primerange(5,2*10**6) if q%k==k-1 and (k+9)%q]
    fr=sum(legendre_symbol(-(k+9)%q,q)==1 for q in Q)/len(Q)
    print(f'k={k}: #q={len(Q)} frac(-(k+9) QR)={fr:.3f}  (note bound 1/[L_k:Q]>=1/4)')
