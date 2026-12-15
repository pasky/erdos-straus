"""Opus reviewer, R2 checks for notes/z108/RECORD.md §§6-8 at ceb141d88. Own code (dual() from rev_dual.py logic)."""
import random
from fractions import Fraction as F
from math import gcd, lcm

def is_prime(n):
    if n < 2: return False
    for q in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % q == 0: return n == q
    d, s = n-1, 0
    while d % 2 == 0: d //= 2; s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41):
        x = pow(a, d, n)
        if x in (1, n-1): continue
        for _ in range(s-1):
            x = x*x % n
            if x == n-1: break
        else: return False
    return True

def chi(v, p): return 1 if pow(v % p, (p-1)//2, p) == 1 else -1

def data(p, x, y, d, n):
    B = pow(4*y, -1, p); A = pow(4*x, -1, p)
    while n*A < d*y: A += p
    r, s = (4*x*A-1)//p, (4*y*B-1)//p
    h = -((-(x*s+y*r))//(r*s))
    a, b = (n*B-d*x)//p, (n*A-d*y)//p
    K = d*r*s-A*s-B*r; T = 4*h*K-2-4*(a+b)
    assert n*K == a+b+4*a*b
    return dict(A=A, B=B, r=r, s=s, h=h, a=a, b=b, K=K, T=T)

def fresh_upto(p, Y):
    W, out = F(0), []
    for y in range(2, Y+1):
        best = None
        for x in range(1, y):
            if chi(x*y, p) != -1: continue
            d = p*(x+y)//(4*x*y)+1; n = 4*d*x*y-p*(x+y)
            if best is None or F(x, n) > best[0]: best = (F(x, n), x, y, d, n)
        if best and best[0] > W: W = best[0]; out.append(best[1:])
    return out

def triangle(p):
    rows = fresh_upto(p, 26)
    sig = [(x, y, n) for x, y, d, n in rows]
    assert sig == [(11, 13, 192), (13, 15, 68), (11, 19, 42), (19, 20, 9), (5, 26, 1)], sig
    tri = []
    for (x, y, d, n) in rows:
        D = data(p, x, y, d, n)
        if (x, y) in ((11, 13), (11, 19), (19, 20)):
            tri.append((x, y, n, D['r'], D['s'], D['K'], D['T']))
            assert d % 3 == 0 and D['K'] % 3 == 0 and gcd(3, D['A']*D['B']*D['r']*D['s']) == 1   # (4) at k=3
            assert d % n != 0
    assert tri == [(11, 13, 192, 7, 31, 72, -2), (11, 19, 42, 7, 55, 18, -2), (19, 20, 9, 55, 31, 9, -2)], tri
    Q = [F(data(p, x, y, d, n)['A']*data(p, x, y, d, n)['s'], data(p, x, y, d, n)['B']*data(p, x, y, d, n)['r'])
         for (x, y, d, n) in rows if (x, y) in ((11, 13), (11, 19), (19, 20))]
    for q in Q: assert (q.numerator + q.denominator) % 3 == 0          # each Q = -1 mod 3
    assert Q[1]*Q[2]/Q[0] == F(20, 13)
    assert ((3*p+1)//4) % 2 == 1 and ((p+3)//4) % 2 == 1                 # even price 260 cannot divide
    R31 = 31*p+1; assert R31 % (4*13) == 0 and R31 % (4*20) == 0 and R31 % (4*5*26) == 0
    x, y, d, n = rows[-1]; assert (x, y, n) == (5, 26, 1) and d == R31//520 and chi(5*26, p) == -1
    return d

if __name__ == '__main__':
    p0 = 1790209
    print('p0 d(5,26)=', triangle(p0))
    M = 4*lcm(*range(1, 27))**2
    random.seed(108); hits = 0
    while hits < 6:
        t = random.randrange(1, 10**6)
        p = p0 + t*M
        if p % 840 in (1, 121, 169, 289, 361, 529) and is_prime(p):
            triangle(p); hits += 1; print('progression ok t=', t, 'p~10^%d' % (len(str(p))-1))
    # 51769: repeated unwrapped labels among unpaid fresh rows
    p = 51769; labels = []
    for l in open('/tmp/z108rev.PUqG/mine.51769'):
        x, y, d, n = map(int, l.split())
        if d % n: D = data(p, x, y, d, n); labels += [D['r'], D['s']]
    print('51769 unpaid labels', labels, 'repeated:', len(labels) != len(set(labels)))
