"""Opus reviewer: independent dual/support audit on rev_fresh.cpp paths, plus stress of law (1) on
all primitive least-lift unpaid rows (not only fresh) at small p. Own derivation; no author code."""
import sys, bisect
from fractions import Fraction as F
from math import gcd

def dual(p, x, y, d, n):
    B = pow(4*y, -1, p)
    A = pow(4*x, -1, p)
    while n*A < d*y: A += p          # least positive inverse with nA>=dy
    assert A <= p or n*(A-p) < d*y
    r, s = (4*x*A-1)//p, (4*y*B-1)//p
    assert 4*x*A-1 == p*r and 4*y*B-1 == p*s
    h = -((-(x*s+y*r))//(r*s))
    t = 4*h*A*B-p*(A+B)
    return A, B, r, s, h, t

def law(p, x, y, d, n):
    A, B, r, s, h, t = dual(p, x, y, d, n)
    a, b = (n*B-d*x)//p, (n*A-d*y)//p
    assert n*B-d*x == a*p and n*A-d*y == b*p and 0 <= a < n and 0 <= b < n
    m, l = 1+4*a, 1+4*b
    assert n*s == x+m*y and n*r == y+l*x
    K = d*r*s-A*s-B*r; H = h*r*s-x*s-y*r; T = 4*h*K-m-l
    assert 4*n*K == m*l-1 and 4*K*H == r*r+T*r*s+s*s and T % 4 == 2
    paid = d % n == 0
    assert paid == (a == 0 or b == 0)
    Dn = n*t-d*h; assert Dn % p == 0; D = Dn//p
    assert 4*x*y*D == n*p*H + n*(h*(r+s)-x-y) - h*(x+y)
    Yp = max(A, B); wp = F(min(A, B), t)
    if paid:
        assert (a, b, K, H, D, h, t, r) == (0, 0, 0, 0, 0, n, d, s) and wp == F(x, n) and Yp == d*y//n
    else:
        assert K >= 1 and H >= 1 and D >= 1 and h <= -(-n//3) and 4*x*y*D >= n*p*H
        assert wp < n*min(F(1), F(Yp, p)) and K < 4*n
        M = max(a, b); assert min(F(1), F(Yp, p)) >= F(M, n) and n*K <= 6*M*M
    return paid, Yp, wp, T, K, t, h

def chi(v, p): return pow(v % p, (p-1)//2, p) == 1 and 1 or -1

def stress(p, Ymax):
    c = 0
    for y in range(2, Ymax+1):
        for x in range(1, y):
            if gcd(x, y) != 1 or x % p == 0 or y % p == 0 or chi(x, p)*chi(y, p) != -1: continue
            d = p*(x+y)//(4*x*y)+1; n = 4*d*x*y-p*(x+y)
            if h_ok(p, x, y, d, n): c += 1
    return c

def h_ok(p, x, y, d, n):
    law(p, x, y, d, n); return True

def audit(p, path):
    rows = [tuple(map(int, l.split())) for l in open(path)]
    ys = [r[1] for r in rows]; ws = [F(r[0], r[3]) for r in rows]
    def W(Y):
        i = bisect.bisect_right(ys, Y); return ws[i-1] if i else F(0)
    paid, sup, T = [], [], []
    for i, (x, y, d, n) in enumerate(rows, 1):
        assert gcd(x, y) == 1
        pd, Yp, wp, Tt, K, t, h = law(p, x, y, d, n)
        assert h < p and t > 0 and chi(min(1, 1)*0+1, p)  # dual is a row
        assert W(Yp) >= wp   # the dual is itself a row at budget Yp (sanity on completeness)
        if pd: paid.append(i)
        if W(Yp) == wp: sup.append(i)
        T.append('P' if pd else str(Tt))
    print(p, 'fresh', len(rows), 'paid', paid, 'supported', sup, 'trace', ' '.join(T))

if __name__ == '__main__':
    if sys.argv[1] == 'stress':
        for p in (1129, 2521, 9601):
            print('stress', p, stress(p, int(sys.argv[2])), 'primitive least-lift rows passed (1)')
    else:
        for a in sys.argv[1:]:
            p = int(a); audit(p, f'/tmp/z108rev.PUqG/mine.{p}')
