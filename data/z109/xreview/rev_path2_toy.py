"""Independent reviewer toy replay of PATH §7 (pointwise criterion (5)-(6), jump (2)).

Not a replay of the analytic §§8-9.  Builds one pivot v=a -> x=2r -> y=a_c with a bank of K
primes L = 7 mod 8 (L > x), imposes the §8 CRT data p x = -1 mod L (not mod L^2),
p a_c = -1 mod r, v | p x + 1, p = 1 mod 8, finds a prime p, and checks:
  * (5) Z_L = 3L + x for every bank prime;
  * the (residue mod r, parity) DP count of odd subset products hitting -p/v mod r
    equals the brute-force count of subsets J with v*prod(J) = -p mod 8r;
  * that count >= 2^K/(4(r-1)) whenever (6) holds;
  * a sample of successful t gives an exact 4/p identity (dx, du, p d x u).
"""
from fractions import Fraction
from itertools import combinations
import cmath, random

random.seed(109)


def isprime(n):
    if n < 2:
        return False
    for q in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % q == 0:
            return n == q
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2; s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41):
        y = pow(a, d, n)
        if y in (1, n - 1):
            continue
        for _ in range(s - 1):
            y = y * y % n
            if y == n - 1:
                break
        else:
            return False
    return True


def crt(rs):
    x, m = 0, 1
    for a, n in rs:
        t = ((a - x) * pow(m, -1, n)) % n
        x += m * t; m *= n
    return x % m, m


def run(r, v, ac, K, brute):
    x = 2 * r
    assert r % 4 == 3 and v % 8 == 1 and ac % 8 == 1 and isprime(r) and isprime(v)
    bank = [L for L in range(x + 1, 10 ** 6) if L % 8 == 7 and isprime(L) and L != v][:K]
    rs = [(1, 8), ((-pow(x, -1, v)) % v, v), ((-pow(ac, -1, r)) % r, r)]
    for L in bank:
        rs.append(((-pow(x, -1, L)) % L, L))
    base, mod = crt(rs)
    # lift so that p x != -1 mod L^2 at every bank prime, then search a prime
    k = 1
    while True:
        p = base + k * mod
        k += 1
        if all((p * x + 1) % (L * L) for L in bank) and isprime(p):
            break
    assert (p * x + 1) % v == 0
    for L in bank:  # (5)
        assert pow(-p, -1, 4 * L) == 3 * L + x
    target = (-p * pow(v, -1, r)) % r
    # DP over (residue mod r, parity)
    cnt = {(1, 0): 1}
    for L in bank:
        new = dict(cnt)
        for (g, s), c in cnt.items():
            key = (g * L % r, s ^ 1)
            new[key] = new.get(key, 0) + c
        cnt = new
    dp = cnt.get((target, 1), 0)
    # (6) check
    worst = 0.0
    for gen in range(2, r):
        if all(pow(gen, (r - 1) // q, r) != 1 for q in range(2, r) if (r - 1) % q == 0 and isprime(q)):
            break
    dlog = {pow(gen, i, r): i for i in range(r - 1)}
    for j in range(1, r - 1):
        sm = sum(cmath.exp(2j * cmath.pi * j * dlog[L % r] / (r - 1)) for L in bank)
        worst = max(worst, abs(sm))
    six = worst <= K / 2 and 2 * (r - 1) * 0.75 ** (K / 2) <= 0.5
    if six:
        assert dp >= 2 ** K / (4 * (r - 1)), (dp, 2 ** K / (4 * (r - 1)))
    if brute:
        bf = 0
        for mask in range(1 << K):
            t = 1
            for i in range(K):
                if mask >> i & 1:
                    t *= bank[i]
            if (v * t + p) % (4 * x) == 0:
                bf += 1
                assert bin(mask).count('1') % 2 == 1
        assert bf == dp, (bf, dp)
    # sample successes: exact identity
    shown = 0
    for j in range(1, K + 1, 2):
        for J in combinations(bank, j):
            t = 1
            for L in J:
                t *= L
            if (v * t + p) % (4 * x) == 0:
                k_ = v * t
                assert (p * x + 1) % k_ == 0
                u, d = (p * x + 1) // k_, (p + k_) // (4 * x)
                assert 4 * d * x * u - p * (x + u) == 1
                assert Fraction(1, d * x) + Fraction(1, d * u) + Fraction(1, p * d * x * u) == Fraction(4, p)
                shown += 1
                if shown >= 5:
                    break
        if shown >= 5:
            break
    print(f"r={r} K={K} p~10^{len(str(p))-1} target={target} dp={dp} "
          f"bound={2**K/(4*(r-1)):.1f} max|charsum|={worst:.2f} (6)={six} brute={'ok' if brute else '-'} sols={shown}")


run(3, 17, 41, 16, True)
run(7, 17, 41, 16, True)
run(7, 17, 41, 26, False)
run(103, 137, 113, 60, False)
run(103, 137, 113, 70, False)
