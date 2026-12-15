"""Finite diagnostics for z108 DONOR §§3,5. Python stdlib only."""
from collections import Counter, defaultdict
from itertools import combinations
from math import gcd, isqrt, prod
from z108_donor import prime, strip


def divisors(n):
    ds = []
    for i in range(1, isqrt(n) + 1):
        if n % i == 0:
            ds.append(i)
            if i * i != n:
                ds.append(n // i)
    return sorted(ds)


def original(p):
    G = defaultdict(list)
    for m in divisors((p + 1) // 2):
        V = 1 + (p + 1) // (2*m)
        k = 2*m+1
        if V % 4 != 2:
            continue
        for h in divisors(p-V):
            if h % 4 != 3:
                continue
            C = (h + 1) // 4
            for B in divisors(gcd(C, V//2)):
                for b in divisors(V//(2*B)):
                    L, r = divmod(2*m*B+b, k)
                    if not r and (V*L+B) % h == 0:
                        G[m,h,B].append((b,L))
    # With just one label at each (m,h,B), any odd list reduces to this label.
    hits = []
    for (m,h,B), labels in G.items():
        assert len(labels) == 1
        b,L = labels[0]
        if ((h+1)//(4*B)) % L == 0:
            hits.append((m,h,B,b,L))
    return len(G),hits


def donor_rows(p):
    rows = set()
    for x in range(p//2+1, 3*p//2+1):
        n = p*x
        k = 2*x-p
        # All divisors of n^2 from pairs of divisors of x and powers of p.
        ds = divisors(x)
        for a in {i*j*r for i in ds for j in ds for r in (1,p,p*p)}:
            if a > n or (n+a) % k:
                continue
            y = (n+a)//k
            z = (n+n*n//a)//k
            if x <= y and sum(t%2 for t in (x,y,z)) == 1:
                assert 2*x*y*z == p*(x*y+y*z+z*x)
                rows.add((x,y,z))
    return rows


def prices(p, odd):
    rows = donor_rows(p)
    bands = defaultdict(set)
    for row in rows:
        for a,b in list(combinations(row,2)) + [(2*x,p) for x in row]:
            g = gcd(a,b)
            a,b = sorted((a//g,b//g))
            if a == b:
                continue
            for s in (-1,1):
                for h in divisors(b-s*a):
                    if h % 4 != 3 or h % p == 0:
                        continue
                    N = p*((h+1)//4)
                    if not odd or strip(a*b//gcd(N,a*b),2*p) > 1:
                        bands[h].add((a,b,s))
    c = Counter()
    for h,G in sorted(bands.items()):
        if not any(s == -1 for a,b,s in G):
            continue
        c['minus'] += 1
        if not any(a*b % p == 0 for a,b,s in G):
            continue
        c['with-p'] += 1
        C = (h+1)//4
        K = p*C//strip(p*C,prod(a*b for a,b,s in G))
        D = divisors(K)
        goals = {i*j for i in D for j in D if (i*j+K) % h == 0}
        if not goals:
            continue
        c['support'] += 1
        cheap = [(a,b) for a,b,s in G if strip(a*b//gcd(p*C,a*b),2*p) == 1]
        for d in sorted(goals):
            if d >= K:
                continue
            g = gcd(d,K)
            print('support',h,(d//g,K//g),'cheap',sorted(cheap))
    print('odd only',odd,p,'rows',len(rows),'bands',len(bands), sorted(c.items()))


if __name__ == '__main__':
    dist = Counter()
    for p in range(1,200000,24):
        if p%840 in (1,121,169,289,361,529) and prime(p):
            n,hits = original(p)
            dist[n,bool(hits)] += 1
            if hits:
                print(p,hits)
    print('original (#edges, hit)',sorted(dist.items()))
    prices(3361,True)
    prices(3361,False)
