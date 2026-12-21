"""Screen real-form contacts with CRTWIND §4, fixed prime by fixed prime."""
from math import isqrt
from pathlib import Path

from z115_crtwind_chambers import Chamber, divs, factors, rows, sf
from z115_crtwind_switch import exits

PANEL = (73, 193, 241, 409, 577, 2017, 2377, 2521, 3361, 5569,
         9601, 21841, 28921, 51913, 102001)


def screen_zeroes():
    z = Path('data/z58/screens/star_prime_zeros.txt')
    return tuple(int(s) for s in z.read_text().splitlines() if not s.startswith('#'))


def split(p):
    return {k for b in range(1, isqrt(p)+1) for k in divs(p-b*b) if k % 4 == 3}


def flag_labels(p, c, lifts=False):
    # The t entry stays fixed. Include arbitrary *positive* lifts at either arm,
    # not just lifts appearing in solutions. Only return labels strictly below p.
    I, t, G, r, s, d = c
    if t < p:
        yield t
    for w in (r, s):
        x = 4*G*(w+d)-(p if I else 1)
        assert min(x, t) > 0 and x*t == (1 if I else p)+4*G*w*w
        while x < p:
            yield x
            if not lifts:
                break
            x += 4*G*(2*w+t)
            w += t


def panel(p):
    assert list(factors(p)) == [(p, 1)] and p % 8 == 1
    S = split(p)
    sol, labels, lifted = set(), set(), set()
    count = paid = meet = 0
    for c in rows(p):
        count += 1
        marks = list(c.marks(p))
        for _, triple, _ in marks:
            assert triple not in sol
            sol.add(triple)
        L = set(flag_labels(p, c))
        labels.update(L)
        if S & L:
            meet += 1
            paid += bool(marks)
        if p == 241:
            lifted.update(flag_labels(p, c, True))
            print('row', int(c.is_I), *c[1:], *[4*c.G*(w+c.d)-(p if c.is_I else 1)
                                                for w in (c.r, c.s)])
    if p == 241:
        assert all(pow(x, p//2, p) == p-1 for x in lifted)
        print('all small labels', sorted(lifted))
        assert pow(487, p//2, p) == 1
    assert sol == set(exits(p))
    if p in (73, 241, 409):
        for k in sorted(S):
            M = (p+k)//4
            assert all((u*u+G) % k for G in divs(M) for u in range(k))
        print('no K roots', p, sorted(S))
    print('panel', p, len(S), count, len(sol), len(labels),
          sum(pow(x, p//2, p) == 1 for x in labels), meet, paid)


def short_support(p):
    # Exhibit one marked chamber joined at k|p-b², not a count of the graph.
    # Traverse small real k first. D|M² and k|P+4D suffice for a solution.
    from z115_crtwind_switch import Edge
    assert list(factors(p)) == [(p, 1)]
    for k in sorted(split(p)):
        M = (p+k)//4
        for D in divs(M, 2):
            for P in (p, 1):
                x, rem = divmod(P+4*D, k)
                if rem:
                    continue
                G = sf(D)
                w = isqrt(D//G)
                E = Edge(P, x, k, G, w)
                t = x if P == 1 else k
                r = min(w % t, -w % t)
                N = (p*t+1 if P == 1 else p+t)//(4*G)
                d = (N-r*(t-r))//t
                c = Chamber(P == 1, t, G, r, t-r, d)
                if P == 1 and w >= t:
                    continue  # must share the unlifted label
                assert E.exit(p)
                if P == 1:
                    assert E in {c.flag(p, r), c.flag(p, t-r)}
                assert k in set(flag_labels(p, c))
                assert any(E in pair for _, _, pair in c.marks(p))
                print('extra', p, int(c.is_I), t, G, r, t-r, d, k, w)
                return
    print('no direct unlifted K hit', p)


if __name__ == '__main__':
    for prime in PANEL:
        panel(prime)
    for prime in sorted(set(screen_zeroes() + (13148689,)) - set(PANEL)):
        short_support(prime)
