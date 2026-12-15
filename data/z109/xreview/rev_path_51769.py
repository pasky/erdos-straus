"""Opus independent check of PATH §2 at p=51769: least orbit, ALL n=1 exits k|px+1, k=-p mod 4x at
each cycle vertex (marking those with v|k, i.e. (2)), and all primitive Type I payments with y<=185."""
from math import gcd
p = 51769
leg = lambda x: 1 if pow(x, (p - 1) // 2, p) == 1 else -1
Z = lambda x: next(e for e in range(3, 4 * x, 4) if (p * e + 1) % (4 * x) == 0)
x, orb = 1, []
while x not in orb:
    orb.append(x); x = (-x) % Z(x)
cyc = orb[orb.index(x):]
print('orbit', orb, 'cycle', cyc, 'signs', [leg(cyc[i] * cyc[(i + 1) % 4]) for i in range(4)])
for i, x in enumerate(cyc):
    v = cyc[i - 1]; N = p * x + 1
    ks = [k for k in range(1, N + 1) if N % k == 0 and (k + p) % (4 * x) == 0]
    print('x', x, 'pred', v, 'all n=1 exits k', ks, 'with v|k', [k for k in ks if k % v == 0])
pays = []
for y in range(2, 186):
    for x in range(1, y):
        if gcd(x, y) > 1 or leg(x * y) != -1:
            continue
        for e in range(3, x + y + 1, 4):
            if (x + y) % e == 0 and (p * e + 1) % (4 * x * y) == 0:
                pays.append((x, y, e, (x + y) // e))
print('all primitive Type I payments y<=185 (x,y,e,n):', pays)
