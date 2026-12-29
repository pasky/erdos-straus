"""Small exact checks for WILD §4. Use only on the fixed examples below."""

from math import gcd


def powers(n):
    i = 2
    while i*i <= n:
        if n % i == 0:
            power = 1
            while n % i == 0:
                n //= i
                power *= i
            yield i, power
        i += 1
    if n > 1:
        yield n, n


def divisors(n):
    ds = [1]
    for i, power in powers(n):
        base = ds[:]
        while power > 1:
            ds.extend(d*power for d in base)
            power //= i
    return ds


def word(p, q):
    digits = []
    while q:
        digits.append((p+q-1)//q)
        p, q = q, (-p) % q
    return digits


def K(digits):
    x, y = 1, 0
    for d in digits:
        x, y = d*x-y, x
    return x


def negative(q):
    return pow(q, p//2, p) == p-1


def steps(q):
    w = word(p, q)
    yield pow(q, -1, p)
    for j in range(1, len(w)):
        n = K(w[1:j])*p + K(w[j+1:])
        yield from (d for d in divisors(n) if d < p and negative(d))


def closure(starts, height):
    seen = set(starts)
    todo = list(starts)
    while todo:
        for d in steps(todo.pop()):
            if d not in seen and len(word(p, d)) <= height:
                assert len(word(p, d)) > 3
                seen.add(d)
                todo.append(d)
    return sorted(seen)


for p, h, a0, paid in [(1423321, 5, 1, 76), (32044321, 5, 1, 62), (2762761, 6, 6, 87)]:
    assert list(powers(p)) == [(p,p)] and p % 840 in (1,121,169,289,361,529)
    assert len(word(p, paid)) == 3 and negative(paid)
    for k in range(1, h+1):
        for a in divisors(k):
            b = k//a
            if gcd(a, b) == 1:
                n = a*p+b
                neg = [q for q, _ in powers(n) if negative(q)]
                assert bool(neg) == (k == h and a == a0)
                if neg:
                    print(p, n, list(powers(n)), neg, word(p, paid))
                    labels = [q for q in divisors(n) if negative(q)]
                    if h == 6:
                        assert len(labels) == 4
                        assert all(len(word(p, q)) == 7 for q in labels)
    if h == 5:
        U = [Q for Q in divisors((p+5)//6) if Q % 20 == 11]
        for Q in U:
            # Test (5) at this modulus, both types.
            for m in ((Q+1)//4, (Q+p)//4):
                assert all((X*p+Y) % Q for X in divisors(m) for Y in divisors(m//X))
        starts = [i*Q for Q in U for i in [2,3]]
        assert sorted(starts) == sorted(q for q in labels if len(word(p, q)) == 4)
        assert all(len(word(p, q)) > 3 for q in labels)
        print('starts', starts)
        sizes = (8, 14) if p == 1423321 else (4,)
        for height, size in enumerate(sizes, start=4):
            reached = closure(starts, height)
            assert len(reached) == size
            print('closure', height, reached)
        path = [302, 906, 111, 5604] if p == 1423321 else [6933, 6410713, 43, 621014, 62]
        lengths = [4, 6, 5, 3] if p == 1423321 else [4, 5, 5, 5, 3]
        assert path[0] in starts and [len(word(p, q)) for q in path] == lengths
        assert all(v in steps(u) for u, v in zip(path, path[1:]))
        if p == 1423321:
            for u, v, shift in zip(path, path[1:], [p+5, 725*p+1, 59*p+1]):
                w = word(p, u)
                assert shift % v == 0
                assert any(K(w[1:j])*p + K(w[j+1:]) == shift for j in range(1, len(w)))
        print('path', [(q, word(p,q)) for q in path])
