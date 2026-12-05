"""Find actual prime inputs attaining the two length-seven q=23 miss cores.
An exact primality test on the first successful proposals; not a least-p claim.
"""
from sympy import isprime
from z83_jug_dyadic import prime, factors
from z84_word_sign_check import at_outer

for a,b in [(4,3),(3,4)]:
    F0=97**a*37**b
    for j in range(2,1000000,2):
        L=23*j+1;n=24*L*F0-23
        if n%840 not in (1,121,169,289,361,529) or not isprime(L) or not isprime(n):continue
        if any(pow(n,(u-1)//2,u)!=1 for u in (11,13,17,19)):continue
        assert prime(L) and prime(n) and not at_outer(n,23)
        assert pow(n,11,23)==22
        print('n L F n%840 n%23:',n,L,factors((n+23)//24),n%840,n%23)
        break
    else: raise AssertionError('no example')
