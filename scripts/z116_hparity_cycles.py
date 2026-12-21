"""Run cycles of negative inverse pairs, and contact with both types of marks."""
from z115_crtwind_switch import exits, factors
from z116_hparity_real import PANEL
from z116_hparity_rect import component, contacts, merges, rectangles


def run(p):
    assert p % 8 == 1 and list(factors(p)) == [(p, 1)]
    roots = {x*x % p for x in range(1, p)}
    q = next(a for a in range(1, p) if a not in roots)

    def rep(a):
        a %= p
        assert a != 0 and a not in roots
        b = pow(a, -1, p)
        assert ((a+1) in roots) != ((b+1) in roots)
        return b if a+1 in roots else a

    def F(a):
        return rep(a+1)

    def J(a):
        return rep(-a)

    def cycle(a):
        path = [a]
        b = F(a)
        while b != a:
            path.append(b)
            b = F(b)
        return path

    remaining = set(range(1, p-1)) - roots
    remaining = {a for a in remaining if a+1 not in roots}
    for a in remaining:
        assert J(a) != a and J(J(a)) == a and J(F(a)) != a and J(F(J(F(a)))) == a
    n = 0
    while remaining:
        path = cycle(next(iter(remaining)))
        assert set(path).issubset(remaining)
        remaining.difference_update(path)
        twin = set(map(J, path))
        assert len(twin) == len(path) and twin.issubset(remaining)
        remaining.difference_update(twin)
        n += 1
    path = cycle(rep(q))
    other = {J(a) for a in path}
    sols = exits(p)
    labels = set()
    for e, f in sols.values():
        u, v = e.W, f.W
        x = u*pow(v, -1, p) % p
        assert x == (e.x if e.P == p else 4*e.G*u*u) % p
        labels.add(rep(x))
    print('cycles', p, q, n, len(sols), len(labels), len(path),
          len(labels.intersection(path)), len(labels & other))
    if p == 380881:
        print('q orbit', path)
        assert not labels.intersection(path) and not labels & other


def dual(p):
    states = set(rectangles(p))
    def keys(e):
        yield from contacts(p, e, True)
        A, B, C, D, U, T = e
        for a in (A, B):
            yield 'dual', U*a*a, C
            yield 'dual', T*C*C, a
    S = component(p, states, True)
    assert len(S) == 5
    seen = set()
    while True:
        seen.update(k for e in S for k in keys(e))
        new = {e for e in states if seen.intersection(keys(e))}
        if new == S:
            break
        S = new
    for e in sorted(S):
        print('dual', p, *e)
        assert not list(merges(p, e))
    assert len(S) == 6


if __name__ == '__main__':
    dual(12721)
    for p in PANEL + (380881,):
        run(p)
