"""Independent replay for the INVERT (a5e62a4c6) hostile review.  Pure integer arithmetic.

Checks
 1. Section 5 control at h=4, p=1153, A:B=17:46, j=3, s=5, k=63, l=7 and the 4/1153 identity.
 2. F2: 8/131 and 8/241 have no 3-term unit-fraction decomposition (brute force).
 3. Exhaustive small panel of the arithmetic set (1): for each (h,p), coprime A,B, N=A+B<=NMAX,
    AB>=c N^2, p-units, the coefficient k_j at order j is the unique residue -p^{-j} mod hAB if it is
    <=N, divides N and is prime to p.  Then
    (a) every additive relation r+t=u+1 among supported orders (j<=J) has hAB | p k_r k_t + k_u and the
        exact output bound k_u <= h*E*d_r (E quotient, d_r=N/k_r) from section 2;
    (b) every triple j<s<r<=J of supported orders obeys the explicit form of (3):
        N <= max(2p^{a-}/(hc'), 2p^{b-}/(hc'), sqrt(8)(hc')^{-3/2} p^{a+ + b+/2}),  c'=AB/N^2;
    (c) every dyadic pair (j,2j-1) satisfies (4) C AB = p N^2 + l d^2 with C>4p and (5).
 4. Relaxed Pell count: number of reduced ratios with N<=X, AB>=cN^2, k,l|N, hAB | p k^2 + l
    (no order needed), per dyadic shell of N, to see O(1) per shell (i.e. O(log X) total).
"""
import math, sys
from fractions import Fraction


