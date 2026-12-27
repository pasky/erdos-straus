"""One-engine checks for notes/z120/ARTIN.md. Standard library only."""

from fractions import Fraction as F
from itertools import combinations, product
from math import comb, cos, gcd, isqrt, log, pi, prod
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def screen(name):
    path = ROOT / 'data/z58/screens' / (name + '.txt')
    return [int(s.split()[0]) for s in path.read_text().splitlines()
            if s and not s.startswith('#')]


def divs(n):
    return sorted({a for d in range(1, isqrt(n) + 1) if n % d == 0
                   for a in (d, n // d)})


def opposite(n, m, x, ds, k):
    seen = {}
    for a in ds:
        if (-a) % k in seen:
            b = seen[(-a) % k]
            c = (a + b) // k
            y, z = (n * x // d * c for d in (a, b))
            assert m * x * y * z == n * (x * y + x * z + y * z)
            return a, b
        seen[a % k] = a
    return None


def first(n, m, stop):
    # Coprime windows; when n is composite use only the WHOLE n-block.
    two, either = None, None
    for x in range(n // m + 1, (n + min(2*n, stop)) // m + 1):
        if gcd(n, x) != 1:
            continue
        k = m * x - n
        ds = divs(x)
        if two is None and opposite(n, m, x, ds, k):
            two = k
        if either is None and opposite(n, m, x, ds + [n*d for d in ds], k):
            either = k
        if two is not None and either is not None:
            break
    return two, either


def compress(p, stop):
    # Floating diagnostic only. No high-precision claims made here.
    for q in range(7, stop + 1, 4):
        if len(divs(q)) != 2 or pow(p, q // 2, q) != q - 1:
            continue
        x = (p + q) // 4
        rs = [r for r in range(2, isqrt(x) + 1) if x % (r*r) == 0
              and len(divs(r)) == 2]
        if not rs:
            continue
        for g in range(2, q):
            lg = {pow(g, j, q): j for j in range(q-1)}
            if len(lg) == q-1:
                break
        for count in range(1, len(rs)+1):
            for axes in combinations(rs, count):
                R = prod(axes)**2
                for side in (0, 1):
                    ds = divs(x // R)
                    if side:
                        ds += [p*a for a in ds]
                    if opposite(p, 4, x, ds, q):
                        continue
                    w = []
                    for j in range(1, q-1, 2):
                        ang = 2*pi*j/(q-1)
                        wt = prod((1+cos(ang*lg[r % q]))**2/1.5 for r in axes)
                        val = sum(cos(ang*(lg[a % q]-lg[b % q]))
                                  for a in ds for b in ds)/len(ds)**2
                        w.append((wt, wt*val))
                    for j in range(1, 8):
                        rho = 2**(-j)
                        if min(abs(t-rho) for t, _ in w) < 1e-8:
                            continue
                        low = [v for t, v in w if t > rho]
                        score = sum(low)*len(ds)/((q//2)*(1-rho))
                        if 1e-5 < score < .95 and len(low) < q//2:
                            full = divs(x)
                            if side:
                                full += [p*a for a in full]
                            pair = opposite(p, 4, x, full, q)
                            assert pair
                            return q, axes, side, x//R, len(ds), len(low), rho, round(score, 6), pair
    return None


def parity_test():
    # Second-pass check. First compute (25) from its exact Laurent
    # coefficients, for all ratios and all partitions of the two axes.
    q, axes = 4283, (3, 7)
    d = len(axes)
    h = 3*d
    lam = F(2*h+1, 2*h+2)
    gamma = (1-lam) * F(h, h+1)**d / (1+lam)
    assert len(divs(q)) == 2 and q % 8 == 3
    assert .57*log(5) + 4/64 < .981
    assert 1 + .004*64 + .57*log(.103) < 0 and .008 + .57*log(.612) < 0

    def coeff(j, r):
        return F(comb(2*j, j-abs(r)), comb(2*j, j)) if abs(r) <= j else 0

    powers = {}
    for v in product(range(-2*h, 2*h+1), repeat=d):
        g = prod(pow(l, r, q) for l, r in zip(axes, v)) % q
        assert g not in powers and q-g not in powers  # (21), by differences
        powers[g] = v
    cases = [(1777441, 21211, 1), (44241961, 526741, 2)]
    for p, s, r in cases:
        x = prod(axes)*s
        assert p % 840 == 1 and len(divs(p)) == len(divs(s)) == 2
        assert 4*x == p+q and pow(p, q//2, q) == q-1
        assert (s*3**r*7+1) % q == 0
        assert bool(opposite(p, 4, x, divs(x), q)) == (r == 1)
        ds = divs(x)
        assert bool(opposite(p, 4, x, ds + [p*a for a in ds], q)) == (r == 1)
    for mask in product((0, 1), repeat=d):
        kernel, targets = {}, set()
        for g, v in powers.items():
            a = prod(coeff(h, r) for r in v)
            b = prod(coeff(2*h, r)*(lam if r and use else 1)
                     for r, use in zip(v, mask))
            kernel[g] = (a+lam*b)/(1+lam)
            kernel[q-g] = (-a+lam*b)/(1+lam)
            if all(abs(r) <= use for r, use in zip(v, mask)):
                targets.add(q-g)
        assert kernel[1] == 1 and all(kernel[g] <= -gamma for g in targets)
        assert all(v >= 0 for g, v in kernel.items() if g not in targets)
        for p, s, r in cases:
            ds = divs((p+q)//4 // prod(l**b for l, b in zip(axes, mask)))
            assert any(kernel.get(a*pow(b, -1, q) % q, 0) < 0
                       for a in ds for b in ds) == (r == 1)
    # Independently evaluate (25) from the character side (floating).
    # Last mask is the full reserve. Only the two chosen ratios and 1.
    for base in range(2, q):
        lg = {pow(base, j, q): j for j in range(q-1)}
        if len(lg) == q-1:
            break
    labels = [1] + [s % q for p, s, r in cases]
    full = [0.0]*len(labels)
    kept = [0.0]*len(labels)
    overlap = [0.0]*len(cases)
    count = 0
    for j in range(q-1):
        angle = 2*pi*j/(q-1)
        terms = [1+cos(angle*lg[l]) for l in axes]
        if j:
            avg = 1 - (-1)**j * prod((2*u-1)/3 for u in terms)
            for i, g in enumerate(labels[1:]):
                overlap[i] += avg*(1+cos(angle*lg[g]))/(2*(q-1))
        if j % 2:
            val = prod((2*u)**h/comb(2*h, h) for u in terms)
            take = val > gamma/32
        else:
            even = prod(float(lam)*(2*u)**(2*h)/comb(4*h, 2*h)
                        + float(1-lam) for u in terms)
            val = float(lam)*even
            take = even > float(lam**d * gamma/32)
        count += take
        for i, g in enumerate(labels):
            term = val*cos(angle*lg[g])/float((q//2)*(1+lam))
            full[i] += term
            if take:
                kept[i] += term
    assert max(abs(kernel[g]-v) for g, v in zip(labels, full)) < 1e-9
    assert 0 < 1-kept[0] < gamma/32
    assert abs(overlap[0]-4/9) < 1e-9 and abs(overlap[1]-1/2) < 1e-9
    print('q, axes, gamma, exact K(1), K(hit), K(overspend), retained by (26)')
    print(q, axes, gamma, *(kernel[g] for g in labels), count)


def main():
    star = screen('star_prime_zeros')
    eight = screen('r8_zeros_1e10')
    print('n m firstII firstEither (k<=511 or k<=2n if smaller; whole n-block)')
    for n in [9, 25, 49, 4545, 17401609, 3361] + star:
        print(n, 4, *first(n, 4, 2*n if n == 4545 else 511))
    for n in [11, 17, 131, 241] + eight + [6955940568721]:
        print(n, 8, *first(n, 8, 511))
    print('p: q, axes, use p, x/R, tau, retained, rho, score, exact hit')
    for n in star + [3361, 87481, 944329, 1915201, 5410441]:
        print(n, compress(n, 301))
    parity_test()


if __name__ == '__main__':
    main()
