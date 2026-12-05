"""Look for a multi-factor outer-11 word where every z83 small middle misses."""
from sympy import primerange
from z83_jug_dyadic import factors, divisors
from z84_word_sign_check import at_outer, negative, miss_middle11

for n in primerange(133,10**8):
    if n%840 not in (1,121,361) or n%11 not in (2,6):continue
    K=(n+11)//12; f=factors(K)
    if any(l%11 in (10,8,7) for l in f) or sum(e for l,e in f.items() if l%11!=1)<4:continue
    if not miss_middle11(n):continue
    if any(negative(m,(a+1)//m,((m*n+1)//a+1)//m) for m in (2,3,4,6,8,12,24)
           for a in divisors(m*n+1) if a%m==m-1 and 2*m-1<=a<=(m*n+1)//a):continue
    w=at_outer(n,11)
    assert w
    print('n class11 Kf Jf words at outer 11:',n,n%11,f,factors((11*n+1)//12),w)
    break
else: print('none in scan')
