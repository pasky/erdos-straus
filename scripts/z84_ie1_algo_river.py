"""All interior words with an outer letter dividing |p-u^2| (u the other outer letter).
Use the exact divisor sieve in IE1_ALGO.md.  No orbit length cutoff.
"""
from pathlib import Path
from math import gcd, lcm
from sympy import jacobi_symbol
from z83_jug_dyadic import divisors

STAR = tuple(int(s) for s in Path('data/z58/screens/star_prime_zeros.txt').read_text().splitlines() if s and s[0].isdigit())
HARD = (2521,3361,21841,76441,113035442521,183783601,2238327841,4367159449,3153419441929,3189177846574333650961)
Z7 = (105,1465,3865,4545,10305,12145,39361,67425)
R8 = (1590284203561,6955940568721)

def words(n):
    # Includes composites only with both endpoints units. Count orientations.
    out = []
    for v in divisors(n-1):
        if v < 2: continue
        for u in divisors(n+v):
            if u < 2 or (u+1)%v: continue
            t,r = divmod(n+u+v,u*v)
            assert r == 0 and gcd(n,u*v) == 1 and (n-u*u)%v == 0
            if t >= 2 and jacobi_symbol(u*v,n) == -1:
                out.append((u,t,v))
    return sorted(out)

def direct(n):
    # Independent height-limited (both orientations) control on small inputs only.
    return [(u,t,v) for u in range(2,n) for v in range(2,n) if (n-u*u)%v == 0
            for t,r in [divmod(n+u+v,u*v)] if t >= 2 and r == 0 and jacobi_symbol(u*v,n) == -1]

if __name__ == '__main__':
    for n in range(5,200,4): assert words(n) == sorted(direct(n))
    print('independent double loop agrees for n=5,9,...,197')
    ds=divisors(840)
    M=lcm(840,*(8*(841+v) for v in ds))
    assert gcd(M,29)==1
    z=((4-841)*pow(840*M,-1,29))%29
    s=1+M*z; p=1+840*s
    assert p%29==4 and all((p+v)%(841+v)==0 for v in ds)
    assert all(w%29 for w in [p,s]+[(p+v)//(841+v) for v in ds])
    print('Dickson gcd check at 29: z =',z,'p = 4 mod 29;',len(ds),'side forms')
    print('panel n count example(u,t,v); negative Jacobi unit word, NOT an 8/n decoder')
    for tag,ns in [('sq',(9,25,49,121,169)),('eight',(11,17,131,241)),('R8',R8),('Z7',Z7),('cmp',(17401609,)),('star',STAR),('hard',HARD)]:
        for n in ns:
            w=words(n)
            print(tag,n,len(w),w[0] if w else '-')