def isprime(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True


def divisors(n):
    out = []
    i = 1
    while i * i <= n:
        if n % i == 0:
            out.append(i)
            if i * i != n:
                out.append(n // i)
        i += 1
    return out


def control():
    h, p, A, B, j, s, k, l = 4, 1153, 17, 46, 3, 5, 63, 7
    N = A + B
    Q = h * A * B
    assert isprime(p) and math.gcd(A, B) == 1 and N % k == 0 and N % l == 0
    assert all(x % p for x in (A, B, N, k, l))
    assert (1 + k * p**j) % Q == 0 and (1 + l * p**s) % Q == 0
    assert pow(p, 3, Q) == 993 and pow(p, 5, Q) == 2681 and Q == 3128
    assert (1 + k * p) % Q != 0 and (1 + l * p) % Q != 0
    d = N // k
    E, r = divmod(p * k * k + l, Q)
    assert r == 0
    C = h * E * d * d
    F = C - 4 * p
    D = C * F
    assert C == 5852 and D == 7256480 and math.isqrt(D) ** 2 != D
    assert C * A * B == p * N * N + l * d * d
    assert (F * N) ** 2 - D * (A - B) ** 2 == 4 * F * l * d * d
    assert Fraction(1, 289) + Fraction(1, 6 * 17 * p) + Fraction(1, 6 * 289 * p) == Fraction(4, p)
    print("control OK: E=%d d=%d C=%d F=%d D=%d" % (E, d, C, F, D))


def es_solvable(h, n):
    t = Fraction(h, n)
    x = n // h + 1  # smallest x with 1/x < t
    while Fraction(3, x) >= t:
        r1 = t - Fraction(1, x)
        y = max(x, r1.denominator // r1.numerator + 1)  # 1/y < r1
        while Fraction(2, y) >= r1:
            r2 = r1 - Fraction(1, y)
            if r2.numerator == 1 and r2.denominator >= y:
                return (x, y, r2.denominator)
            y += 1
        x += 1
    return None


def panel(h, p, NMAX, J, cmin):
    rel = tri = dy = 0
    worst = 0.0
    for N in range(2, NMAX + 1):
        if N % p == 0:
            continue
        divs = [k for k in divisors(N) if k % p]
        for A in range(1, N):
            B = N - A
            if math.gcd(A, B) != 1 or A % p == 0 or B % p == 0 or A * B < cmin * N * N:
                continue
            Q = h * A * B
            pinv = pow(p, -1, Q)
            kj = {}
            x = 1
            for j in range(1, J + 1):
                x = x * pinv % Q
                k = (-x) % Q
                if k <= N and N % k == 0 and k % p:
                    kj[j] = k
            if not kj:
                continue
            cp = A * B / (N * N)
            js = sorted(kj)
            S = set(js)
            # (a) additive relations
            for r in js:
                for t in js:
                    if t < r:
                        continue
                    u = r + t - 1
                    if u in S:
                        kr, kt, ku = kj[r], kj[t], kj[u]
                        num = p * kr * kt + ku
                        assert num % Q == 0, (h, p, A, B, r, t)
                        E = num // Q
                        assert ku <= h * E * (N // kr), (h, p, A, B, r, t)
                        rel += 1
            # (b) timing inequality (3)
            for i1 in range(len(js)):
                for i2 in range(i1 + 1, len(js)):
                    for i3 in range(i2 + 1, len(js)):
                        j, s, r = js[i1], js[i2], js[i3]
                        a, b = 2 * j - s, 2 * s - r
                        ap, am, bp, bm = max(a, 0), max(-a, 0), max(b, 0), max(-b, 0)
                        assert (p**ap * kj[j] ** 2 + p**am * kj[s]) % Q == 0
                        assert (p**bp * kj[s] ** 2 + p**bm * kj[r]) % Q == 0
                        bound = max(2 * p**am / (h * cp), 2 * p**bm / (h * cp),
                                    math.sqrt(8) * (h * cp) ** -1.5 * p ** (ap + bp / 2))
                        assert N <= bound * (1 + 1e-9), (h, p, A, B, j, s, r)
                        worst = max(worst, N / bound)
                        tri += 1
            # (c) dyadic pairs
            for j in js:
                s = 2 * j - 1
                if s in S and s > j:
                    k, l = kj[j], kj[s]
                    d = N // k
                    E, rr = divmod(p * k * k + l, Q)
                    assert rr == 0
                    C = h * E * d * d
                    assert C * A * B == p * N * N + l * d * d and C > 4 * p
                    F = C - 4 * p
                    assert (F * N) ** 2 - C * F * (A - B) ** 2 == 4 * F * l * d * d
                    dy += 1
    return rel, tri, dy, worst


def relaxed_count(h, p, X, cmin):
    """Reduced ratios with hAB | p k^2 + l, k,l | N (both prime to p), per dyadic shell of N."""
    shells = {}
    params = set()
    for N in range(2, X + 1):
        if N % p == 0:
            continue
        divs = [k for k in divisors(N) if k % p]
        for A in range(1, N):
            B = N - A
            if math.gcd(A, B) != 1 or A % p == 0 or B % p == 0 or A * B < cmin * N * N:
                continue
            Q = h * A * B
            for k in divs:
                l = (-p * k * k) % Q
                if 1 <= l <= N and N % l == 0 and l % p:
                    sh = N.bit_length()
                    shells[sh] = shells.get(sh, 0) + 1
                    d = N // k
                    E = (p * k * k + l) // Q
                    if N > 64:
                        params.add((d, E, l))
                    break
    return shells, params


if __name__ == "__main__":
    control()
    for n in (131, 241):
        assert es_solvable(8, n) is None, n
    assert es_solvable(8, 11) is None and es_solvable(8, 13) is not None and es_solvable(4, 1153)
    print("F2: 8/131, 8/241 have no solution (brute force); sanity 8/13 solvable")
    NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 120
    J = int(sys.argv[2]) if len(sys.argv) > 2 else 60
    for h in (4, 8):
        for p in (5, 7, 11, 13, 131, 241):
            print("panel h=%d p=%d:" % (h, p), panel(h, p, NMAX, J, 0.02))
    X = int(sys.argv[3]) if len(sys.argv) > 3 else 600
    for h, p in ((4, 5), (4, 13), (8, 131)):
        sh, pa = relaxed_count(h, p, X, 0.05)
        print("relaxed h=%d p=%d shells(bitlen:count)=%s params(N>64)=%s" % (h, p, sorted(sh.items()), sorted(pa)[:12]))
