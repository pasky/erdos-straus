"""Cross-path tests, notes/z102/RECORD.md §10. Use the §9 C++ engine."""
from fractions import Fraction
import sys
from z102_record_jump import path, exits, shell


def audit(p, engine):
    q = next(a for a in range(2, p) if pow(a, p//2, p) == p-1)
    t0 = next(a for a in range(q, 2*q+1) if a % 3 == 2 and pow(a, p//2, p) == p-1)
    w0 = Fraction(p+3, 4*t0)
    top = 0
    rows = list(path(engine, p))
    fresh = []
    for i, (t, j, d, paid) in enumerate(rows, 1):
        x = (p+j)//(4*d)
        n = t//d
        y = (p*x+n)//j
        w = Fraction(x, n)
        if w <= top:
            continue
        top = w
        assert w.denominator == n and paid == (d % n == 0)
        assert 4*t*w*w <= 2*p*w+1
        if w >= w0:
            assert t < 2*t0
            assert (d == t and n == 1) if paid else (d <= 3 and n >= q)
        fresh.append((i, x, y, d, n, paid))
    print(p, len(rows), len(fresh), min(row[4] for row in fresh),
          'paid maxima', [a[:5] for a in fresh if a[5]])
    if p == 12601:
        assert q == 11 and all(pow(a, p//2, p) == 1 for a in range(12, 22))
        print('q labels', shell(p, q))
    if p == 4129129:
        a = {s for s,j,d,h in rows if h}
        b = {s for s,j,d,h in rows if not h}
        assert not a & b
        print('unpaid shells', len(b), 'all II exits',
              [(s,k,r) for s in b for k in shell(p,s) for kind,r in exits(p,k) if kind=='II'])


if __name__ == '__main__':
    for p in (12601, 51769, 4129129, 138726361):
        audit(p, sys.argv[1])
