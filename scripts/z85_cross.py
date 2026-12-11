"""Replay notes/z85/CROSS.md from the repository root, with assertions enabled."""
import json
from math import gcd, lcm, prod
from pathlib import Path

from z80_proth_check import S, coverage, direct, divs, triple

ROOT = Path('data/z85/cross')


def moving(s, e, masks):
    h = s + 1
    f = 2**h - 1
    assert e > 0 and e % 2 and h % 4
    # r = 2^(1+v2(m)), no need to test any odd part of m/e.
    a = 2 % h
    orbit = set()
    while a not in orbit:
        orbit.add(a)
        a = 2*a % h
    assert set(map(int, masks)) == orbit
    for a in orbit:
        # Compute Phi_{2d}(2^a) by successive exact polynomial quotients
        # evaluated modulo f. All the divisions must be by units.
        phi = {}
        for d in divs(e):
            prev = prod(phi[b] for b in divs(d) if b != d)
            phi[d] = (pow(2, a*d, f) + 1)*pow(prev, -1, f) % f
            assert gcd(phi[d], f) == 1
        b, pos, neg = masks[str(a)]
        assert abs(b) <= s-2 and len(set(pos + neg)) == len(pos + neg)
        D = 2**max(b, 0) * prod(phi[d] for d in pos)
        E = 2**max(-b, 0) * prod(phi[d] for d in neg)
        assert (D+E) % f == 0


def modulus(kind, args):
    if kind == 'M':
        return 840
    if kind in ('D', 'II'):
        return args[0]
    if kind == 'W':
        return 8*args[0]
    assert kind == 'K'
    f, *pair = args
    return 4*lcm(f, *(d*f**b for d, _, b in pair))


def fixed(s, P, j, kind, *args):
    M = modulus(kind, args)
    m = j + max(0, (31-j+P-1)//P)*P
    lead = pow(2, s+2*m, M)
    assert lead*(pow(4, P, M)-1) % M == 0
    n = (lead - 2**s + 1) % M
    if kind == 'M':
        assert n not in S
    elif kind == 'D':
        assert M >= 2 and n % M == 0
        triple(M, *direct(M))
    elif kind == 'II':
        f, a, b = args
        assert min(args) > 0 and (f+1) % (4*a*b) == (b*n+a) % f == 0
    elif kind == 'W':
        A, u = args
        t, w = divmod(A+1, u)
        v, z = divmod(n+u, A)
        assert A > 0 and min(u, t) >= 2 and w == z == 0 and (4**31-1)*2**s+1+u >= 2*A
        assert (n+t)*t*u*v % 8 == 0 and any(c % 4 == 0 for c in (u, t, v, A, t*v-1))
    else:
        f, D, E = args
        assert f > 0 and f % 4 == 3 and (n+f) % 4 == 0
        x = (n+f)//4

        def value(d, i, b):
            assert d > 0 and x % d == 0 and i in (0, 1) and b in (0, 1)
            return n**i * (x//d if b else d)

        assert (value(*D)+value(*E)) % f == 0
    return M


def check(s):
    rows = json.loads((ROOT / f'{s}.json').read_text())
    H = lcm(*(r[0] for r in rows))
    T = 1
    transfer = True
    for P, j, kind, *args in rows:
        assert 0 <= j < P
        if kind == 'X':
            e, masks = args
            assert j == 0 and P == e
            moving(s, e, masks)
            T = lcm(T, 4*e)
        else:
            M = fixed(s, P, j, kind, *args)
            odd = M // (M & -M)
            transfer &= (M & -M) <= 2**s
            assert (pow(2, 2*P, odd)-1) % odd == 0
            T = lcm(T, 2*P)
    coverage(rows, H)
    assert T == 2*H
    print('s, rows, period H, fixed transfer part 2H:', s, len(rows), H, T)
    return transfer


def wedge():
    # Finite check on the off-core congruences, including the dyadic parts.
    classes = [(7, 3), (7, 5), (31, 0), (31, 30), (248, 241),
               (11, 0), (11, 8), (99, 79), (164, 109)]
    for t in range(2):
        for s in range(1, 61):
            if s % 60 == 0 or (s % 30 == 0 and t == 1):
                continue
            n = (4**(2+15*t)-1)*2**s+1
            assert any(n % f == a and pow(2, 60, f // (f & -f)) == 1
                       and (f & -f) <= 2**s for f, a in classes)
    for v in range(2, 10):
        r = (1 if v % 2 else 5) * 2**v
        A = 4**r - 2**r + 1
        for j in (1, 2, 3):
            m = 2 + 15*j*2**v
            n = (4**m-1)*2**(15*2**v)+1
            V, rem = divmod(n+14, A)
            D, rem2 = divmod(n+V, 56)
            assert rem == rem2 == 0
            triple(n, A*D*n, 14*D, 14*A*D)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled')
    wedge()
    for s in (4, 6, 8, 9, 10, 12, 14, 16, 18):
        assert check(s)
