"""Exact small certificates for notes/z126/CONTROL.md. Digits are doubled powers."""

from itertools import product
from math import gcd, isqrt

import z123_verify as verify


def matrix(word):
    a, b, c, d = 1, 0, 0, 1
    for i, t in enumerate(word):
        assert t >= 2 and t % 2 == 0
        if i % 2:
            b -= t * a
            d -= t * c
        else:
            a += t * b
            c += t * d
    return a, b, c, d


def continuants(word):
    prev, now = 0, 1
    yield now
    for t in word:
        prev, now = now, t * now - prev
        yield now


def labels(n, f, g):
    def col(word):
        return list(zip(continuants(word), [0, *continuants(word[1:])]))
    return [[a * b - n * c * d for b, d in col(g)] for a, c in col(f)]


def turn_gcd(n, word):
    q = list(continuants(word[:-1]))
    return [gcd(n, b-a) for a, b in zip(q, q[1:])]


def check(n, f, g, degree, unit, clean, simple=False):
    assert len(f) % 2 == len(g) % 2 == 1 and len(f) + len(g) == 4*degree + 2
    a, b, c, d = matrix(f)
    assert matrix(g) == (d, c//n, n*b, a) and c % n == 0
    E = labels(n, f[:-1], g[:-1])
    assert E[-1][-1] == 1 and min(map(min, E)) > 0
    assert all(gcd(n, k) == 1 for row in E for k in row) == unit
    t = turn_gcd(n, f) + turn_gcd(n, g)
    assert (unit and max(t) == 1) == clean
    if simple:
        # No A-letter at which a nonterminal first return could end.
        for word in f, g:
            c, d = 0, 1
            for i, t0 in enumerate(word):
                if i % 2:
                    d -= t0 * c
                else:
                    for pos in range(2, t0+1, 2):
                        c += 2*d
                        assert (c % n == 0) == (i == len(word)-1 and pos == t0)
        for u, v in ((f, g), (g, f)):
            assert gcd(*(a//2 for a in u[::2]+v[1::2])) == 1
    return t


def one(n):
    """All (a,b,c,D), a<=b, n=4Dab-(a+b)/c; check all ordered coprime splits."""
    out = []
    for M in range(n//4+1, (n+1)//3+1):
        e = 4*M - n
        for a in range(1, isqrt(M)+1):
            if M % a:
                continue
            for b in range(a, M//a+1):
                if M % (a*b) or (a+b) % e:
                    continue
                c = (a+b)//e
                D = M//(a*b)
                out.append((a, b, c, D, e))
                for k in range(1, D+1):
                    m, mod = divmod(D, k)
                    if mod or gcd(k, m) > 1:
                        continue
                    f, g = (2*k*b, 2*c*m, 2*k*a), (2*m*a, 2*c*k, 2*m*b)
                    check(n, f, g, 1, False, False)
                    assert gcd(M, n) == gcd(e, n) > 1
    return out


def exit_layers(n):
    """Upper sets of consecutive labels. Reject only differences vanishing mod 3."""
    R = isqrt(n-1)
    edges = {(1, b) for b in range(2, R+2, 2) if gcd(n, b) == 1 and (b-1) % 3}
    for i in range(1, 8):
        print('  depth', i, sorted(edges))
        assert all(b != 1 for a, b in edges)
        if not edges:
            return
        edges = {(b, c) for a, b in edges for c in range(max(1, b-R), b+R+1)
                 if (c-b) % 2 and (c-b) % 3 and gcd(n, c) == 1 and
                 ((a+c) % (2*b) == 0 or (a*c+n) % (b if b % 2 else 2*b) == 0)}
    raise AssertionError('no extinction certificate')


def extension(p, f, g):
    """Prime rule of §3. Only called on modest controls, not on huge generic words."""
    forced = []
    while True:
        E = labels(p, f, g)
        d = E[-1][-1]
        if d <= 0 or d % p == 0:
            return False, forced
        x = E[-2][-1] if f else p * list(continuants(g[1:]))[-1] if g else 0
        y = E[-1][-2] if g else p * list(continuants(f[1:]))[-1] if f else 0
        r, s = (d-x) % (2*d), (d-y) % (2*d)
        if min(r*s, (2*d-r)*(2*d-s)) < p:
            return True, forced
        if r > d > s:
            e = r-d
            digit = (e+x)//d
            f += (digit,)
            forced.append(('f', digit, e))
        elif s > d > r:
            e = s-d
            digit = (e+y)//d
            g += (digit,)
            forced.append(('g', digit, e))
        else:
            return False, forced
        assert 0 < e < d and digit >= 2 and digit % 2 == 0


def physical(out, f, g):
    """Independent cross-check: match complete runs, including their next switch."""
    def letters(word):
        return tuple(i % 2 for i, t in enumerate(word) for _ in range(t//2)) + (len(word) % 2,)
    goal = letters(f), letters(g)
    end = tuple(map(len, goal))
    q = [(0, (0, 0))]
    seen = set(q)
    for cell, pos in q:
        if pos == end:
            return True
        for k in range(4):
            target = out[4*cell+k]
            if target < 0:
                continue
            side = k//2
            if pos[side] == end[side]:
                nxt = pos
            elif goal[side][pos[side]] == k % 2:
                nxt = (pos[0]+1-side, pos[1]+side)
            else:
                continue
            if (target, nxt) not in seen:
                seen.add((target, nxt))
                q.append((target, nxt))
    return False


def review_control():
    """Opus A's 3537 example. Test local arithmetic, not prime-level geometry."""
    n = 3537
    f = (2, 4, 4, 4, 28, 58, 4, 94, 2)
    g = (2042, 142, 4, 58, 1778)
    check(n, f, g, 3, True, True, simple=True)
    ones = one(n)
    print(n, 'nonunit ones', ones, 'ordered count', sum(
        (1 + (a != b)) * sum(gcd(k, D//k) == 1 for k in range(1, D+1) if D % k == 0)
        for a, b, _, D, _ in ones))
    E = labels(n, f[:-1], g[:-1])
    assert all(gcd(n, E[i][j]-E[a][b]) == 1
               for i, j in product(range(len(f)), range(len(g)))
               for a, b in ((i-1, j), (i, j-1)) if min(a, b) >= 0)
    levels = [[] for _ in range(13)]
    widths = []
    for i, j in product(range(len(f)), range(len(g))):
        d = E[i][j]
        ok, forced = extension(n, f[:i], g[:j])
        assert ok
        for side, word, where in (('f', f, i), ('g', g, j)):
            need = tuple(t for a, t, _ in forced if a == side)
            assert where + len(need) < len(word) and need == word[where:where+len(need)]
        x = E[i-1][j] if i else n*list(continuants(g[1:j]))[-1] if j else 0
        y = E[i][j-1] if j else n*list(continuants(f[1:i]))[-1] if i else 0
        r, s = (d-x) % (2*d), (d-y) % (2*d)
        levels[i+j].append((d, i, j, min(r*s, (2*d-r)*(2*d-s))))
        for centered in (False, True):
            u, v = (d-x % (2*d), d-y % (2*d)) if centered else (d-x, d-y)
            lam, rem = divmod(n-u*v, d)
            assert rem == 0
            if centered and d > 1:
                widths.append(lam)
                assert lam > 0 and (i+j+2)*lam + u+v > isqrt(4*n)
            if lam > 0:
                assert (14-i-j)*lam - u-v > isqrt(4*n)
    path = list(map(min, levels))
    for row, (d, i, j, mu) in zip(levels, path):
        assert sum(a == d for a, *_ in row) == 1 and mu < n
    for (a, i, j, _), (b, k, l, _) in zip(path, path[1:]):
        assert k >= i and l >= j and (a-b)**2 < n
    print('  minimum labels', [d for d, *_ in path], 'minimum centered width', min(widths))


def main():
    review_control()
    for n, f, g in (
        (141, (16, 2, 46), (10,)+(2,)*9+(4,)),
        (561, (4,)+(2,)*5+(178,), (178,)+(2,)*5+(4,)),
        (4545, (2, 6, 14, 2, 2, 20, 2482), (2482, 20, 2, 2, 14, 6, 2)),
    ):
        print(n, 'all ones', one(n))
        print('  turn gcds', check(n, f, g, 3, True, False, simple=True))
        exit_layers(n)
    check(4545, (2, 6, 4132), (2480,)+(2,)*10, 3, False, False)
    check(4545, (302, 4, 2606), (16,)+(2,)*15+(12, 4, 2), 5, True, False)
    check(129, (2, 10, 68), (68, 10, 2), 1, True, True)
    for p, f, g in ((3361, (58, 580, 2), (58, 20, 1682)),
                    (269, (36, 8, 2), (8, 2, 144)),
                    (37, (6,)+(2,)*5+(8,), (8,)+(2,)*5+(6,))):
        check(p, f, g, (len(f)+len(g)-2)//4, True, True)
        E = labels(p, f[:-1], g[:-1])
        for i in range(len(f)):
            for j in range(len(g)):
                d = E[i][j]
                if d > 1:
                    x = E[i-1][j] if i else p*list(continuants(g[1:j]))[-1]
                    y = E[i][j-1] if j else p*list(continuants(f[1:i]))[-1]
                    u, v = d - x % (2*d), d - y % (2*d)
                    lam, rem = divmod(p-u*v, d)
                    assert rem == 0 and lam > 0 and lam % 2 == 0
                    assert min((i+j+2)*lam + u+v, (len(f)+len(g)-i-j)*lam - u-v) > isqrt(4*p)
                ok, steps = extension(p, f[:i], g[:j])
                assert ok
                assert tuple(t for a, t, _ in steps if a == 'f') == f[i:i+sum(a == 'f' for a, _, _ in steps)]
                assert tuple(t for a, t, _ in steps if a == 'g') == g[j:j+sum(a == 'g' for a, _, _ in steps)]
        print(p, 'first f digit', f[0], extension(p, f[:1], ()))
    assert extension(37, (24,), ()) == (False, [('g', 2, 11)])
    for p in (5, 13, 17, 29, 37, 41, 53, 61):
        out = verify.graph(p)[1]
        words = {(2*u,) for u in range(1, (p+3)//2)}
        for i in range(4):
            words.update(product((2, 4, 6), repeat=i))
        yes = 0
        for f, g in product(words, repeat=2):
            ok, _ = extension(p, f, g)
            assert ok == physical(out, f, g)
            yes += ok
        print('extensions', p, yes, 'of', len(words)**2)
    print('ok')


if __name__ == '__main__':
    main()
