"""Finite closed sets in the reciprocal link; standalone exact integer checks."""
from math import gcd, isqrt
from itertools import combinations_with_replacement


def atoms(L, a):
    ds = {x for x in range(1, L + 1) if L % x == 0}
    return ds | {a * d % (4 * L) for d in ds}


def closed(m, S):
    for _ in range(len(S) + 1):
        T = {t for t in S if any((t - x) % m in S for x in S)}
        if T == S:
            return T
        S = T
    raise AssertionError


def hit(m, S):
    return any((-x - y) % m in S for x in S for y in S)


def test(bound):
    tested = survivors = retained = 0
    for L in range(1, bound + 1):
        m = 4 * L
        primes = [q for q in range(5, L + 1) if L % q == 0 and
                  all(q % j for j in range(2, isqrt(q) + 1))]
        for a in range(1, m, gcd(m, 24)):
            if gcd(a, L) != 1:
                continue
            neg = [q for q in primes if pow(a, (q-1)//2, q) == q-1]
            if not neg:
                continue
            tested += 1
            S = atoms(L, a)
            if hit(m, S):
                continue
            survivors += 1
            T = closed(m, S)
            retained += bool(T)
            for q in neg:
                assert not any(t % q for t in T), (L, a, q, T)
    print('L<=', bound, 'tested/silent/nonempty', tested, survivors, retained)


def dual_check(L, p, q, splits):
    assert p % 24 == 1 and gcd(L, p) == 1
    assert all(p % i for i in range(2, isqrt(p)+1))
    if p == 876481:
        assert all(pow(i, (p-1)//2, p) == 1 for i in range(1, q))
    assert pow(q, (p-1)//2, p) == p-1 and L % q == 0
    m = 4*L
    divisors = sorted({v for d in range(1, isqrt(L)+1) if L % d == 0
                       for v in (d, L//d)})
    generated = {1}
    for t in divisors:
        if any(t-x in generated for x in generated):
            generated.add(t)
    for a, pair in zip((p, pow(p, -1, m)), splits):
        assert sum(pair) == a % m and set(pair) <= generated
    S = {c*d % m for d in divisors for c in (1, p)}
    sums = {(u+v) % m for u,v in combinations_with_replacement(S, 2)}
    assert S <= sums and 1 in S and not any((-u) % m in sums for u in S)
    print('dual counterexample', L, p, p % 840, q, len(S), len(sums))


if __name__ == '__main__':
    for p, L in [(409, 20), (577, 140)]:
        S = atoms(L, p)
        T = closed(4 * L, S)
        print('p,L,hit,core', p, L, hit(4 * L, S), sorted(T))
        if p == 577:
            U = T - {L, L//2}
            assert U == closed(4 * L, U) and not hit(4 * L, U)
            assert 1 in U and {L//10, L//2, p*L//5 % (4*L)} <= T
    test(1200)
    dual_check(43758, 876481, 13, ((34, 1287), (78, 187)))
    dual_check(3813984, 2473, 19, ((136, 2337), (697, 5472)))
