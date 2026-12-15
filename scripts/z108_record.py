"""Audit unwrapped dual rows. Input executable: scripts/z102_record_all.cpp."""
from fractions import Fraction
from math import gcd
import subprocess
import sys


def split3(k):
    i = 2
    while i*i <= k:
        if k % i == 0:
            if i % 3 != 1:
                return False
            while k % i == 0:
                k //= i
        i += 1
    return k % 3 == 1


def audit(p, exe):
    rows = []
    W = 0
    for line in subprocess.check_output([exe, str(p)]).splitlines():
        x, y, d, n = map(int, line.split())
        w = Fraction(x, n)
        if w <= W:
            continue
        W = w
        assert gcd(x, y) == 1 and x < y and 4*d*x*y-p*(x+y) == n
        assert pow(x*y, (p-1)//2, p) == p-1 and d < p
        # Instead of computing unwrapped digits first, lift the inverse itself.
        A, B = pow(4*x, -1, p), pow(4*y, -1, p)
        A += p*max(0, (d*y-n*A+n*p-1)//(n*p))
        r, s = (4*x*A-1)//p, (4*y*B-1)//p
        h = (x*s+y*r+r*s-1)//(r*s)
        t = 4*h*A*B-p*(A+B)
        H, K = h*r*s-x*s-y*r, d*r*s-A*s-B*r
        a, b = (n*B-d*x)//p, (n*A-d*y)//p
        assert n*B == d*x+a*p and n*A == d*y+b*p
        assert 0 <= a < n and 0 <= b < n and h % p and t > 0
        T = 4*h*K-2-4*(a+b)
        D = (n*t-d*h)//p
        assert 4*K*H == r*r+T*r*s+s*s and n*t-d*h == p*D
        paid = d % n == 0
        if paid:
            assert (r, h, t, K, H, D) == (s, n, d, 0, 0, 0)
        else:
            assert min(a, b, H, K, D) > 0 and h <= (n+2)//3
            assert 4*x*y*D >= n*p*H and min(A, B) < n*t
        rows.append((y, w, paid, max(A, B), Fraction(min(A, B), t), T, n, d))
    overlap = []
    for i, (_, _, _, Y, w2, _, _, _) in enumerate(rows, 1):
        if max(z[1] for z in rows if z[0] <= Y) == w2:
            overlap.append(i)
    paid = [i for i, z in enumerate(rows, 1) if z[2]]
    both = split3((p+3)//4) and split3((3*p+1)//4)
    print(p, 'split3', both, 'fresh', len(rows), 'paid', paid, 'overlap', overlap)
    print('trace:', ' '.join('P' if z[2] else str(z[5]) for z in rows))
    if p == 28743961:
        print('charges before first payment:', [z[6] for z in rows[:paid[0]-1]])


if __name__ == '__main__':
    for prime in (1129, 1801, 2521, 3361, 9601, 29761, 51769, 67369, 695689, 28743961):
        audit(prime, sys.argv[1])
