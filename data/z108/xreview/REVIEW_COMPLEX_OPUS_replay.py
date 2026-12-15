"""Independent reviewer replay for notes/z108/COMPLEX.md (Opus). Standard library only.
Jacobi via factorization + Euler criterion (no reciprocity algorithm)."""
from math import gcd, isqrt, log
from collections import Counter
import sys

def factor(n):
    f, p = {}, 2
    while p * p <= n:
        while n % p == 0:
            f[p] = f.get(p, 0) + 1; n //= p
        p += 1
    if n > 1: f[n] = f.get(n, 0) + 1
    return f

def leg(a, p):
    a %= p
    if a == 0: return 0
    return 1 if pow(a, (p - 1) // 2, p) == 1 else -1

def jac(a, n):
    s = 1
    for p, e in factor(n).items():
        s *= leg(a, p) ** e
    return s

def triples(n):
    # independent enumeration: loop x<=y, solve z
    out = []
    for x in range(n // 4 + 1, 3 * n // 4 + 1):
        num0, den0 = 4 * x - n, n * x          # remaining = num0/den0 = 1/y+1/z
        ylo = max(x, -(-den0 // num0))
        yhi = 2 * den0 // num0
        for y in range(ylo, yhi + 1):
            num = num0 * y - den0; den = den0 * y
            if num > 0 and den % num == 0:
                z = den // num
                if z >= y: out.append((x, y, z))
    return out

def decode(n, xyz):
    """Return ('factor',g) or ('cert',t,d,r) per COMPLEX §2/§2.1 with x smallest unit."""
    x, y, z = xyz
    assert 4 * x * y * z == n * (x * y + x * z + y * z)
    for w in xyz:
        g = gcd(w, n)
        if 1 < g < n: return ('factor', g)
    units = [w for w in xyz if gcd(w, n) == 1]
    mult = [w // n for w in xyz if w % n == 0]
    assert len(units) in (1, 2) and len(units) + len(mult) == 3
    if len(units) == 1:
        (u,) = units; Y, Z = mult; g = gcd(Y, Z); a, b = Y // g, Z // g
        d = 4 * u - n; t = a * b; r = a % d; xs = u
    else:
        u1, u2 = sorted(units); (Zm,) = mult; g = gcd(u1, u2); a, b = u1 // g, u2 // g
        assert Zm % (a * b) == 0; c = Zm // (a * b); assert g % c == 0; k = g // c
        d = 4 * u1 - n; t = c; r = n * pow(2 * k, -1, d) % d; xs = u1
    return ('cert', t, d, r, xs)

def check_cert(n, t, d, r, xs):
    assert d > 0 and d % 4 == 3 and (d + n) % (4 * t) == 0 and gcd(d, t) == 1
    assert (r * r + t) % d == 0
    assert xs % t == 0 and d == 4 * xs - n and t <= 3 * n // 4 and d <= 2 * n
    assert jac(t, n) == -1          # consequence via (1)
    assert jac(-t, d) == 1

def main(N):
    C = Counter()
    for n in range(5, N + 1, 4):
        sq = isqrt(n) ** 2 == n
        T = triples(n)
        assert T
        for xyz in T:
            res = decode(n, xyz)
            if res[0] == 'factor':
                C['factor'] += 1
            else:
                assert not sq, (n, xyz)
                check_cert(n, *res[1:]); C['cert'] += 1
    print('n=1 mod 4 <=', N, dict(C))
    if N == 501: return
    # law (1): d = +-n mod 4t => J(t,d)=J(t,n), all odd d,n<=301, t<=40
    cnt = 0
    for t in range(1, 41):
        for n in range(1, 302, 2):
            for d in range(1, 302, 2):
                if (d - n) % (4 * t) == 0 or (d + n) % (4 * t) == 0:
                    assert jac(t, d) == jac(t, n), (t, d, n); cnt += 1
    print('law (1) instances', cnt)
    # law (1) fails if 4t replaced by 2t or t (necessity of the modulus): count counterexamples
    bad = sum(1 for t in range(1, 41) for n in range(1, 302, 2) for d in range(1, 302, 2)
              if (d + n) % (2 * t) == 0 and jac(t, d) != jac(t, n))
    print('weakened modulus 2t, -sign: counterexamples', bad)
    # (★) identity
    for u in range(1, 6):
        for d in range(3, 200, 2):
            if (d + 1) % (4 * u): continue
            C_ = (d + 1) // (4 * u)
            for v in range(1, 50):
                p = d * v - u
                if p < 2: continue
                x, y, z = u * v * C_, p * v * C_, p * u * C_
                assert 4 * x * y * z == p * (x * y + x * z + y * z)
    print('(★) identity ok')
    # Pell path H(h): endpoints of forward graph = solutions of H(h)
    def S(x, y): return 3 * x + 4 * y, 2 * x + 3 * y
    def T(x, y): return 3 * x - 4 * y, 3 * y - 2 * x
    sols = [(1, 0)]
    while sols[-1][0] < 10 ** 7: sols.append(S(*sols[-1]))
    for h in range(3, 4000):
        V = [(x, y) for x, y in sols if 1 <= x <= h and 0 <= y <= h]
        Vs = set(V)
        sinks = [v for v in V if S(*v) not in Vs]
        H = [v for v in V if 3 * v[0] + 4 * v[1] > h]
        assert sinks == H and len(H) == 1
        for v in V:
            if v != (1, 0):
                assert T(*v) in Vs and S(*T(*v)) == v and T(*v)[0] < v[0]
    # also all Pell solutions with x <= 2000 are in sols (completeness)
    ps = {(x, y) for x in range(1, 2001) for y in range(0, 2001) if x * x - 2 * y * y == 1}
    assert ps == {v for v in sols if v[0] <= 2000}
    print('Pell path ok h<4000')
    # §2.2 short certificate existence at primes p=1 mod 4 with d<=2p: least d
    worst = 0
    for p in range(5, 200001, 4):
        if len(factor(p)) != 1 or factor(p).get(p) != 1: continue
        found = None
        for d in range(3, 2 * p + 1, 4):
            if (p + d) % 4: continue
            xx = (p + d) // 4
            for t in divisors(xx):
                if gcd(t, d) == 1 and jac(-t, d) == 1 and all(leg(-t, q) != -1 for q in factor(d)):
                    # -t square mod d: need -t QR mod each prime power of d (gcd=1)
                    found = d; break
            if found: break
        assert found, p
        worst = max(worst, found)
    print('primes 1 mod 4 <= 2e5: max least first-side d =', worst)

def divisors(m):
    ds = [1]
    for p, e in factor(m).items():
        ds = [x * p ** k for x in ds for k in range(e + 1)]
    return ds

if __name__ == '__main__':
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 601)
