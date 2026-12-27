"""z120 Reciprocity. Exact diagnostic replay, independent of z115/116 engines.

Small classes by literal floors (including the inverse lift); Euclidean shear
checks; selected large labels only; a concrete instance of the decoy grid.
No test here proves an absence or an asymptotic outside its stated range.
"""
import json
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, product
from math import gcd, isqrt, prod
from pathlib import Path


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def direct(p, y):
    # W (5), literal computation; p must be 1 mod 4.
    v = [1 - 2 * (p*i//(2*y) % 2) for i in range(1, 2*y)]
    return (1 + sum(v[::2]) - sum(v[1::2]))//2, -sum(v[:y-1])


def word(p, y):
    # Left-reduce the first column by nearest even Euclidean divisions.
    a, c = p, 2*y
    signs = alpha = 0
    started = False
    while c:
        if abs(a) < abs(c):
            v = (c+a)//(2*a)
            c -= 2*v*a
            alpha += v
            started = True
        else:
            v = (c-a)//(2*c)
            a += 2*v*c
            if not started:
                # No exterior B contribution to Omega.
                continue
        signs += 1 if v > 0 else -1
    assert a == 1 and signs % 2
    H = (1 + signs)//2
    return H, H-alpha


def score(p, y, literal=False):
    x = pow(4*y, -1, p)
    H, j = word(p, y)
    H2, k = word(p, x)
    assert H == H2
    if literal:
        assert direct(p, y) == (H, j)
        assert direct(p, x) == (H2, k)
    h, rem = divmod(4*x*y-1, p)
    assert not rem
    top = j*(h+4*y*k-p+2*y-j)
    if H % 4 == 3 and 2*top >= (y+1)**2:
        assert H == -1 and j > 0
    return H, j, k, x, Fraction(top, (y+1)**2)


def atlas():
    total = wrong = pay = 0
    rivals = []
    for y in range(1, 241):
        for p in range(8*y+1, 8*y+1+(4*y if y % 2 == 0 else 8*y), 8):
            if gcd(p, y) > 1:
                continue
            H, j, k, x, R = score(p, y, literal=True)
            total += 1
            if H % 4 == 3:
                if H != -1 or j <= 0:
                    wrong += 1
                    rivals.append((R, p, y, H, j))
                if 2*R >= 1:
                    pay += 1
    print('unit classes through y=240, nongate negative, pass:', total, wrong, pay)
    print('largest nongate negative R,p,y,H,j:', *max(rivals))
    for p in (9, 25, 49, 121, 625):
        assert not any(word(p, y)[0] % 4 == 3 for y in range(1, p) if gcd(y, p) == 1)
    print('square unit signs 9,25,49,121,625: empty negative')
    assert score(4545, 41)[-1] == 1
    print('4545: peak at 41')


def panel():
    zeros = Path('data/z58/screens/star_prime_zeros.txt').read_text().splitlines()
    stars = [int(s) for s in zeros if s.strip() and not s.startswith('#')]
    for p in [193, 241, 2521, 3361, 66529] + stars:
        assert prime(p) and p % 8 == 1
        for y in range(1, min(p, 650)):
            H, j, k, x, R = score(p, y)
            if H % 4 == 3 and R == 1:
                print('peak p,y,j,k:', p, y, j, k)
                break
        else:
            raise AssertionError(p)
    p = 193
    ans = Fraction()
    for y in range(1, p):
        H, j, k, x, R = score(p, y, literal=True)
        bnum = p*(1-j)-y
        assert 2*bnum == sum((-1)**i*(2*(2*y*i % p)-p) for i in range(1, p))
        assert 2*(H-1) == sum((-1)**(i+(2*y*i % p)) for i in range(1, p))
        if pow(y, p//2, p) == p-1:
            assert H % 4 == 3
            ans += R**2*(2*R-1)
    assert -7 < ans < -6
    print('193 sum R^2(2R-1) lies in (-7,-6)')


def small_decoys():
    # One tail (a,b)=(1,1), d=35. Use two auxiliary primes 1 mod d.
    d = 35
    others = [x for x in range(d+1, 20*d, d) if prime(x)][:2]
    lead = next(x for x in range(2*d-4, 100*d*d, d*d) if prime(x))
    assert len(others) == 2 and lead > d*d
    Q = lead*prod(others)
    # Explicitly choose a small hard prime, no appeal to unproved distribution.
    n = next(t for t in range(1, 840*11) if (t*Q-d) % 840 == 1 and (t*Q-d) % 11 == 10)
    p = next((n+t*840*11)*Q-d for t in range(300) if prime((n+t*840*11)*Q-d))
    print('decoys p,Q,lambda,other:', p, Q, lead, *others)
    for i in range(3):
        for subset in combinations(others, i):
            y = lead*prod(subset)
            T = (y+4)//d
            H, j, k, x, R = score(p, y)
            S = score(p, x)[-1]
            assert H == -1 and j == T-1 and k > 0 and y == d*T-4
            assert (4*x*y-1)//p == 44*T-5
            assert 0 < 3*R < 1 and 0 < 3*S < 1
            print(' y,R,S:', y, R, S)
    assert score(p, 22)[-1] == 1


def resonances():
    n = 0
    for d, a, b, c in product(range(3, 104, 4), range(1, 10), range(1, 10), range(1, 10)):
        s = (d+1)//4
        for (t,u,v,w), Y in [((a,b,c,d*b), d*b*c-s), ((d*c,b,c,a), d*c*b-s)]:
            p = (4*t*u-1)*(4*v*w-1)-4*t*w
            assert (p+d) % (4*Y) == 0 and (Y+s) % d == 0
            n += 1
    print('resonant identities checked:', n)


def interior():
    # U = B^-1 A^m B^-1 and V = B^(-t) A^k B^-1 A^-1.
    # Unit-pair test; no primality claim on the constructed level p.
    count = 0
    for m in range(1, 8):
        a, b, e = 4*m+1, 4*m+2, 4*m+1
        k = next(k for k in range(2, 2*b+2) if gcd(3*k+1, b) == 1)
        h = 3*k+1
        n = next(3+4*h*t for t in range(1, 100000)
                 if (a*(3+4*h*t)+1) % (4*b) == 0 and prime(3+4*h*t))
        t = (n-3)//(4*h)
        f = 2+2*t*(4*k+1)
        for ll in range(10**6, 10**6+4*b):
            G = h+ll*n
            if G % b:
                continue
            D = 4*b*G
            d = D**3+n
            u = 10**7*D
            p = d*(4*b*u-a)-D
            y = (e*p+d)//(4*b)
            H, j, jx, x, R = score(p, y)
            S = score(p, x)[4]
            assert p % 8 == 1 and H == -1 and min(j, jx) > 0
            assert max(R,S) < Fraction(1,3) and min(R,S) > 0
            for value in (Fraction(4*b*y,p*e), Fraction(2*n*x,p*f),
                          Fraction(4*D*j*jx,p), D*R*e/(4*b), D*S*f/(2*n)):
                assert abs(value-1) < Fraction(1,100)
            count += 1
    print('interior word/ratio checks (not requiring prime level):', count)


def unbalanced():
    # W0 negated exponents 1,1,-1,-1,1. Check the limiting pairs even
    # off the common-pole surface; primality is needed only for q here.
    a, f, g, e = 21, -8, 17, 13
    assert a*e+2*g*f == 1
    for b in (2, 4, 8):
        T = next(t for t in range(500, 5000)
                 if (4*g*t-a+1) % (4*b) == 0 and prime(4*g*t-a))
        q = 4*g*T-a
        u = 20000000
        p = (4*b*u-1)*q-4*b*g
        y = (p+q)//(4*b)
        H, j, k, x, R = score(p, y)
        S = score(p, x)[4]
        z, w, mu = Fraction(1, 4*b), Fraction(e*q+1, 4*g*q), Fraction(1, 4*b*q)
        r0 = mu*((4*k+2)*z+4*z*w-1-mu)/z**2
        s0 = 4*k*mu/w
        assert H == -1 and min(j,k)>0 and max(abs(R-r0),abs(S-s0)) < Fraction(1,10**8)
        assert min(R,S)>0 and 3*max(R,S)<1 and z*r0 != w*s0
        print('unbalanced pin b,q,limiting mixed difference:', b, q, z*r0-w*s0)


def exact_layer():
    # Theorem F control: all subproducts for a four-prime menu. The words
    # check integer levels, not existence or location of the auxiliary primes.
    primes = (5, 7, 11, 13)
    L = 3*prod(primes)**2
    D = 4*L
    residues = [4*(L//t)-1 for t in primes]
    for i in range(len(primes)+1):
        for subset in combinations(residues, i):
            for c in (1, 2, 3):
                modulus = D//c
                target = (-pow(prod(subset), -1, modulus)) % modulus
                assert target >= modulus//prod(primes)-1
    for t in primes:
        w = L//t
        d = D**3+4*w-1
        u, v = 2*D**4, (d+1)//(4*w)
        p = d*(4*t*u-1)-D
        y = (p+d)//(4*t)
        H, j, k, x, R = score(p, y)
        S = score(p, x)[4]
        h = (4*x*y-1)//p
        assert p % 8 == 1 and H == -1 and min(j,k)>0
        assert t == p//(4*y)+1 and w == p//(4*x)+1
        assert (h*w-y, h*t-x) == (u,v) and h == 4*u*v-1
        assert 0 < 3*max(R,S) < 1 and min(R,S) > 0
        assert abs(R*w-1) < Fraction(1,100) and abs(S*t-1) < Fraction(1,100)
    print('K4: 48 reduced-target checks and four exact m=1 words')


@lru_cache(maxsize=8192)
def factors(n):
    out = []
    d = 2
    while d*d <= n:
        k = 0
        while n % d == 0:
            n //= d
            k += 1
        if k:
            out.append((d, k))
        d = 3 if d == 2 else d+2
    if n > 1:
        out.append((n, 1))
    return out


def tau(n):
    return prod(k+1 for d, k in factors(n))


def divisors(n):
    out = [1]
    for d, k in factors(n):
        out = [a*d**i for a in out for i in range(k+1)]
    return out


def all_words(p):
    # Reverse so tu <= vw. Then tu <= sqrt(p/4) by (5).
    H = isqrt(p//4)
    W = set()
    for t in range(1, H+1):
        for u in range(1, H//t+1):
            c = 4*t*u-1
            for w in divisors((p+c)//4):
                v, rem = divmod((p+c)//(4*w)+t, c)
                if rem or t*u > v*w:
                    continue
                assert v and (4*t*u-1)*(4*v*w-1)-4*t*w == p
                W.add((t, u, v, w))
                W.add((w, v, u, t))
    return W


def weighted(p):
    W = all_words(p)
    if p < 12000:
        other = set()
        for y in range(1, p):
            x = pow(4*y, -1, p)
            h = (4*x*y-1)//p
            u, v = -y % h, -x % h
            if 4*u*v-1 == h:
                other.add((p//(4*y)+1, u, v, p//(4*x)+1))
        assert W == other
    a, b = Fraction(), Fraction()
    for t,u,v,w in W:
        y = 4*u*v*w-u-w
        H,j,k,x,R = score(p,y)
        S = score(p,x)[4]
        assert H == -1 and min(R,S)>0 and max(R,S)<=1
        m = max(R,S)
        penalty = (tau(t*w)*tau(p+4*t*w) + tau(u*v)*tau(x*y)
                   + tau(t*u)*tau(w*x) + tau(v*w)*tau(t*y))
        a += (2*m-1)/penalty
        b += m*m*(2*m-1)/penalty
    return len(W), a, b


def pressure():
    P = [193, 241, 2521, 3361, 66529]
    zeros = Path('data/z58/screens/star_prime_zeros.txt').read_text().splitlines()
    P += [int(s) for s in zeros if s.strip() and not s.startswith('#')]
    print('K4 pressure: p, words, floors of 10^9 times sums (r=0,2)')
    for p in P:
        n,a,b = weighted(p)
        print(p, n, int(a*10**9//1), int(b*10**9//1))
    sample = [p for p in range(841, 1000000, 840) if prime(p)]
    rows = [(p, *weighted(p)) for p in sample]
    print('primes 1 mod 840 below 10^6:', len(rows))
    for i, exponent in ((2, 0), (3, 2)):
        row = min(rows, key=lambda x: x[i])
        print('minimum r, p, floor times 10^9:', exponent, row[0], row[i]*10**9//1)


def sieve_primes(top):
    ok = bytearray([1])*(top+1)
    for a in range(2, isqrt(top)+1):
        if ok[a]:
            ok[a*a::a] = bytes((top-a*a)//a+1)
    return [a for a in range(2,top+1) if ok[a]]


def fast_words(p, primes):
    W = set()
    H = isqrt(p//4)
    # z=tu; factor the consecutive values N=(p-1)/4+z in small blocks.
    a = (p-1)//4
    for start in range(1, H+1, 8192):
        length = min(8192,H-start+1)
        n = a+start
        remaining = list(range(n,n+length))
        div = [[1] for _ in range(length)]
        for l in primes:
            if l*l >= n+length:
                break
            for i in range(-n%l, length,l):
                d = div[i]
                old = len(d)
                while remaining[i]%l == 0:
                    remaining[i] //= l
                    d.extend([l*k for k in d[-old:]])
        for i,d in enumerate(div):
            z = start+i
            c = 4*z-1
            if remaining[i] > 1:
                d.extend([remaining[i]*k for k in d])
            for x in d:
                t = -x%c
                if not (0 < t <= z) or z%t:
                    continue
                u, v, w = z//t, (x+t)//c, (a+z)//x
                assert (4*t*u-1)*(4*v*w-1)-4*t*w == p
                W.add((t,u,v,w))
                W.add((w,v,u,t))
    return W


def term(p, word, primes):
    t,u,v,w = word
    x = 4*t*u*v-t-v
    y = 4*u*v*w-u-w
    assert p == (4*t*u-1)*(4*v*w-1)-4*t*w
    R = 1-Fraction(16*v*v*u*w*(u-1)*(w-1), (y+1)**2)
    S = 1-Fraction(16*u*u*v*t*(v-1)*(t-1), (x+1)**2)
    m = max(R,S)

    def tv(*items):
        F = {}
        for n in items:
            assert n <= 2*p
            for l in primes:
                if l*l > n:
                    break
                while n%l == 0:
                    n //= l
                    F[l] = F.get(l,0)+1
            if n>1:
                F[n] = F.get(n,0)+1
        return prod(j+1 for j in F.values())
    A = tv(t*w)*tv(p+4*t*w) + tv(u*v)*tv(x,y) + tv(t*u)*tv(w,x) + tv(v*w)*tv(t,y)
    return m, A


def keys(word):
    t,u,v,w = word
    return t*w, u*v, t*u, v*w, Fraction(t,v), Fraction(w,u)


def projective(p, readings):
    # Collapse precisely the simultaneous scaling classes; check the
    # neighbour count by actual set unions, one class at a time.
    cells = {}
    incidence = {}
    for z in readings:
        k = keys(z)
        cells.setdefault(k,set()).add(z)
        for i,key in enumerate(k):
            incidence.setdefault((i,key),set()).add(k)
    result = Fraction()
    for k,W in cells.items():
        a,b,c,d,s,r = k
        assert a*b == c*d and (p-1)//4 == 4*a*b-c-d-a
        G = gcd(a,b,c,d)
        T,V,U,F = s.numerator,s.denominator,r.denominator,r.numerator
        def lift(g):
            return g*T,G//g*U,g*V,G//g*F
        assert W == {lift(g) for g in divisors(G)}
        peak = max(readings[lift(1)],readings[lift(G)])
        assert peak == max(readings[z] for z in W)
        pays = any((p-1)%(4*j) == 0 for j in (T,V,U,F))
        assert pays == any((p-1)%(4*j) == 0 for z in W for j in z)
        if not pays:
            assert peak < Fraction(1,2)
        lines = [incidence[i,key] for i,key in enumerate(k)]
        L = sum(map(len,lines))-5-(c!=d)
        assert L == len(set().union(*lines))
        m = Fraction(1) if pays else peak
        result += m*m*(2*m-1)/L
    return result


def pairtau(b,f):
    exps = Counter(dict(factors(b))) + Counter(dict(factors(f)))
    return prod(a+1 for a in exps.values())


def targeted(p, cross=False):
    pr = sieve_primes(isqrt(2*p)+1)
    assert p%24 == 1 and all(p%q for q in pr)
    W = fast_words(p,pr)
    pos = neg = raw = act4 = act6 = Fraction()
    buckets = Counter((i,k) for word in W for i,k in enumerate(keys(word)))
    count = peaks = 0
    readings = {}
    for word in sorted(W):
        m,A = term(p,word,pr)
        readings[word] = m
        t,u,v,w = word
        c,d = 4*t*u-1,4*v*w-1
        x,y = c*v-t,d*u-w
        assert (v*p+t,u*p+w) == (d*x,c*y)
        assert 0 < m <= 1
        if cross:
            assert m == max(score(p,y)[4],score(p,x)[4])
            assert A == (tau(t*w)*tau(p+4*t*w) + tau(u*v)*pairtau(x,y)
                         + tau(t*u)*pairtau(w,x) + tau(v*w)*pairtau(t,y))
        sizes = [buckets[i,k] for i,k in enumerate(keys(word))]
        assert sum(sizes[:4]) <= A
        num = m*m*(2*m-1)
        act4 += num/sum(sizes[:4])
        act6 += num/sum(sizes)
        raw += (2*m-1)/A
        peaks += (m == 1)
        if 2*m >= 1:
            pos += num/A
            count += 1
        else:
            neg -= num/A
    if cross:
        assert W == all_words(p)
    if p < 100000:
        assert (len(W),raw,pos-neg) == weighted(p)
    return len(W),peaks,count,raw,pos-neg,neg/pos,act4,act6,projective(p,readings)


def pressure2():
    print('Targeted K4: family p residue words peaks passes; floors x10^9:')
    print(' r=0 (19) neg/pos(19) actual4 actual6 projective')
    rows = [pair for path in sorted(Path('data/z52b/pass2/NC0').glob('leastfam_*.json'))
            for pair in json.loads(path.read_text())['top']]
    results = {}

    def check(family,p,cross=False):
        data = targeted(p,cross=cross)
        print(family,p,p%840,*data[:3],*(n*10**9//1 for n in data[3:]))
        results[p] = data

    for residue in (1,121,169,289,361,529):
        high = sorted(((s,p) for p,s in rows if p%840 == residue),reverse=True)[:5]
        assert len(high) == 5
        for i,(_,p) in enumerate(high):
            check('late',p,cross=(i==0))
        # Among the first forty eligible prime levels retain the pin of lowest A.
        first = next(w for w in range(1,211) if (3484*w-219)%840 == residue)
        pins = []
        for w in range(first+210*50,first+210*1500,210):
            p = 3484*w-219
            if w%11 and prime(p):
                m,A = term(p,(5,11,4,w),sieve_primes(isqrt(2*p)+1))
                assert m == Fraction(4621,11881)
                pins.append((A,p))
                if len(pins) == 40:
                    break
        assert len(pins) == 40
        check('pin',min(pins)[1])
    for p in (3361,19441,118801,2031121,8803369,119945383009):
        check('control',p,cross=(p<1000000))
    print('Totals, negatives: raw (19) actual4 actual6 projective:',
          len(results),*(sum(row[i]<0 for row in results.values()) for i in (3,4,6,7,8)))
    print('Largest neg/pos for (19) at:',max(results,key=lambda p:results[p][5]))


def rational_block():
    # Finite check of the cross-shift identity. No total count for this p.
    t,v,lead = 17,11,307
    others = (5237,6733)
    p,n = 326802093697921,332084
    Q = lead*prod(others)
    assert all(map(prime,(t,v,lead,*others,p)))
    assert v*p+t == Q*n and p%840 == 121 and p%v != 1 and p%t == t-1
    assert lead%t == 1 and (lead+1)%(4*v) == 0
    assert all(l%(4*t*v) == 1 for l in others)
    K = []
    print('Rational block, p:',p)
    for e in sorted(divisors(prod(others))):
        d = lead*e
        w = (d+1)//(4*v)
        u = ((Q//d)*n+t+v)//(4*t*v)
        z = (t,u,v,w)
        assert d == 4*v*w-1 and p == (4*t*u-1)*d-4*t*w
        x,y = 4*t*u*v-t-v,d*u-w
        assert x*d == v*p+t and (4*t*u-1)*y == u*p+w
        assert all((p-1)%(4*a) for a in z)
        m = max(score(p,y)[4],score(p,x)[4])
        assert 0 < m < Fraction(1,3)
        K.append(keys(z))
        print(' t,u,v,w, floor 10^9 M:',*z,m*10**9//1)
    distinct = [len(set(col)) for col in zip(*K)]
    assert distinct == [4,4,4,4,1,4]
    print('Distinct shifts in block tw,uv,tu,vw,t/v,w/u:',*distinct)


if __name__ == '__main__':
    atlas()
    panel()
    small_decoys()
    resonances()
    interior()
    unbalanced()
    exact_layer()
    pressure()
    pressure2()
    rational_block()
