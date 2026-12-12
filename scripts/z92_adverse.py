"""Finite closed sets in the reciprocal link; standalone exact integer checks."""
from math import gcd, isqrt
from pathlib import Path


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
    for file in sorted(Path('data/z58/screens').glob('*.txt')):
        ns = [int(s.split()[0]) for s in file.read_text().splitlines()
              if s.strip() and not s.startswith('#')]
        print(file.stem, len(ns), 'in 1 mod 24', sum(n % 24 == 1 for n in ns))
        if file.stem.startswith('composite'):
            continue
        for p in ns:
            if p % 24 != 1:
                continue
            J = (p-1)//3
            D = J*(p-1)
            assert J+p == 4*J+1 and D//J+1 == p and p*(p+3) <= 6*D
