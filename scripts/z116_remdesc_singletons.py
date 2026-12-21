"""Direct integer checks of two REMDESC §14 singleton examples.

SymPy proposes factors only; verify recursively via the order criterion.
This code does not call either of the two earlier gates.
"""
from functools import cache
from math import prod
from sympy import factorint


@cache
def prove_prime(n):
    assert n >= 2
    if n == 2:
        return
    # The lcm of witnessed orders in (Z/n)* is a multiple of n-1.
    for q, _ in factors(n-1):
        assert any(pow(a, n-1, n) == 1 and pow(a, (n-1)//q, n) != 1
                   for a in range(2, min(n, 1000)))


@cache
def factors(n):
    result = tuple(sorted((int(q), int(e)) for q, e in factorint(n).items()))
    assert n > 0 and prod(q**e for q, e in result) == n
    for q, e in result:
        assert e > 0
        prove_prime(q)
    return result


def divisors(n, squarefree=False):
    ds = [1]
    for q, e in factors(n):
        ds = [x*q**i for x in ds for i in range(2 if squarefree else e+1)]
    return ds


def labels(p, state):
    kind, t, g, u, v, e = state
    P, c = (p, 1) if kind == 'II' else (1, p)
    assert 0 < u < v and t % 4 == 3 and (u+v) % t == 0
    assert 4*g*(u*v+t*e) == P+c*t and all(b == 1 for _, b in factors(g))
    assert (P+4*g*u*u) % t == (P+4*g*v*v) % t == 0
    return t, (P+4*g*u*u)//t, (P+4*g*v*v)//t


def all_at(p, s):
    states = set()
    for kind, P, c in [('I', 1, p), ('II', p, 1)]:
        for primary, budget in [(True, (P+c*s)//4), (False, (s+c)//4)]:
            for g in divisors(budget, True):
                for e in [0, 1]:
                    cost = budget//g - e*(s if primary else 1)
                    if cost <= 0:
                        continue
                    for x in divisors(cost):
                        y = cost//x
                        if primary:
                            t = s
                            if x >= y or (x+y) % s:
                                continue
                        else:
                            t, rem = divmod(P+4*g*x*x, s)
                            if rem or t*y <= x:
                                continue
                            y = t*y-x
                        state = (kind, t, g, min(x, y), max(x, y), e)
                        assert s in labels(p, state)
                        states.add(state)
    return states


def run(p, q, u, v, outside):
    prove_prime(p)
    prove_prime(q)
    assert p % 840 == 169 and q % 4 == 3 and pow(q, (p-1)//2, p) == p-1
    assert all(pow(s, (p-1)//2, p) == 1 for s in range(3, q, 4)
               if factors(s) == ((s, 1),))
    state = ('II', q, 1, u, v, 1)
    levels = labels(p, state)
    print('input', p, 'source', state, 'levels', levels)
    values = [u, v, (u+v)//q]
    for s in levels:
        values.extend([s, (s+p)//4, (s+1)//4, (p*s+1)//4])
    cuts = set()
    for m in values:
        print('source integer', m, factors(m))
        cuts.update(s for s in divisors(m) if s % 4 == 3 and s <= 2*p*p)
    print('cuts', len(cuts), sorted(cuts))
    for s in sorted(cuts):
        found = all_at(p, s)
        assert found == ({state} if s in levels else set())
    target = outside[1]
    assert outside[-1] == 0 and target not in cuts and prod(values) % target == 0
    print('pooled escape', outside, 'levels', labels(p, outside))


if __name__ == '__main__':
    run(2669916649, 43, 362, 1843865, ('I', 35, 349, 3, 22313057, 0))
    run(3450375769, 19, 7, 123227704, ('I', 15, 9806, 1, 1319489, 0))
