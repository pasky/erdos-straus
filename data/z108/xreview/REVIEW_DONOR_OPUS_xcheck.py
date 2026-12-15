"""Independent reviewer check of z108 DONOR §3 example and adversary (Opus).
Rebuilds rows from printed parameters, checks §1/§2 hypotheses directly, and checks
necessity by exact linear algebra on a coprime base (no factoring of V)."""
import sys, random
from fractions import Fraction as Fr
from math import gcd, isqrt, prod

txt = open(sys.argv[1]).read().split('\n')
g = {l.split()[0]: l.split()[1:] for l in txt if l}
p = int(g['p'][0])
B, k, h, m, V = map(int, g['B'][4:9])
b = [int(x.strip('[],')) for x in g['b']]
L = [int(x.strip('[],')) for x in g['L']]
J, W, H = map(int, g['J'][2:5])
T = int(g['T'][0])

def mr(n):
    if n < 2: return False
    for q in [2,3,5,7,11,13,17,19,23,29,31,37]:
        if n % q == 0: return n == q
    d, s = n - 1, 0
    while d % 2 == 0: d//=2; s+=1
    for a in [random.randrange(2, n-1) for _ in range(40)]:
        x = pow(a, d, n)
        if x in (1, n-1): continue
        for _ in range(s-1):
            x = x*x % n
            if x == n-1: break
        else: return False
    return True

def tdprime(n): return n >= 2 and all(n % d for d in range(2, isqrt(n)+1))
def factor(n):
    f, d = {}, 2
    while d*d <= n:
        while n % d == 0: f[d] = f.get(d,0)+1; n//=d
        d += 1
    if n > 1: f[n] = f.get(n,0)+1
    return f

