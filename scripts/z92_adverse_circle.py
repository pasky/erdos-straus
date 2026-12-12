"""Direct unlabelled Q/4Z sums from one-negative roots. Fixed p=3361 only."""
from math import gcd,lcm
from z92_adverse_fixed import negative, divisors

p = 3361
# Represent a class by d with lift p/d, preferring 1/s = p/(ps) on equality.
def key(d):
    return d*p if (p-1) % (4*d) == 0 else d


S = {key(z//r) for x,y,z in negative(p) for r in divisors(gcd(x,y,z))}
print('roots',len(S),flush=True)
D = sorted(S)
idx = {d:i for i,d in enumerate(D)}
pairs = []
for i in range(15000):
    if i == len(D):
        break
    a = D[i]
    for j in range(i+1):
        b = D[j]
        v = a*b
        h = a+b
        if p*h < 4*v:
            # Exact harmonic sum, or a smaller representative of p/r mod 4.
            if v % h == 0:
                c = key(v//h)
            elif p*p*h < 4*v:
                # A nonliteral sum would have to be p/r mod 4 with r<p/4,
                # hence at least 1/r>4/p, but this sum is smaller.
                continue
            else:
                g = gcd(h*p,v)
                r = v//g
                if 4*r > p or (p - p*h//g) % (4*r):
                    continue
                c = key(r)
        else:
            g = gcd(p*h,v)
            r = v//g
            w = p*h//g % (4*r)
            if w == 1:
                c = p*r
            elif p % (4*r) == w:
                c = r
            else:
                continue
        if c not in idx:
            idx[c] = len(D)
            D.append(c)
        pairs.append((i,j,idx[c]))
    assert len(D)<15000 and len(pairs)<200000
else:
    raise RuntimeError('cutoff')
T = set(range(len(D)))
rounds = 0
while True:
    B = {k for i,j,k in pairs if i in T and j in T}
    if B == T:
        break
    assert B < T
    T = B
    rounds += 1
C = lcm(*(D[i]//gcd(p,D[i]) for i in T))
A = {p*C//D[i] % (4*C) for i in T}
print('generated',len(D),'pairs',len(pairs),'rounds',rounds,'core',len(T),'C',C)
assert C == (p*p-1)//4
assert len(A)==len(T) and A <= {(u+v)%(4*C) for u in A for v in A}
assert not any((-u-v)%(4*C) in A for u in A for v in A)
