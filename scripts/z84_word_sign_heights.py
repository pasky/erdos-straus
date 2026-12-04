"""Check primes and numerical inequalities of the two supply examples.
Input counts are from the standalone segmented C sieve, not a second census.
"""
from pathlib import Path
from math import comb
from z83_jug_dyadic import prime

for row in Path('data/z84/word_sign/supply.txt').read_text().splitlines()[1:]:
    q,eligible,three=(int(w.split('=')[1]) for w in row.split())
    r=q if q%4==3 else 4*q
    g=(q-1)//2 if r==q else q-1
    repair=0 if r==q else 3
    assert prime(q) and prime((q-1)//(2 if r==q else 4))
    assert repair==0 or q%8==5 and three>=repair
    s=eligible-repair; N=comb(s//2,2); D=(4*g+N-1)//N
    i=0
    while 3**i < g*2**i: i+=1
    L=i+1
    assert 10**18<q and s >= 4*D*L and s//2 >= (2*r).bit_length()
    assert D<(q-1)//(2 if r==q else 4)
    print('q,s,k,N,D,L,4DL:',q,s,2,N,D,L,4*D*L)
