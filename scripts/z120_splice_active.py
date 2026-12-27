"""SPLICE second pass: streaming tests of activation, splicing, signed depths.

Positive letters on BOTH tapes. No arrays indexed by p, in particular on the
large ★ controls. Two independent computations: cost by gap cylinders and
opposite-word positivity by direct shear stripping.
"""

from collections import Counter
from pathlib import Path

from z120_splice import all_ii, mat, screen


def price(p, u, v):
    """Opposite switch depth through A^u B^v A, -1 if impossible."""
    assert 0 < 2 * u < p and 1 <= v < p
    a, b = 2*u*(2*v-1)-1, p*(2*v-1)
    c, d = 4*u*v-1, 2*p*v
    if not (a % p and c % p):  # whole common slit
        return -1
    switches = 0
    while a:
        k = d // c
        if (k+1)*a < b:  # an intermediate reciprocal lies strictly inside
            return switches
        if k % 2 == 0:  # forbidden gap
            return -1
        a, b, c, d = (k+1)*a-b, a, (k+1)*c-d, c
        switches += 1
    return switches


def partner(p, u, v):
    h = (4*u*v - 1) % p
    if h:
        w = u * pow(h, -1, p) % p
        if 2*w < p:
            return w
    return 0


def direct(p, u, v, w):
    """Number of switches on the second tape by signed unimodular elimination."""
    e, f, g, h = mat((u, v, w))
    assert g % p == 0
    a, b, c, d = h, g // p, p*f, e
    r = 0
    while c:
        if a*c <= 0:
            return -1
        m = (c+a) // (2*a)
        if m <= 0:
            return -1
        c, d = c-2*m*a, d-2*m*b
        if not c:
            break
        if a*c >= 0:
            return -1
        n = (-a+c) // (2*c)
        if n <= 0:
            return -1
        a, b = a+2*n*c, b+2*n*d
        r += 2
    return r if (a, b, c, d) == (1, 0, 0, 1) else -1


def check(p):
    actual, hist = set(), Counter()
    for v in range(1, p):
        for u in range(1, (p+1)//2):
            w = partner(p, u, v)
            if not w:
                continue
            r, s = price(p, u, v), price(p, w, v)
            k = direct(p, u, v, w)
            assert (k >= 0) == (min(r, s) >= 0), (p, u, v, w, k, r, s)
            if k < 0:
                continue
            hist[k] += 1
            assert k % 4 == 2 and max(r, s) <= k <= r+s+1
            odd = pow(4*u*v-1, (p-1)//2, p) == p-1
            assert odd == (k % 8 == 2)
            assert (k == 2) == (r+s <= 4) == (max(r, s) <= 2) == (odd and r+s <= 8)
            if k == 2:
                actual.add((u, v, w))
    expected = {(f[0], f[1], f[2]) for f, g in all_ii(p)}
    assert actual == expected
    print('all v', p, 'positive', sum(hist.values()), 'one', hist[2], 'max G switches', max(hist))


def star_miss(p):
    cost2, cost2neg, cost4neg, count, hits = 0, 0, 0, 0, 0
    for u in range(1, (p+1)//2):
        r = price(p, u, 1)
        if r < 0:
            continue
        count += 1
        cost2 += r <= 2
        if r > 4 or pow(4*u-1, (p-1)//2, p) != p-1:
            continue
        cost2neg += r <= 2
        cost4neg += 1
        w = partner(p, u, 1)
        if w and 0 <= price(p, w, 1) <= 4:
            hits += 1
    assert hits == 0
    # Non-star hit checked via independent contact search (only a witness).
    _, (u, v, w), _ = screen(p)
    assert v > 1 and w == partner(p, u, v)
    assert 0 <= price(p, u, v) <= 2 and 0 <= price(p, w, v) <= 2
    print('v=1', p, count, cost2, cost2neg, cost4neg, hits, 'other v', v)


def arcs_challenge():
    # Partial-hit falsifier from §12; crossing through the equal B marker
    # without control of the next A is not sufficient.
    p = 409
    assert direct(p, 185, 207, 118) > 0 and direct(p, 201, 4, 18) > 0
    assert (pow(2*185, -1, p) - 2*48 - pow(2*201, -1, p)) % p == 0
    assert partner(p, 185, 52) == 18 and direct(p, 185, 52, 18) == -1
    assert price(p, 185, 52) == -1
    # A true interlaced two-jump bridge as in §14.
    p = 13
    assert price(p, 2, 3) >= 0 and price(p, 5, 4) >= 0
    assert partner(p, 2, 7) == 5 and direct(p, 2, 7, 5) == 6
    for z, m in [((2, 1), 2), ((2, 1, 1, 4), 11)]:
        a, b, c, d = mat(z)
        sides = set()
        for h, k in [(a, c), (b, d), (a+b, c+d), (a-b, c-d)]:
            if k < 0:
                h, k = -h, -k
            lo, hi = p*m*h - k*(4*m-1), p*(m+1)*h - k*(4*(m+1)-1)
            if k and lo > 0 and hi < 0:
                sides.add('in')
            if not k or lo < 0 or hi > 0:
                sides.add('out')
        assert len(sides) == 2


if __name__ == '__main__':
    arcs_challenge()
    for p in (13, 17, 41, 73, 97, 193, 241, 409, 577):
        check(p)
    for line in Path('data/z58/screens/star_prime_zeros.txt').read_text().splitlines():
        if line.isdigit():
            star_miss(int(line))
