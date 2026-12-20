"""Finite checks of the crossed-pencils construction; Python 3, no dependencies."""
from collections import Counter, defaultdict
from math import isqrt


def river(a, z, b):
    """One step on [a,2z,-b], away from a singular boundary."""
    t = a + 2*z - b
    assert t
    return (t, z-b, b) if t > 0 else (a, z+a, -t)


def principal(p):
    # Proper cycle from [1,0,-p], content one; compare one nonprincipal pair.
    start = (1, 0, p)
    all_forms = set()
    r = isqrt(p)
    for z in range(-r, r+1):
        n = p - z*z
        for a in range(1, isqrt(n)+1):
            if n % a == 0:
                all_forms.update(((a, z, n//a), (n//a, z, a)))
    data = {}
    while all_forms:
        f = min(all_forms)
        chain = []
        while f in all_forms:
            chain.append(f)
            all_forms.remove(f)
            f = river(*f)
        assert f == chain[0]
        count = sum(0 < z and a < b and pow(z, p//2, p) == p-1 for a, z, b in chain)
        for item in chain:
            data[item] = (f, count)
    print('disc', 4*p, 'principal marked', data[start][1])
    if p == 577:
        pairs = set()
        for (a, z, b), (label, count) in data.items():
            rev, n = data[b, z, a]
            if (a%2 or b%2) and label < rev and (n+count)%2:
                pairs.add((label, count, rev, n))
        print('  primitive paired cycles with odd combined count:', sorted(pairs))


def states(p, m=4):
    """w >= 0, a <= b. A solution row is (w,k,H,G,c,a,b)."""
    for w in range(isqrt((p-1)//m)+1):
        n = p - m*w*w
        for a in range(1, isqrt(n)+1):
            for b in range(a, (n+a)//(m*a-1)+1):
                # m*G*a*b - n in [1, a+b], an interval shorter than m*a*b.
                G = n//(m*a*b) + 1
                k = m*G*a*b - n
                if (a+b)%k or any(G % (j*j) == 0 for j in range(2, isqrt(G)+1)):
                    continue
                c = (a+b)//k
                f = m*G*c*a-1
                assert k*f + m*w*w == p + m*G*a*a
                assert f*(m*G*c*b-1) + m*m*G*c*c*w*w == 1 + m*G*c*c*p
                yield w, k, G*c*c, G, c, a, b


def cycle(a, z, b):
    # Overconnect all forms at square discriminants. For the other ones use
    # the least simple form encountered under the deterministic permutation.
    if isqrt(a*b+z*z)**2 == a*b+z*z:
        return 'singular'
    f = best = (a, z, b)
    while True:
        f = river(*f)
        if f == (a, z, b):
            return best
        best = min(best, f)


def moves(x, Hcounts):
    w, k, H, G, c, a, b = x
    A, B = 4*G*c*a-1, 4*G*c*b-1
    for e in range(1, G+1):
        if G % e:
            continue
        for z in (-w, w):
            for u, v in ((e*a, G//e*b), (G//e*b, e*a)):
                yield 'K', k, cycle(u, z, v)
            if Hcounts[H] > 1:
                for u, v in ((e*A, G//e*B), (G//e*B, e*A)):
                    yield 'H', H, cycle(u, 4*G*c*z, v)


def example(S):
    # Test the 409 two-pencil component and the third, lateral bridge.
    rows = defaultdict(set)
    Hcounts = Counter(x[2] for x in S)
    for x in S:
        for key in moves(x, Hcounts):
            rows[key].add(x)
    comp = {x for x in S if x[:3] == (1, 3, 51)}
    while True:
        size = len(comp)
        for row in rows.values():
            if comp & row:
                comp |= row
        if len(comp) == size:
            break
    print('409 K,H reach', len(comp), 'rows', sorted({x[1] for x in comp}),
          'zero', sum(x[0] == 0 for x in comp))
    bridge = [(1, 3, 51, 51, 1, 1, 2), (3, 3, 512, 2, 16, 1, 47),
              (-1, 59, 2, 2, 1, 1, 58), (0, 59, 4, 1, 2, 1, 117)]
    for w, *rest in bridge:
        assert (abs(w), *rest) in S
    print('409 lateral bridge (signed):')
    for x in bridge:
        print(' ', x)
    for i, steps in enumerate((2, 12, 1)):
        forms = []
        for w, k, _, G, c, a, b in bridge[i:i+2]:
            forms.append((k, 2*w, 4*G*c*a-1) if i == 1 else (a, w, G*b))
        f = forms[0]
        for _ in range(steps):
            f = river(*f)
        assert f == forms[1]
        print(' ', forms[0], 'steps', steps, 'to', f)


def main():
    for p in (73, 193, 577):
        principal(p)
    for m, inputs in [(4, (17, 73, 193, 241, 409, 577, 2521, 3361, 5569,
                           9601, 105, 4545, 73**2)), (8, (131, 241))]:
        for p in inputs:
            s = list(states(p, m))
            print('m', m, 'input', p, 'states w>=0', len(s), 'zero', sum(x[0] == 0 for x in s))
            if p == 409:
                example(s)


if __name__ == '__main__':
    main()
