"""Fixed controls only. All spectral upper bounds rounded out over Q. Run from repo root."""
from fractions import Fraction as F
from functools import cache
from math import factorial, gcd, prod
from pathlib import Path


@cache
def factors(n):
    out = []
    d = 2
    while d*d <= n:
        while n % d == 0:
            out.append(d)
            n //= d
        d += 1 if d == 2 else 2
    if n > 1:
        out.append(n)
    return tuple(out)


@cache
def logs(t):
    assert factors(t) == (t,) and t % 4 == 3
    for a in range(2, t):
        table = {pow(a, i, t): i for i in range(t-1)}
        if len(table) == t-1:
            return table
    raise AssertionError(t)


SCALE = 10**8


@cache
def upper(h, a):
    # cos(pi*a/h), 0<=a<=h. Taylor remainder after term of degree 20.
    x = F(314159265*a, 10**8*h)
    y = sum((-1)**i * x**(2*i) / factorial(2*i) for i in range(11))
    return -((-y*SCALE)//1)


def cosine(h, a):
    a %= 2*h
    return upper(h, min(a, 2*h-a))


def enclosure(h, a, lo, hi):
    assert lo*SCALE < -1000*cosine(h, h-a) <= 1000*cosine(h, a) < hi*SCALE


def projected(h, axes):
    A = {0}
    for a in axes:
        A |= {(x+a) % h for x in A}
    return A


def row(t, primes):
    h = t//2
    axes = [logs(t)[q % t] for q in primes]
    A = projected(h, axes)
    D = len(A)
    P, H, C = [], [], []
    for i, a in enumerate(axes):
        P.append(len(projected(h, axes[:i]+axes[i+1:])))
        H.append(sum((x+a) % h in A for x in A))
        C.append([cosine(h, j*a) for j in range(1, h+1, 2)])
    return D, P, H, C


def test(r, weights=None, leak=False):
    D, P, H, C = r
    if weights is None:
        weights = [1]*len(P)
    rhs = sum(w*(2*p-(h if leak else D)) for w, p, h in zip(weights, P, H))
    lhs = max(sum(w*x for w, x in zip(weights, z)) for z in zip(*C))
    return D*lhs < SCALE*rhs


def examples():
    p = 3466849
    assert factors(p) == (p,)
    r = row(43, factors((p+43)//4))
    assert r[:2] == (14, [11,11,11,10,10]) and test(r)
    print('z99', p, r[:3])
    assert (73+3)//4 == 19 and 19 % 3 == 1 and not test(row(3, (19,)), leak=True)
    assert (73+27)//4 == 25 and pow(5,9,27)==26 and pow(5,6,27)==19
    assert len({min(q,27-q) for q in (1,5,25)}) == 3
    x = F(314159,900000)
    assert 1-x*x/2+x**4/24 < F(94,100)
    assert all((j+k)%9 for j in range(-2,3) for k in (-3,3))
    assert factors(8089) == (8089,) and 8089 % 840 == 529
    assert (8089+59)//4 == 3*7*97
    assert pow(3, 29, 59) == 1 and pow(3, 5, 59) == 7 and (pow(3, 6, 59)+97) % 59 == 0
    r = row(59, (3,7,97))
    assert r[:3] == (7,[4]*3,[4]*3) and not test(r) and test(r, leak=True)
    print('isolated', 8089, r[:3])
    # An unselected full window from the restricted zeros. Original singletons
    # pass one measure; leakage rejects even with equal weights.
    ps = factors((102001+31)//4)
    D, P, H, C = r = row(31, ps)
    assert ps == (2,2,7,911) and (D,P,H)==(10,[7,7,6,6],[7,7,9,8])
    assert test(r, leak=True) and max(map(sum,zip(*C)))*1000 < 2001*SCALE
    for q,p in zip(ps,P):
        a = logs(31)[q%31]
        lower = -13*cosine(15,15-11*a)-7*cosine(15,15-15*a)
        assert D*lower > 20*SCALE*(2*p-D)
    print('singleton gap',102001,ps,r[:3])
    # Lucas certificate, with trial division on the prime factors of p-1.
    p = 246920025707710446841
    qs = [2,2,2,3,5,7,287867,533641,1913533]
    assert prod(qs) == p-1 and all(factors(q)==(q,) for q in qs)
    assert pow(11,p-1,p)==1 and all(gcd(pow(11,(p-1)//q,p)-1,p)==1 for q in qs)
    assert p % 1680 == 841 and (p+127) % (4*73**5*193**3)==0 and (23*p+1) % (16*73)==0
    assert pow(73*193,63,127)==126 and 73 % 23 == 4
    assert len({pow(73,i,127) for i in range(63)})==21 and (73**4*193)%127==126
    # Rejected lifts. The second row tests -73 (not +73) modulo 23.
    first = row(127, (73,)*5+(193,)*3)
    second = row(23, (2,2,-73))
    assert first[:2] == (18,[17]*5+[14]*3) and second[:2] == (5,[4,4,3])
    assert test(first,[5,0,0,0,0,1,0,0]) and test(second,[5,0,2])
    assert not test(first) and not test(second)
    for r, weights, bound in [(first,(5,0,0,0,0,1,0,0),4865), (second,(5,0,2),3387)]:
        assert 1000*max(sum(w*x for w,x in zip(weights,z)) for z in zip(*r[-1])) < bound*SCALE
    for h, a, lo, hi in [(21,2,955,956),(21,4,826,827),(21,16,-734,-733),
                         (11,2,841,842),(11,4,415,416),(11,8,-656,-654)]:
        enclosure(h,a,lo,hi)
    print('two rows', p, first[:2], second[:2])


def screen(n):
    # Both numerator-four charts. No sign-table or full residue-support enumeration.
    best = None
    for t in (3,7,11,19,23,31,43,47,59,67):
        if gcd(n,t)>1:
            continue
        for chart, K in [('A',(n+t)//4),('I',(n*t+1)//4)]:
            if K == 1:
                continue
            r = row(t, factors(K))
            if test(r):
                return 'base', chart, t
            if best is None and test(r, leak=True):
                best = 'leak', chart, t
    return best or ('open','-',0)


def controls():
    for path in sorted(Path('data/z58/screens').glob('*.txt')):
        ns = [int(l.split()[0]) for l in path.read_text().splitlines() if l and not l.startswith('#')]
        results = {n: screen(n) for n in ns}
        print(path.name, len(ns), {tag:sum(z[0]==tag for z in results.values()) for tag in ('base','leak','open')})
        if path.name.startswith('star'):
            for n, z in results.items():
                print(n,*z)
    for n in [193,2521,66529,3361,4545,87481,944329,1915201,5410441,3153419441929]:
        print('control', n,*screen(n))
    assert all(screen(m*m)[0]=='open' for m in (3,5,7,9,11,13,29,101,1861))


if __name__ == '__main__':
    examples()
    controls()