# primality: MR plus Pocklington/Proth with own exponent
e = ((p-1) & -(p-1)).bit_length()-1
assert mr(p) and pow(11,(p-1)//2,p) == p-1 and (1 << e)**2 > p, e
print('p prime (MR+Proth), 2-adic exp of p-1 =', e, 'p mod 840 =', p % 840, 'digits', len(str(p)))
# §1 setup
assert k == 2*m+1 and p == 2*m*V - k and V == 1 + (p+1)//(2*m) and (p+1) % (2*m) == 0
assert V % 4 == 2 and (p - V) % h == 0 and h % 4 == 3 and tdprime(h)
C = (h+1)//4; assert C % B == 0 and (V//2) % B == 0
S = C//B; a = 2*m*B; U = m*V
r = len(L); assert r % 2 == 1 and len(b) == r
rows = [(U, p*m*(V-1), V*m*(V-1))]
for Li, bi in zip(L, b):
    assert bi % 2 and (V//(2*B)) % bi == 0 and (a+bi) == k*Li and (V*Li + B) % h == 0
    R = V//(2*B*bi)
    rows.append((U, a*p*R*Li, bi*p*R*Li))
for row in rows:
    assert sum(Fr(1,x) for x in row) == Fr(2,p) and sum(x % 2 for x in row) == 1
# labels: L_i = t q_{i-1} q_i
t = 5
q = [1]
for Li in L:
    assert Li % (t*q[-1]) == 0; q.append(Li//(t*q[-1]))
assert q[-1] == 1, q
print('labels', q, 'all prime', all(tdprime(x) for x in q[1:-1]), 'C', C, 'S', S, 't', t)
assert gcd(B,t) == 1 and t > B > 1 and C % (B*t) == 0 and S % t == 0
# §2 private prime hypotheses, by explicit factorization of the small numbers
fm = factor(m); fC = factor(C); fb = [factor(x) for x in b]
print('m =', fm, ' b factorizations =', fb)
bad = set(fm) | set(fC) | {2, p}
qs = set(q[1:-1])
for i, f in enumerate(fb):
    others = [b[j] for j in range(r) if j != i]
    priv = [l for l in f if l not in bad and all(o % l for o in others) and l not in qs and all(x % l for x in q[1:-1])]
    assert priv, i
print('each b has a private prime; e.g.', [[l for l in f if l not in bad and all(b[j] % l for j in range(r) if j != i)][:2] for i, f in enumerate(fb)])
for x in q[1:-1]:
    assert x not in bad and all(y % x for y in q[1:-1] if y != x)
assert [l for l in fm if l not in fC and l not in (2, p)]
assert V % J == 0 and all(x % J for x in [2*m*C, *b, *q[1:-1]]) and J != p and tdprime(J)
assert (V-1) % W == 0 and all(x % W for x in [2*m*C, *b, *q[1:-1]]) and tdprime(W)
assert T*h == p*t + B and T % H == 0 and all(x % H for row in rows for x in row) and (2*p*C) % H
print('hypotheses of §2 hold; output (3):', (p*B*t*(C//(B*t)) == p*C), 'T>1', T > 1)
trip = (p*C, B*(C//(B*t))*T, p*t*(C//(B*t))*T)
assert sum(Fr(1,x) for x in trip) == Fr(4,p)

# ---- necessity by exact linear algebra on a coprime base ----
def coprime_base(nums):
    base = []
    for n in nums:
        stack = [n]
        while stack:
            x = stack.pop()
            if x == 1: continue
            for i, y in enumerate(base):
                d = gcd(x, y)
                if d > 1:
                    base.pop(i)
                    stack += [d, y//d, x//d] if d not in (x, y) or True else []
                    break
            else:
                base.append(x)
    # refine until pairwise coprime (the loop above guarantees it)
    return base
nums = [2, p, 3, 5] + [x for row in rows for x in row]
base = coprime_base(nums)
assert all(gcd(x, y) == 1 for i, x in enumerate(base) for y in base[i+1:])
def vec(fr):
    v = []
    n, d = fr.numerator, fr.denominator
    for be in base:
        c = 0
        while n % be == 0: n //= be; c += 1
        while d % be == 0: d //= be; c -= 1
        v.append(c)
    assert n == 1 and d == 1, 'not in base'
    return v
gens, owner = [], []
for ri, (x, y, z) in enumerate(rows):
    for fr in [Fr(x,y), Fr(x,z), Fr(y,z), Fr(2*x,p), Fr(2*y,p), Fr(2*z,p)]:
        gens.append(vec(fr)); owner.append(ri)
target = vec(Fr(p*t, B))

def solvable(cols, tgt):
    """rational solvability of sum c_j cols_j = tgt"""
    n = len(base)
    M = [[Fr(cols[j][i]) for j in range(len(cols))] + [Fr(tgt[i])] for i in range(n)]
    rk, piv = 0, []
    nc = len(cols)
    for c in range(nc+1):
        pr = next((i for i in range(rk, n) if M[i][c] != 0), None)
        if pr is None: continue
        if c == nc: return False
        M[rk], M[pr] = M[pr], M[rk]
        for i in range(n):
            if i != rk and M[i][c] != 0:
                f = M[i][c]/M[rk][c]
                M[i] = [u - f*w for u, w in zip(M[i], M[rk])]
        rk += 1
    return True
print('base size', len(base), 'generators', len(gens))
assert solvable(gens, target)
for ri in range(len(rows)):
    cols = [v for v, o in zip(gens, owner) if o != ri]
    print(' drop row', ri, '-> pt/B rationally reachable?', solvable(cols, target))
# all values supported on primes of pC: rational image should be the line through pt/B
pC_idx = [i for i, be in enumerate(base) if (p*C) % be == 0]
other = [i for i in range(len(base)) if i not in pC_idx]
# kernel of projection to 'other' coords, then image in pC coords
import itertools
n = len(gens)
Mo = [[Fr(gens[j][i]) for j in range(n)] for i in other]
# nullspace of Mo
rk, pivc, A = 0, [], [row[:] for row in Mo]
for c in range(n):
    pr = next((i for i in range(rk, len(A)) if A[i][c] != 0), None)
    if pr is None: continue
    A[rk], A[pr] = A[pr], A[rk]
    A[rk] = [u/A[rk][c] for u in A[rk]]
    for i in range(len(A)):
        if i != rk and A[i][c] != 0:
            f = A[i][c]; A[i] = [u - f*w for u, w in zip(A[i], A[rk])]
    pivc.append(c); rk += 1
free = [c for c in range(n) if c not in pivc]
img = set()
for fc in free:
    x = [Fr(0)]*n; x[fc] = Fr(1)
    for i, c in enumerate(pivc): x[c] = -A[i][fc]
    im = tuple(sum(x[j]*gens[j][i] for j in range(n)) for i in pC_idx)
    img.add(im)
print('pC base primes', [base[i] for i in pC_idx], 'image vectors of pC-supported subgroup (nonzero):',
      {v for v in img if any(v)})
