"""Finite stress controls only; no external inputs. Run from repo root with uv."""

from collections import Counter
from math import gcd, isqrt, prod
from pathlib import Path


# p, x. Numerator 8 on the first two; at 4545 use x alone (Type II test).
ROWS = (
    (131, 38), (241, 33), (4545, 1358), (3361, 843),
    (409, 114), (577, 161), (5569, 1419), (9601, 2427), (23929, 5997),
    (83449, 20883), (102001, 25545), (329617, 82407), (712321, 178107),
    (1134241, 283586), (1724209, 431058), (1726201, 431555),
    (5212561, 1303166), (8813281, 2203338),
)


def prime(n):
    return n >= 2 and all(n % i for i in range(2, isqrt(n) + 1))


def factors(n):
    i = 2
    while i * i <= n:
        while n % i == 0:
            yield i
            n //= i
        i += 1
    if n > 1:
        yield n


def miss(base, q):
    # Full divisor comparison, also at composite q and with repeated bases.
    D = {1 % q}
    for r in base:
        D.update({r * d % q for d in D})
    return all(-d % q not in D for d in D)


def replay_lift(base, q, e):
    # Delta at e has a signed lift with the very same singletons. Change just
    # three axes, solving for the last changed digit; all shifts are even.
    m = (q - 1) // 2
    assert m <= 450
    b, c, a = base
    rho = pow(b, e[0], q) * pow(c, e[1], q) * pow(a, e[2], q) % q
    goal = -pow(rho, -1, q) % q
    powers = [[pow(r, 2 * t, q) for t in range(m)] for r in base]
    inv = [{w: t for t, w in enumerate(P)} for P in powers]
    assert all(len(I) == m for I in inv)
    marginal = [Counter() for _ in base]
    total = 0

    def record(digits, weight):
        nonlocal total
        u, v, w = digits
        assert powers[0][u] * powers[1][v] * powers[2][w] % q == goal
        total += weight
        for i, t in enumerate(digits):
            marginal[i][t] += weight

    # Common denominator m^2. The signed measure is 3 L_2 − 2 L_3.
    for i, j in ((0, 1), (0, 2), (1, 2)):
        for u, y in enumerate(powers[i]):
            digits = [0, 0, 0]
            digits[i] = u
            digits[j] = inv[j][goal * pow(y, -1, q) % q]
            record(digits, m)
    for u, y in enumerate(powers[0]):
        for v, z in enumerate(powers[1]):
            w = inv[2][goal * pow(y * z, -1, q) % q]
            record((u, v, w), -2)
    assert total == m * m
    for counter in marginal:
        assert counter[0] == total and all(k == 0 or v == 0 for k, v in counter.items())


def paid_scan(p):
    # All windows; do not assume prime q. Only need orders up to the
    # payment bound. Independently search for a full-box success as control.
    checked = 0
    successes = 0
    assert prime(p)
    for x in range(p//4 + 1, (3*p)//4 + 1):
        q = 4*x - p
        assert gcd(q, p*x) == 1 and q > 2
        base = [p, *factors(x)]
        paid = {1}
        for r, v in Counter(base).items():
            order = next((t for t in range(1, 2*v+2) if pow(r, t, q) == 1), None)
            if order is not None:
                paid = {a * pow(r, j, q) % q for a in paid for j in range(order)}
        assert q - 1 not in paid
        checked += 1
        successes += not miss(base, q)
    assert successes > 0
    print('pre-projection rejects all', p, checked, 'true successful x', successes)


def replay_carrier():
    # Finite check on the three-axis branch of (13), including simultaneous
    # lift avoidance. Not an instance of the asymptotic prime pool estimates.
    p, t, donors = 17828335937, 43, (3, 47)
    Q, b, c = 5, 17, 173
    s = Q*b*c
    H = 5*13*17*23
    assert p % 8 == 1 and all(prime(v) for v in (p, Q, b, c, t, *donors))
    assert all(pow(p, v//2, v) == v-1 for v in (Q, b, c))
    assert all(pow(Q, i, t) != 1 for i in range(1, Q+1))
    assert Q*b % t == t-1 and c % t == 1
    assert all(pow(s, d//2, d) == d-1 and H % (d//2) == 0 for d in donors)
    m = t * prod(donors)
    for i, v in enumerate((Q, b, c, None)):
        K, rem = divmod(p+m, 4)
        assert rem == 0 and K % s == 0 and gcd(p, m) == 1
        assert pow(s, H, m) == m-1
        if v is not None:
            assert gcd(K//s, s) == v
            m *= (s**(5, 13, 17)[i] + 1)//(s+1)
    assert gcd(K//s, s) == 1
    power = s**H
    y, rem = divmod(p*K*(power+1), m)
    # z = y / power; check the reduced denominator and the cleared identity.
    assert rem == 0 and gcd(y, power) == s
    assert 4*K*y == p*(y+K*(1+power))
    print('three-carrier lift', p, 'first legal adjustment', i, 'cap', H//2)


def replay_circuits():
    # Kernel certificates (not negative pairs) at the no-hiding controls.
    for p, q, extra, cols, signs in (
        (193, 7, (2, 5), ((3, 0, 0), (1, 0, -2)), (1, -1)),
        (2521, 23, (2, 3, 53),
         ((2, 1, 0, 0), (1, -1, 0, -1), (0, 0, 1, -2), (1, 0, 3, 1)), (1, -1, 1, -1)),
        (66529, 31, (2, 13, 5),
         ((1, 0, -1, -1), (0, 0, 0, 3), (1, 2, 1, 0)), (1, 1, 1)),
    ):
        letters = (p, *extra)
        assert prime(q) and q % 4 == 3 and (p+q) % (4*prod(extra)) == 0
        marks = [int(pow(r, q//2, q) == q-1) for r in letters]
        assert all(prod(pow(r, v, q) for r, v in zip(letters, col)) % q == 1 for col in cols)
        assert sum(sum(m*v for m, v in zip(marks, col)) for col in cols) % 4 == 2
        twice = [sum(e*v for e, v in zip(signs, row)) for row in zip(*cols)]
        assert all(t in (-2, 0, 2) for t in twice)
        assert prod(pow(r, t//2, q) for r, t in zip(letters, twice)) % q == q-1
        print('rounded circuit', p, q, [t//2 for t in twice])


def main():
    panel = Path("data/z58/screens/star_prime_zeros.txt").read_text().splitlines()
    assert [p for p, _ in ROWS[4:]] == [int(s) for s in panel if s and not s.startswith("#")]
    for p, x in ROWS:
        h = 8 if p in (131, 241) else 4
        q = h * x - p
        assert prime(p) or p == 4545
        assert p < h*x <= 3*p and prime(q) and gcd(p*x, q) == 1
        m = (q - 1) // 2
        assert pow(p, m, q) == q - 1
        base = list(factors(x)) + ([] if p == 4545 else [p])
        assert len(base) == len(set(base)) and miss(base, q)
        active = [r for r in base if len({pow(r, 2*j, q) for j in range(m)}) == m]
        assert len(active) >= 3
        target_sign = pow(-1, m, q)
        negative = next(r for r in active if pow(r, m, q) == q - 1)
        others = [r for r in active if r != negative][:2]
        replay_lift([negative] + others, q, [int(target_sign != 1), 0, 0])
        print(h, p, x, q, len(active), '/', len(base))
        if h == 8:
            for y in range(p//8 + 1, (3*p)//8 + 1):
                assert miss([p, *factors(y)], 8*y - p)
    for p in (193, 2521, 66529):
        paid_scan(p)
    replay_carrier()
    replay_circuits()


if __name__ == "__main__":
    main()
