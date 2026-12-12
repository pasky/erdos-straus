"""Finite diagnostics only for z86 WILD. Run in the repo root, no dependencies."""
from collections import Counter
from math import gcd, isqrt
from pathlib import Path


def screen(name):
    with (Path('data/z58/screens') / (name + '.txt')).open() as source:
        return [int(line.split()[0]) for line in source if line.strip() and not line.startswith('#')]


def jac(a, n):
    assert n > 0 and n % 2
    sign = 1
    a %= n
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                sign = -sign
        if a % 4 == n % 4 == 3:
            sign = -sign
        a, n = n % a, a
    return sign if n == 1 else 0


def hj(n, d):
    out = []
    while d:
        assert 0 < d < n
        b = (n+d-1)//d
        out.append(b)
        n, d = d, b*d-n
    assert n == 1
    return out


def frac(word):
    n, d = 1, 0
    for b in reversed(word):
        n, d = b*n-d, n
    return n, d


def complete(p, k):
    # p prime, gcd(p,k)=1; residual k/(p*x). Test all divisors of p*x.
    assert (p+k) % 4 == 0 and gcd(p, k) == 1
    x = (p+k)//4
    d = {i for i in range(1, isqrt(x)+1) if x%i == 0}
    d |= {x//i for i in d}
    s = {i*j % k for i in d for j in (1, p)}
    return any(-a % k in s for a in s)


def cuts(p, cap=64, detail=False):
    limit = max(z for z in range(1, cap+1) if z**3 < p)
    signs = {z: jac(z, p) for z in range(1, limit+1)}
    count = Counter()
    gaps = set()
    for x in range(2, limit+1):
        if signs[x] != -1:
            continue
        for y in range(2, limit+1):
            if signs[y] != 1 or gcd(x, y) != 1:
                continue
            s, t = -p*pow(y, -1, x) % x, -p*pow(x, -1, y) % y
            k = s*y+t*x
            b, rem = divmod(p+k, x*y)
            assert not rem and b > limit
            left, right = hj(x, s), hj(y, t)
            assert frac(left[::-1]) == (x, pow(s, -1, x))
            word = left[::-1]+[b]+right
            n, a = frac(word)
            assert n == p and (x*a-y) % p == 0 and jac(a, p) == -1
            assert hj(p, a) == word
            count['glue'] += 1
            if len(word) == 3:
                count['three'] += 1
            if b % (s*t) == 0 and b//(s*t) >= 2:
                n, a = frac([x*t, b//(s*t), y*s])
                assert n == p
                if gcd(s*t, p) == 1:
                    assert jac(a, p) == -jac(s*t, p)
                count['contracts'] += 1
                count['neg-contracts'] += jac(a, p) == -1
            if (p+k) % 4 == 0:
                gaps.add(k)
    if detail:
        exits = [k for k in sorted(gaps) if complete(p, k)]
        print('cuts', p, limit, dict(count), 'gaps', sorted(gaps) if len(gaps) < 20 else len(gaps), 'exit', exits)
    return count


def carries(p, fs):
    out = []
    for f in fs:
        assert jac(f, p) == -1 and 1 < f < p
        a, b = -p % f, pow(-p, -1, f)
        h = a*b//f
        m = (p+a)//f
        if h and not m % h and jac(h, p) == 1:
            assert (m//h)*(a*b-1)-a == p
            assert jac(a*b-1, p) == -1
        out.append((f, a, b, h, m % h if h else m))
    print('carries', p, out)


if __name__ == '__main__':
    for ps in ([m*m for m in range(3, 104, 2)], [11, 17, 131, 241],
               *map(screen, ('r8_zeros_1e10', 'composite_zeros_le8e6', 'star_prime_zeros', 'gstar_zeros'))):
        results = [cuts(p) for p in ps]
        print('panel', ps[0], len(ps), 'inputs with a glue', sum(c['glue'] > 0 for c in results),
              'totals', dict(sum(results, Counter())))
    for p, fs in [(3361, (11, 17)), (3153419441929, (41, 53)), (229849, (23, 31)),
                  (322030801, (17, 67))]:
        carries(p, fs)
    for p in (3361, 229849, 322030801, 8089, 260089):
        cuts(p, detail=True)
