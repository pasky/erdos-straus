"""Independent arithmetic replay of Kaiser0733's Pierpont data, not its checker.

Usage and proof obligations: notes/z119/SWEEP.md. Supply the pinned JSON locally.
"""
import base64
import hashlib
import itertools
import json
import math
from pathlib import Path
import struct
import sys
import zlib
from collections import Counter

SHA = 'f6f7a25b01a2734dda5c1e12dd00c0eef7d14daf1fecd110a1e54e412c73bacc'


def check(a, b, period, rule, known):
    tag, *args = rule
    if tag == 'next':
        return
    if tag == 'fixed':
        assert max(a, b) < 8 and 1 + 2**a * 3**b in known
        return
    if tag == 'descent':
        d, = args
        assert d > 1 and d % 2 and math.gcd(a, b, period) % d == 0
        return
    if tag == 'root':
        assert a % 4 == 0 and b % 4 == 1 and period % 4 == 0
        # Enumerate the entire orbit of fourth roots modulo 11. For every
        # residue, search directly among divisors built from 3, A and B.
        X = pow(2, a//4, 11) * pow(3, (b-1)//4, 11) % 11
        r = pow(2, period//4, 11) if a >= 8 else 1
        s = pow(3, period//4, 11) if b >= 8 else 1
        for x in {X * r**i * s**j % 11 for i in range(10) for j in range(10)}:
            divs = {1}
            for f in (3, 6*x*x-x+1, 6*x*x+x+1):
                divs |= {v*f % 11 for v in divs}
            assert any(u and (-u) % 11 in divs for u in divs)
        return
    if tag == 'scale':
        m, = args
        assert m in known
    else:
        h, u, v = args
        assert min(u, v) > 0 and math.gcd(h, u*v) == 1
        assert 3 <= h <= 30000 and h % 4 == 3
        assert 1 + 2**min(16, a) * 3**min(10, b) > h
        m = 4 * math.lcm(u, v)
        if tag == 'M':
            m = math.lcm(m, h)
    # Independently certify the two period steps even at non-unit moduli.
    def residue(i, j):
        return (1 + pow(2, i, m) * pow(3, j, m)) % m
    n = residue(a, b)
    assert a < 8 or n == residue(a+period, b)
    assert b < 8 or n == residue(a, b+period)
    if tag == 'scale':
        assert n == 0
    else:
        assert (n*h+1 if tag == 'I' else n+h) % (4*math.lcm(u, v)) == 0
        assert {'I': u+v, 'II': u+v, 'F': 4*u*v+1, 'M': n*u+v}[tag] % h == 0


def main(path):
    if not __debug__:
        raise RuntimeError('Assertions required')
    raw = Path(path).read_bytes()
    if hashlib.sha256(raw).hexdigest() != SHA:
        raise ValueError('Not the pinned certificate')
    data = json.loads(raw)
    known = set()
    for n, x, y, z in data['triples']:
        assert n > 2 and min(x, y, z) > 0 and len({x, y, z}) == 3
        assert 4*x*y*z == n*(x*y + x*z + y*z)
        known.add(n)
    # Cover small actual inputs independently of the unbounded rows.
    assert all(1+2**a*3**b in known for a in range(15) for b in range(10)
               if 2 < 1+2**a*3**b <= 30000)
    counts = Counter()
    pending = None
    old = 1
    for period, encoded in data['stages']:
        assert period > old and period % old == 0
        if pending is None:
            rows = itertools.product(range(2, 8+period), range(1, 8+period))
        else:
            def lift(t):
                return (t,) if t < 8 else range(t, t+period, old)
            rows = ((i, j) for a, b in pending for i in lift(a) for j in lift(b))
        deferred = []
        labels = struct.iter_unpack('<H', zlib.decompress(base64.b64decode(encoded)))
        for (a, b), (idx,) in zip(rows, labels, strict=True):
            rule = data['rules'][idx]
            check(a, b, period, rule, known)
            counts[rule[0]] += 1
            if rule[0] == 'next':
                deferred.append((a, b))
        print(period, 'deferred', len(deferred))
        old, pending = period, deferred
    assert pending == []
    print(len(known), 'direct triples;', counts.total(), 'rows;', dict(counts))


if __name__ == '__main__':
    main(sys.argv[1])
