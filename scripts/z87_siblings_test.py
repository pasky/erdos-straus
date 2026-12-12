"""Finite stress controls, also check the primitive-pivot criterion exhaustively per packet."""
from collections import Counter
from math import gcd
from pathlib import Path

from z86_escape_rank import PANEL, STRESS, chi, div, first, prove, run, state


def controls():
    seeds = set(PANEL+STRESS+[372386281, 588241921, 1275208201, 1312205161,
                             4171421521, 7020067321, 78212401, 166346161])
    for name in ('star_prime_zeros', 'gstar_zeros', 'r8_zeros_1e10'):
        for row in Path('data/z58/screens', name+'.txt').read_text().splitlines():
            if row and not row.startswith('#'):
                x = int(row.split()[0])
                if x % 8 == 1:
                    seeds.add(x)
    return sorted(seeds)


def packet(p, q):
    R = -p % q
    if R == 1:
        return 'first word'
    h = -((p+R)//q) % R
    if h == 1:
        return 'second word'
    Y = q*h
    if p <= 4*q**4:
        return 'size guard'
    t, V = state(p, Y, R)
    k = (V-1)//q
    assert V == 1+q*k and gcd(V, Y) == 1
    naive, criterion, extra = False, False, False
    for r in div(R):
        u, f = state(p, Y, R//r)
        assert 1 < u and (u < state(p, R, q)[0]) == (r < h)
        if r >= h:
            continue
        m, z = divmod(r*V, Y)
        assert z == f and m == r*k//h and gcd(r, f) == gcd(r, m)
        if gcd(r, m) == 1:
            criterion |= f == 1 or len(div(f)) != 2 or chi(p, f) > 0
        naive |= f == 1
        for d in div(f)[1:]:
            if chi(p, d) == 1:
                naive |= R % ((R//r)*d) != 0
        extra |= r > 1 and gcd(r, m) == 1 and (len(div(f)) != 2 or chi(p, f) > 0)
    assert criterion == naive
    if not criterion:
        return 'no fresh child'
    if len(div(V)) == 2 and chi(p, V) < 0:
        assert extra
        return 'sibling only'
    return 'principal'


if __name__ == '__main__':
    stats = Counter()
    for p in controls():
        prove(p)
        q = first(p)
        for m in ['proper', 'all']:
            count, path, stop = run(p, q, p+2, m)
            assert stop[0] in ('window', 'dual', 'word', 'static')
            stats[m] += 1
        stats[packet(p, q)] += 1
    print('controls', stats)
    for p in (101704449252224641, 152217035788476481):
        prove(p)
        q = first(p)
        print('planted', p, packet(p, q))
        cap, g = state(p, 1261, 82)
        assert g == 389 and chi(p, g) < 0 and state(p, 31898, 13)[0] < cap
        onward = run(p, 82*g, cap, 'proper')
        assert onward[2][0] in ('word', 'dual')
        print('strict repair', onward)
        if p == 152217035788476481:
            T = state(p, 82, 97)[0]
            t, g = state(p, 1261, 1)
            u, f = state(p, 373, 97)
            assert t >= T and g == 373 and chi(p, g) > 0
            assert state(p, 373, 1261)[0] <= (T+25)//26
            assert u < T and f == 42 and chi(p, 6) > 0
            w = run(p, 582, u, 'proper')
            assert w[2][0] == 'word'
            print('borrowed', T, u, w)
        for mode in ('proper', 'all'):
            outcome = run(p, q, p+2, mode)
            if mode == 'proper' or p == 152217035788476481:
                assert outcome[1] == 'closed'
            print(mode, outcome)
    # Look specifically for the difference between a single pivot and the packet.
    from sympy import primerange
    examples = {}
    for p in primerange(1000000, 5000000):
        if p % 840 not in (1, 121, 169, 289, 361, 529):
            continue
        q = first(p)
        result = packet(p, q)
        if result in ('sibling only', 'no fresh child') and result not in examples:
            prove(p)
            R = -p % q
            h = -((p+R)//q) % R
            defects = [(r, state(p, q*h, R//r)[1]) for r in div(R) if r < h]
            examples[result] = p, q, R, h, defects, run(p, q, p+2, 'proper')
            if len(examples) == 2:
                break
    print(examples)
