"""Test the 5/11 cross-conductor implication with actual words and ratio boxes."""
from collections import Counter
from pathlib import Path
from sympy import divisors, factorint, primerange, isprime


def screen(s):
    return [int(line.split()[0]) for line in Path('data/z58/screens',s+'.txt').read_text().splitlines() if not line.startswith('#')]


def five(p, middle):
    n = 5*p+1 if middle else p+5
    L = n//6
    residues = {q % 20 for q in factorint(L)}
    quad = residues <= {1,3,7,9}
    cyclo = residues <= {1,11}
    hit = False
    for a in divisors(n):
        if a % 5 != 4:
            continue
        m, r, t = (5, (a+1)//5, (n//a+1)//5) if middle else ((a+1)//5, 5, n//a)
        if min(m,r,t) < 2:
            continue
        assert m*r*t-r-t == p
        if pow(m*r-1,(p-1)//2,p) == p-1:
            assert any(u%4 == 0 for u in (m,r,t,m*r-1,m*t-1))
            hit = True
    assert hit == (not (quad or cyclo))
    return 'both' if quad and cyclo else 'Q' if quad else 'C' if cyclo else '-'


def eleven(p, second):
    N = (11*p+1)//12 if second else (p+11)//12
    res = sorted(q%11 for q,k in factorint(N).items() for _ in range(k) if q%11 != 1)
    predicted = all(r in (3,4,5,9) for r in res) or res in ([2],[6],[2,6])
    S = {d%11 for d in divisors(3*N if second else 3*N*p)}
    assert predicted == S.isdisjoint({-d%11 for d in S})
    return predicted


def panel(name, ns):
    stats = Counter()
    for p in ns:
        if p%24 != 1 or p%5 not in (1,4) or p <= 11:
            continue
        stats['eligible'] += 1
        F, J = five(p,False), five(p,True)
        K, T = eleven(p,False), eleven(p,True)
        if '-' not in (F,J):
            stats['5 passes both miss tests'] += 1
            stats['5 both strict cyclo'] += (F==J=='C')
            if K and T and pow(p,5,11)==10:
                assert p%5==1 and p%11 in (2,6)
                assert (J if p%11==2 else F) == 'C'
                stats['cascade '+str(p%11)] += 1
    print(name, dict(stats))


if __name__ == '__main__':
    panel('primes through 300000',primerange(13,300001))
    for s in ('star_prime_zeros','gstar_zeros','r8_zeros_1e10'):
        panel(s,screen(s))
    for p, f, j, k, t in ((2521,421,11*191,211,2311), (12601,11*191,10501,1051,11551)):
        assert (6*f,6*j,12*k,12*t) == (p+5,5*p+1,p+11,11*p+1)
        assert all(isprime(n) for n in (p, k, t, f//11 if p==12601 else f, j//11 if p==2521 else j))
    for p in (2521,12601,1897561):
        assert isprime(p)
        print(p, five(p,False), five(p,True), eleven(p,False), eleven(p,True))
