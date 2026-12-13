"""One fixed input: separate valuation products from denominator banks."""
from collections import Counter
from fractions import Fraction
from math import gcd, isqrt, lcm
from sys import argv
from z107_potential_bank import triples
from z107_potential_shift import words


def marked(p):
    out = set()
    for k,i,j in words(p):
        for x,y in ((i,j),(j,i)):
            a,b = k*x-1,k*y-1
            for u,v,w in ((k*x*y,p*k*x,p*k*y),(x*b,p*k*x,p*k*x*b),(p*a*b,y*a,y*a*b)):
                if (u|v|w)%4 == 0:
                    r,s,t = sorted((u//4,v//4,w//4))
                    assert 4*r*s*t == p*(r*s+r*t+s*t)
                    out.add((r,s,t))
    return out


def generators(p,d):
    fs = set()
    for i,z in enumerate(d):
        for f in (Fraction(d[i-1],d[i-2]),Fraction(2*z,p)):
            if f != 1:
                fs.add(max(f,1/f))
    return fs


def menu(fs,h,sign):
    return {f for f in fs if (f.numerator-sign*f.denominator)%h == 0}


def slots(p,r):
    for i,z in enumerate(r):
        f = Fraction(r[i-1],r[i-2])
        h = (Fraction(4,p)-Fraction(1,z)).numerator
        assert h>=3 and (f.numerator+f.denominator)%h == 0
        yield z,h,f


def val(x,q):
    v = 0
    while not x%q:
        x //= q
        v += 1
    return v


def separates(fs,f,p):
    # Any missing prime rules out even the radical of the generated subgroup.
    raw = f.numerator*f.denominator
    cap = lcm(*(x.numerator*x.denominator for x in fs))
    while gcd(raw,cap)>1:
        raw //= gcd(raw,cap)
    if raw != 1:
        return 'support'
    # Membership in a projected span is necessary even for unbounded exponents.
    primes = (2,3,5,7,11,13,17,19,23,29,31,37,43,47,79,137,607,6067,p)
    assert all(not any(q%j==0 for j in range(2,isqrt(q)+1)) for q in primes)
    def projection(x):
        return tuple(val(x.numerator,q)-val(x.denominator,q) for q in primes)
    cols = list(map(projection,fs))
    target = projection(f)
    for ell in (2,3,5):
        pivots = {}
        for row in cols+[target]:
            v = [a%ell for a in row]
            for i in range(len(v)):
                b = v[i]
                if not b:
                    continue
                if i not in pivots:
                    pivots[i] = [(a*pow(b,-1,ell))%ell for a in v]
                    break
                v = [(x-b*y)%ell for x,y in zip(v,pivots[i])]
            if row is target and any(v):
                return f'mod {ell}'
    return None


def pressure(binary):
    p = 21841
    rows = triples(p,binary)
    ds = [r for r in rows if sum(r)%2]
    fs = [generators(p,d) for d in ds]
    ts = {tuple(x//2 for x in r) for r in rows if not sum(r)%2}
    old = marked(p)
    assert old <= ts
    bank = lcm(*(x for r in ds for x in r))
    new = ts-old
    print('donors',len(ds),'targets',len(ts),'marked',len(old),'extra',len(new))
    counts = Counter()
    for r in sorted(new):
        for z,h,f in slots(p,r):
            for gs in fs:
                neg = menu(gs,h,-1)
                if not neg:
                    counts['no minus'] += 1
                    continue
                sep = separates(neg | menu(gs,h,1),f,p)
                assert sep,(r,z,h,f,gs)
                counts[sep] += 1
    print('one signed donor',sorted(counts.items()))
    assert sum(counts.values()) == 3*len(ds)*len(new)

    r = (5480,1515220,13237568008)
    assert r in new and bank%lcm(*r) != 0
    print('missing from bank',lcm(*r)//gcd(bank,lcm(*r)))
    raw = Counter(separates(gs,f,p) for _,_,f in slots(p,r) for gs in fs)
    assert None not in raw
    print('one unrestricted donor for this target',sorted(raw.items()))
    a,b = (10989,1751904,4247230214304),(15808,35321,49372541504)
    for d in (a,b):
        assert d in ds
        sep = Counter(separates(generators(p,d),f,p) for t in ts for _,_,f in slots(p,t))
        assert None not in sep
        print('one unrestricted donor',d,'all targets',sorted(sep.items()))
    z,h,f = list(slots(p,r))[-1]
    x,y = Fraction(a[2],a[0]),Fraction(b[2],b[1])
    assert x in menu(generators(p,a),h,-1) and y in menu(generators(p,b),h,1)
    assert x/y == f and f == Fraction(553,2)
    print('two donors at',z,h,x,y,f)

    r = (6688,29744,24686270752)
    d = (15808,35321,49372541504)
    assert r in new and d in ds and lcm(*d)%lcm(*r)==0
    all_gs = set.union(*fs)
    for z,h,f in slots(p,r):
        neg,pos = menu(all_gs,h,-1),menu(all_gs,h,1)
        print('reverse',z,h,f,'minus',*(str(x) for x in sorted(neg)),
              'plus',*(str(x) for x in sorted(pos)))
        assert not neg or separates(neg|pos,f,p)


if __name__ == '__main__':
    pressure(argv[1])
