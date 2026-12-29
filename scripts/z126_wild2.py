"""One fixed-p trap for the orthogonal-frame moves of notes/z126/WILD2.md §5.3."""

from math import gcd, isqrt


P = 1801


def frames():
    # (4): X = gabd is strictly between p/4 and p. Enumerate ordered
    # factorizations; no squarefree, pairwise gcd, or reduced-basis filter.
    divisors = [[] for _ in range(P)]
    for i in range(1, P):
        for n in range(i, P, i):
            divisors[n].append(i)
    for x in range(P // 4 + 1, P):
        k = 4*x - P
        for a in divisors[x]:
            for b in divisors[x // a]:
                n = x // (a*b)
                for g in divisors[n]:
                    i, rem = divmod(4*g*b*b + a, k)
                    if rem or gcd(i, 2*b) != 1:
                        continue
                    d = n // g
                    t = d*i*a - b
                    if t < b:
                        continue
                    assert 4*g*b*t == P*i + a
                    yield b, t, g, d, i, a


def signature(f):
    b, _, g, d, i, a = f
    k = 4*g*a*b*d - P
    gram = [[k, 2*g*b, 0], [2*g*b, g*i, 1], [0, 1, 4*b*d]]
    # Superbase with final column equal to minus the sum of the others.
    for row in gram:
        row.append(-sum(row))
    r = range(4)
    gram.append([-sum(row[j] for row in gram) for j in r])
    while True:
        m, j, k = max((gram[j][k], j, k) for j in r for k in range(j+1, 4))
        if m <= 0:
            break
        # Replace e_s by e_s + c_s e_j. Negate j, keep k, add to both others.
        c = [1]*4
        c[j], c[k] = -2, 0
        gram = [[gram[s][t] + c[s]*gram[j][t] + c[t]*gram[s][j]
                 + c[s]*c[t]*gram[j][j] for t in r] for s in r]
    assert all(sum(row) == 0 for row in gram)
    # Seven minima in the nonzero cosets mod 2. Equality is necessary only.
    return sorted(sum(gram[s][t] for s in r for t in r
                      if mask >> s & 1 and mask >> t & 1)
                  for mask in range(1, 8))


def planes(f):
    b, t, g, d, i, a = f
    out = {g*a, 4*b*t}
    for u in (b, t):
        out.add(4*g*i*u*d - 1)
        out.add(4*d*u*(4*g*a*u*d - P))
    return out


def main():
    assert all(P % n for n in range(2, isqrt(P)+1))
    signatures = {f: signature(f) for f in frames()}
    marks = {f: planes(f) for f in signatures}
    prices = {f: min(f[-2:]) // gcd(*f[-2:]) for f in signatures}
    paid = {f for f, r in prices.items() if r == 1}
    starts = {f for f, r in prices.items() if r == 3}
    thin = {f for f in starts if f[-2] == 3}
    print('all, paid, price 3, I=3 at price 3:', len(prices), len(paid), len(starts), len(thin))
    for f in sorted(starts):
        print(f, signatures[f], sorted(marks[f]))
    assert (len(prices), len(paid), len(starts), len(thin)) == (47, 26, 5, 3)

    def contact(f, h):
        return signatures[f] == signatures[h] or any(
            isqrt(x*y)**2 == x*y for x in marks[f] for y in marks[h])

    assert not any(contact(f, h) for f in starts for h in paid)
    assert not any(contact(f, h) for f in thin for h in prices.keys() - thin)
    print('no price-3 to paid contact; early side closed')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('run without -O')
    main()
