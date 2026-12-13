"""One-input signed cyclotomic unit test; no floating-point endpoints."""
from collections import Counter
from math import gcd
from pathlib import Path
from sympy import divisors, factorint, primerange, primitive_root


def negative(a, t):
    return pow(a, t // 2, t) == t - 1


def turn_count(signs, stride):
    m = len(signs)
    last = 1
    cost = 0
    for j in range(1, (m+1)//2):
        s = signs[(j*stride)%m]
        if s:
            cost += s != last
            last = s
    return cost


def check(p, t):
    # t prime 3 mod 4, (p/t)=-1. D is an arbitrary subbudget.
    X = (p+t)//4
    m = t//2
    g = int(primitive_root(t))
    logs = {pow(g, j, t): j % m for j in range(2*m)}
    hits = []
    for D in divisors(X):
        if not negative(D,t):
            continue
        atoms = [(logs[q % t],e) for q,e in factorint(D).items()]
        # Sine numerator vanishes iff (e+1)*a*j=0 mod m, except at identity.
        signs = [1] + [0]*(m-1)
        for j in range(1, (m+1)//2):
            parity = 0
            for a,e in atoms:
                c = (2*j*a) % (2*m)
                if c % m == 0:
                    continue
                if c*(e+1) % m == 0:
                    break
                parity ^= int(c > m) ^ ((c*(e+1)//m) % 2)
            else:
                signs[j] = signs[-j] = (-1)**parity
        psd = -1 not in signs
        cert = None
        if not psd:
            for r,e in factorint(X//D).items():
                k = 2 if negative(r,t) else 1
                a = k*logs[r%t]
                if e >= k and gcd(a,m) == 1:
                    c = turn_count(signs, pow(a,-1,m))
                    if k*c <= e:
                        cert = (r,k,c)
                        u0 = None
                        for i in range(-c,c+1):
                            for u in divisors(D):
                                v = D//u
                                s, w = u*r**max(0,k*i), v*r**max(0,-k*i)
                                if (s+w)%t == 0:
                                    u0 = (s,w)
                                    assert X%(s*w) == 0
                                    break
                            if u0: break
                        assert u0
                        cert += (u0,)
                        break
        pairs = [(d,D//d) for d in divisors(D) if d*d < D and (d+D//d)%t == 0]
        assert pairs or not psd
        if pairs or cert:
            u,v = pairs[0] if pairs else cert[-1]
            h = X//(u*v)
            c = (u+v)//t
            y,z = p*h*c*u,p*h*c*v
            assert 4*X*y*z == p*(y*z+X*(y+z))
            hits.append((D,psd,len(pairs),(u,v),cert))
    return hits


def probe(p, bound):
    first = {}
    for t in primerange(3, min(bound+1,p)):
        if t % 4 != 3 or not negative(p,t):
            continue
        for D, psd, n, pair, cert in check(p,t):
            for k, ok in [('pair',n),('odd',n%2),('psd',psd),('turn',psd or cert)]:
                if ok:
                    first.setdefault(k,(t,D,pair,cert))
        if 'psd' in first and 'odd' in first:
            break
    return first


def panel(file):
    return [int(s.split()[0]) for s in (Path('data/z58/screens')/file).read_text().splitlines() if s and not s.startswith('#')]


if __name__ == '__main__':
    for p in (3361, 2521, 409, 577, 8813281, 3153419441929):
        print(p,probe(p, min(999,p-1)))
    for name in ('star_prime_zeros.txt','gstar_zeros.txt','r8_zeros_1e10.txt','composite_zeros_le8e6.txt'):
        print(name,Counter(tuple(sorted(probe(p,127))) for p in panel(name)))
    for p in primerange(5,20000):
        if p%24 != 1:
            continue
        a = probe(p,127)
        if 'pair' in a and 'psd' not in a:
            b = probe(p,p-1)
            if 'psd' not in b:
                print('all t',p,b)
                if 'turn' not in b:
                    break
