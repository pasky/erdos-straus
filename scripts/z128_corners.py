"""Check CORNERS §2 on the displayed lists and MIDDLE's residual classes."""

import re
from pathlib import Path


NOTE = Path(__file__).resolve().parents[1] / 'notes/z128/CORNERS.md'
MOD = 4320


def powers(s):
    row = [] if s == '–' else list(map(int, s.split(',')))
    assert all(t > 0 for t in row)
    return row


def continuant(row):
    prev, cur = 0, 1
    for t in row:
        prev, cur = cur, 2 * t * cur - prev
    return cur


def data(row):
    if not row:
        return 1, 0, 0
    return continuant(row), continuant(row[1:]), continuant(row[:-1])


def pair(s):
    a, b = map(int, s.strip('()').split(','))
    return a, b


def check(line, donor):
    left, right, f, g, i, j, u0, v0, counts, classes, period = line.split()
    i, j, M = int(i), int(j), int(period)
    q, Q = pair(classes)
    L, F, I = map(powers, (left, f, g))
    d, x, y = data(L)  # p = 1 in the g-only neighbour residues
    if donor:
        # §1: (label, f neighbour, g neighbour, f steps, g steps)
        e, X, Y, a, b = {'D₅': (5, 6, 6, 2, 2), 'D₄': (4, 5, 5, 2, 3)}[right]
    else:
        R = powers(right)
        e, X, Y = data(R)
        a, b = 0, len(R)
    n, m = len(F) + 1 + a, len(L) + len(I) + 1 + b
    assert (n, m) == pair(counts) and n + m == 12 and n % 2 == m % 2 == 0
    assert any(t > 1 for t in F)
    u, U, Ur = data(F)
    v, V, Vr = data(I)
    assert (u, v) == (int(u0), int(v0)) and i > 0 and j > 0
    assert i*j == d*e and u*v == 36*d*e
    assert 120 % (2*d) == 120 % (2*e) == MOD % M == 0
    # Each linear congruence involves just one of q,Q. Check its constant
    # term and the increment for an arbitrary independent lift by M.
    for value, step, modulus in (
        (j*Q + u*x + U*d, j*M, 2*u*d), (i*q + v*y + V*d, i*M, 2*v*d),
        (j*Q + v*Y + Vr*e, j*M, 2*v*e), (i*q + u*X + Ur*e, i*M, 2*u*e),
    ):
        assert value % modulus == step % modulus == 0
    return M, sorted((q, Q))


def main():
    text = NOTE.read_text().split('### Eight applications', 1)[1]
    table = text.split('    left ', 1)[1].split('\n\n', 1)[0].splitlines()[1:]
    assert len(table) == 8
    allowed = set(map(int, text.split('    S={', 1)[1].split('}', 1)[0].split(',')))
    pairs = set()
    for q in range(MOD):
        if q % 432 in allowed and q % 5:
            Q = 37 * pow(q, -1, MOD) % MOD
            assert Q % 432 in allowed
            pairs.add(tuple(sorted((q, Q))))
    assert len(pairs) == 56
    removed = []
    for index, line in enumerate(table):
        M, classes = check(line, index >= 6)
        hits = {(q, Q) for q, Q in pairs if sorted((q % M, Q % M)) == classes}
        removed.append(len(hits))
        pairs -= hits
        if index == 5:
            listed = text.split('high-price hypothesis are', 1)[1].split('Given (1)', 1)[0]
            assert pairs == set(map(pair, re.findall(r'\(\d+,\d+\)', listed)))
            assert len(pairs) == 22
    assert not pairs
    print('Rows 1–6:', removed[:6], 'without a donor:', sum(removed[:6]), '/ 56')
    print('Rows 7–8:', removed[6:], 'remaining:', len(pairs))


if __name__ == '__main__':
    main()
