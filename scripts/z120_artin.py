"""One-engine checks for notes/z120/ARTIN.md. Standard library only."""

from itertools import combinations
from math import cos, gcd, isqrt, pi, prod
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


if __name__ == '__main__':
    main()
