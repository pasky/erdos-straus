"""Finite falsifier checks only. The asymptotic construction has no code input."""

from pathlib import Path

from sympy import divisors, primerange


SCREENS = Path(__file__).resolve().parents[1] / 'data/z58/screens'


def first(n):
    # Positive witnesses for the two pitches, not zero certification.
    a = next(((q, d) for q in primerange(3, min(n, 1000)) if (n + q) % 4 == 0
              for d in divisors(((n + q) // 4) ** 2) if (4*d + 1) % q == 0), None)
    if a:
        q, d = a
        x = (n + q) // 4
        assert (n*x + n*n*d) % q == (n*x + x*x//d) % q == 0
        check(n, x, (n*x + n*n*d)//q, (n*x + x*x//d)//q)
    b = next(((t, (h + 1)//(4*t)) for t in range(1, 3000)
              for h in divisors(4*t*t + n) if (h + 1) % (4*t) == 0), None)
    if b:
        t, f = b
        assert (n*f + t) % (4*t*f - 1) == 0
        v = (n*f + t) // (4*t*f - 1)
        check(n, t*v, n*t*f, n*v*f)
    return a, b


def check(n, x, y, z):
    assert min(x, y, z) > 0 and 4*x*y*z == n*(y*z + x*z + x*y)


def transfer():
    q, e, n, D, p = 11, 1, 4, 13, 196561
    m = 4*e*n
    assert p % (m*D) == 1 and (p + m*n) % q == 0
    t = (q*D + 1)//m
    assert m*t == q*D + 1 and (n + t) % D == 0
    d = (n + t)//D
    check(q, e*n*d, e*t*d, q*e*n*t)
    v = (p + q*D)//m
    assert (n + v) % (q*D) == 0
    f = (n + v)//(q*D)
    check(p, e*n*v, p*e*n*f, p*e*v*f)
    assert all(p % i for i in range(2, 444))
    print('transfer t,d,v,f:', t, d, v, f)


def main():
    transfer()
    panels = {'odd squares': [m*m for m in range(3, 60, 2)], '8': [11, 17, 131, 241],
              'extra': [193, 2521, 66529, 3361, 4545, 11119687681, 6955940568721,
                        4063936801, 5101441, 17401609, 29210401]}
    for path in sorted(SCREENS.glob('*.txt')):
        panels[path.stem] = [int(s.split()[0]) for s in path.read_text().splitlines()
                             if s and not s.startswith('#')]
    for name, inputs in panels.items():
        rows = [first(n) for n in inputs]
        print(name, len(rows), sum(bool(a) for a, _ in rows), sum(bool(b) for _, b in rows),
              sum(bool(a or b) for a, b in rows))
        if name in ('8', 'extra'):
            for n, row in zip(inputs, rows):
                print(n, row)


if __name__ == '__main__':
    main()
