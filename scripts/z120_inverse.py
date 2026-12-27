"""One-engine arithmetic checks for z120 INVERSE. Standard library only."""
from cmath import exp
from math import gcd, isqrt, pi, prod, sqrt
from pathlib import Path


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def jacobi(a, n):
    assert n > 0 and n % 2
    sign = 1
    a %= n
    while a:
        while a % 2 == 0:
            sign *= -1 if n % 8 in (3, 5) else 1
            a //= 2
        if a % 4 == n % 4 == 3:
            sign = -sign
        a, n = n % a, a
    return sign if n == 1 else 0


def hardy(p, y):
    # Direct floor sums, only for small tests.
    h = (1 - sum((-1) ** ((i + p * i // (2*y)) % 2)
                 for i in range(1, 2*y))) // 2
    j = -sum((-1) ** ((p*i // (2*y)) % 2) for i in range(1, y))
    return h, j


def score(p, x, y):
    h, j = hardy(p, y)
    if h != -1 or j <= 0:
        return 0
    e, rem = divmod(4*y*(x+p*hardy(p, x)[1])-p*p-1, p)
    assert not rem
    top = j*(e+2*y-j)
    return 2 if top == (y+1)**2 else int(2*top >= (y+1)**2)


def exits(p, x, y, check=False):
    t, w = p//(4*y)+1, p//(4*x)+1
    e, d = 4*t*y-p, 4*w*x-p
    if e >= 2*y or d >= 2*x:
        return 0, False
    typ = int(d*y < 2*p) + 2*int(w == 1 and d*e < 5*p+4*t)
    h = (4*x*y-1)//p
    s, r = w*h-y, t*h-x
    k = (d*e-4*t*w)//p
    assert 4*s*r == k*h+1 and 0 < k < 2*min(s, r) and k % 4 == 1
    assert bool(typ) == (k == 1 and min(s, w) == 1)
    neg = pow(y, (p-1)//2, p) == p-1
    if check:
        assert (1-2*neg) == -jacobi(s, k) == -jacobi(r, k)
    test = neg and (min(d*y, e*x) < 4*p or (min(w, t) <= 3 and d*e < 5*p+4*t*w))
    assert test == (k == 1 and min(t, s, r, w) <= 3)
    if test and p % 24 == 1:
        assert (t*s % w == 0 or w*r % t == 0 or w*(t+r) % s == 0 or t*(s+w) % r == 0)
    return typ, test


def hj_length(p, a):
    length = 0
    while a:
        p, a = a, (-p) % a
        length += 1
    return length


def phase_checks():
    # Floating checks only of the finite transforms; no asymptotic inference.
    err = 0.0
    for p in (17, 41, 73):
        roots = [[] for _ in range(p)]
        phases = [exp(2j*pi*z/p) for z in range(p)]
        for z in range(p):
            roots[z*z % p].append(z)
        terms = [(x, pow(4*x, -1, p), jacobi(x, p)) for x in range(1, p)]
        for n in range(1, p):
            for m in range(p):
                lhs = sum(sign*phases[(m*x+n*y) % p] for x, y, sign in terms)
                rhs = sqrt(p)*jacobi(n, p)*sum(phases[z] for z in roots[m*n % p])
                err = max(err, abs(lhs-rhs))
    for t in range(1, 41):
        for r in range(1, 40):
            a = sum(exp(-2j*pi*(r*b*b % (4*t))/(4*t)) for b in range(4*t))/(4*sqrt(t))
            b = (1-1j)*sum(exp(2j*pi*(t*z*z % r)/r) for z in range(r))/(2*sqrt(r))
            err = max(err, abs(a-b))
    assert err < 1e-10
    print('finite phase checks: max error < 1e-10')


def root_checks():
    # Direct small-modulus checks of (27), including h=0 and the axes.
    err = 0.0
    for p in (17, 41, 73):
        E = [exp(2j*pi*z/p) for z in range(p)]
        F = [(z*z+z) % 7 - 2 for z in range(p)]
        G = [(z**3-3*z+2) % 11 - 5 for z in range(p)]
        fh, gh = [[sum(a*E[(-m*x) % p] for x, a in enumerate(f))/p
                   for m in range(p)] for f in (F, G)]
        terms = [(jacobi(x, p), F[x], pow(4*x, -1, p)) for x in range(1, p)]
        B = [-sqrt(p)*sum(jacobi(n, p)*fh[z*z*pow(n, -1, p) % p]*gh[n]
                          for n in range(1, p)) for z in range(p)]
        B[0] -= gh[0]*sum(sign*f for sign, f, _ in terms)
        for h in range(p):
            direct = -sum(sign*f*G[h*h*y % p] for sign, f, y in terms)
            transformed = sum(b*E[h*z % p] for z, b in enumerate(B))
            if not h:  # Unlike the test in the note, this arbitrary F has F(0) != 0.
                transformed += sqrt(p)*F[0]*sum(jacobi(n, p)*gh[n] for n in range(1, p))
            err = max(err, abs(transformed-direct))
    assert err < 1e-10
    # Integer test of the lifted root expansions without Fourier evaluation.
    p = 8813281
    count = hits = resonant = projected = repeated = 0
    for t in range(1, 21):
        for d in range(4*t-1, 1000, 4*t):
            div = [k for k in range(1, d+1) if d % k == 0]
            primes = [k for k in div if prime(k)]
            mu = {k: 0 if any(k % (l*l) == 0 for l in primes)
                  else (-1)**sum(k % l == 0 for l in primes) for k in div}
            roots = {z for z in range(d) if (4*t*z*z+p) % d == 0}
            assert len(roots) == sum(mu[k]**2*jacobi(-p*t, k) for k in div)
            for h in range(-10, 11):
                x = (p+d)//4
                y = h*h*pow(4*x, -1, p) % p
                de = d*(4*t*y-p)
                assert (h % d in roots) == (p < 2*de < 6*p)
                if h % d in roots:
                    assert de == p+4*t*h*h and jacobi(x, p) == -1
            total = 0
            linear = {}
            for q in div:
                linear[q] = sum(b*mu[q//b] for b in div if q % b == 0 and (p+4*t) % b == 0)
                coeff = sum(b*mu[q//b]*prod(1+jacobi(-p*t, l) for l in primes if b % l)
                            for b in div if q % b == 0 and (p+4*t) % b == 0)
                assert coeff == sum(sum(b*mu[q//b] for b in div
                                        if q % b == 0 and (r-1) % b == 0) for r in roots)
                total += coeff
                count += 1
            assert total == sum(linear.values()) == d*(1 in roots)
            for l in primes:
                if (p+4*t) % l:
                    continue
                if d % (l*l):
                    # (41) one marked prime at a time; no asymptotic size restriction.
                    assert l*sum(linear[q] for q in div if q % l == 0) == (l-1)*total
                    resonant += 1
                    projected += 1 in roots
                else:
                    repeated += 1
                # The coefficient in (45) also handles prime powers in either input.
                assert sum((l-1 + (q % (l*l) != 0))*linear[q]
                           for q in div if q % l == 0) == (l-1)*total
            hits += 1 in roots
    assert hits and projected and projected < resonant and repeated
    print('root transform max error < 1e-10; divisor projections, hits:', count, hits)
    print('linear resonance projections, positive, extra prime-power tests:', resonant, projected, repeated)


def rectangles():
    # Artificial t,w ranges to put the product- and AP-tests on finite hits.
    J = range(2, 14)
    totals = [0, 0]
    for p in (1134241, 1724209, 1726201, 5212561, 8813281, 6955940568721):
        for D in (64, 128, 256, 512):
            for branch in (0, 1):
                true = anti = atoms = 0
                ws = [w for w in J if w % 2] if not branch else [1]
                for w in ws:
                    for d in (range(4*D, 8*D) if not branch else range(D, 2*D)):
                        if not branch:
                            atoms += d % 4 == 3 and gcd(w, d) == 1 and (p+w+d) % (w*d) == 0
                        else:
                            atoms += sum((d+1) % (4*t) == (p+4*t) % d == 0 for t in J)
                        if (p+d) % (4*w):
                            continue
                        x = (p+d)//(4*w)
                        for sign in (-1, 1):
                            y = sign*pow(4*x, -1, p) % p
                            t = p//(4*y)+1
                            e = 4*t*y-p
                            ok = D < t <= 2*D and 0 < e < 2*y if not branch else t in J and p <= 2*D*e < 3*p
                            if ok:
                                assert jacobi(x, p) == -sign
                                true += sign == 1
                                anti += sign == -1
                assert true == atoms
                totals[0] += true
                totals[1] += anti
    assert min(totals) > 0
    print('rectangle hits, reflected hits (artificial scales):', *totals)


def run():
    rows = peaks = halves = small = 0
    for p in range(17, 601, 8):
        if not prime(p):
            continue
        for y in range(1, p):
            x = pow(4*y, -1, p)
            typ, test = exits(p, x, y, check=True)
            value = score(p, x, y)
            assert bool(typ) == (value == 2)
            assert not value or test
            a, b = 2*x % p, 2*y % p
            if a > 1:
                assert ((-p % a)*b < 2*p) == (hj_length(p, a) <= 3)
            rows += 1
            peaks += value == 2
            halves += value == 1
            small += test
    print('all rows p<=600; peaks, half-only, small-digit', rows, peaks, halves, small)
    for p, x, y in ((1009, 255, 367), (2689, 241, 53)):
        assert prime(p) and (4*x*y-1) % p == 0
        assert exits(p, x, y, check=True) == (0, False)
        assert pow(y, (p-1)//2, p) == p-1 and score(p, x, y) == 0
        t, w = p//(4*y)+1, p//(4*x)+1
        h = (4*x*y-1)//p
        assert w*h-y == 4 and 16*(t*h-x) == 5*h+1
        print('s=4, k=5:', p, x, y, 'Hardy at y', *hardy(p, y))
        if p == 2689:
            for n, level in ((t*y, 4*t*y-p), (w*x, 4*w*x-p), (x*y, h)):
                div = [a for a in range(1, n+1) if n % a == 0]
                assert not any(n % (a*b) == 0 and (a+b) % level == 0 for a in div for b in div)
    star = [int(s) for s in Path('data/z58/screens/star_prime_zeros.txt').read_text().splitlines() if s and not s.startswith('#')]
    print('p, first I/II peak (through y=649)')
    for p in [241, 193, 2521, 66529, 3361] + star:
        assert prime(p) and p % 24 == 1
        found = [None, None]
        for y in range(2, min(650, p)):
            x = pow(4*y, -1, p)
            typ, _ = exits(p, x, y, check=True)
            for i in range(2):
                if typ >> i & 1:
                    assert any((y+1) % a == 0 and ((p*a+1, p+a)[i]) % (4*y) == 0 for a in range(3, y+2, 4))
                    if found[i] is None:
                        found[i] = y
        print(p, *found)
        assert any(found)
    # Composite and square controls directly by the peak divisibilities.
    for p in (9, 25, 49, 121, 625, 105, 4545):
        sol = []
        for y in range(2, p):
            if gcd(p, y) != 1:
                continue
            for a in range(3, y+2, 4):
                if (y+1) % a == 0:
                    if (p*a+1) % (4*y) == 0:
                        sol.append(('I', y))
                    if (p+a) % (4*y) == 0:
                        sol.append(('II', y))
        print('composite', p, sol)
        assert (not sol if p != 4545 else ('I', 41) in sol and all(k == 'I' for k, _ in sol))


if __name__ == '__main__':
    run()
    rectangles()
    phase_checks()
    root_checks()
