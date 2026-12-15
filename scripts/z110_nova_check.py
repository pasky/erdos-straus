#!/usr/bin/env python3
"""z110 NOVA: replay of the elementary equivalences and lemmas of notes/z110/NOVA.md.

Usage: uv run --offline --no-project python scripts/z110_nova_check.py [PMAX=400]
Exits non-zero on any mismatch.  Pure integer arithmetic, < 1 GB, a few seconds for PMAX=400.

Checks, for every prime 5 <= p < PMAX:
  (S)  the complete brute-force solution sets of each type == the parametrised sets
         II: a+b+pc=4dabc -> {dab, pdbc, pdac};   I: pa+pb+c=4dabc -> {dbc, dac, pdab}
  (N)  existence of each type  ==  normal forms
         II: exists a,c,d>=1 with (4acd-1) | (a+pc)
         I : exists a,c,d>=1 with m=4acd-p>0 and m | (c+pa)
  (M)  "next multiple" forms
         II: exists coprime a,b with r=(-p mod 4ab), r>0, r | a+b
         I : exists a,d with r=(-p mod 4ad) (+4ad*j), r | 4a^2 d+1
  (RD) II with square-normalised level (e=1) <=> p+c = n^2-g^2, c|n, n=g mod 2 (then c=-p mod 4)
       and each such (g,n,c) gives a Pell unit X^2-(p+g^2)Y^2=1 with X=nY-1, Y=2n/c
  (P)  pentagon: every (u,v,w) with uvw=p+u+v gives the 5-cycle relations
  (A)  reciprocity bit: p=1 mod 4, m=3 mod 4, odd prime l | (p+m)/4, l not dividing m  =>  (l/m)=(l/p)
  (B)  prime modulus: for prime m=3 mod 4, -1 in <primes of k> mod m  <=>  some prime of k is a QNR mod m
  (F1) odd squares n=N^2 (N<=301): all primes of (n+m)/4 have symbol +1 mod m;  (F2) no OPC window at 8/11, 8/17, 8/131, 8/241
  (C)  half-group criterion: (m/p)=-1, l | k prime with (l/m)=-1, L = l-free part of k, and the ratio set of L
       covers ker(Jacobi_m)  =>  Type II solution at x=k
"""
import sys
from math import gcd, isqrt

def is_prime(n):
    if n < 2: return False
    i = 2
    while i * i <= n:
        if n % i == 0: return False
        i += 1
    return True

def jacobi(a, n):
    assert n > 0 and n % 2 == 1
    a %= n; r = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5): r = -r
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3: r = -r
        a %= n
    return r if n == 1 else 0

def divisors(n):
    ds = [d for d in range(1, isqrt(n) + 1) if n % d == 0]
    return sorted(set(ds + [n // d for d in ds]))

def prime_factors(n):
    out = []; d = 2
    while d * d <= n:
        while n % d == 0:
            out.append(d); n //= d
        d += 1
    if n > 1: out.append(n)
    return out

def brute_types(p):
    """complete search x<=y<=z; returns (set of Type I triples, set of Type II triples)."""
    out = (set(), set())
    for x in range(p // 4 + 1, 3 * p // 4 + 1):
        num, den = 4 * x - p, p * x          # num/den = 1/y+1/z
        if num <= 0: continue
        y = den // num + 1
        while num * y <= 2 * den:
            a, b = num * y - den, den * y    # 1/z = a/b
            if a > 0 and b % a == 0:
                z = b // a
                k = sum(1 for t in (x, y, z) if t % p == 0)
                assert k in (1, 2)
                out[k - 1].add(tuple(sorted((x, y, z))))
            y += 1
    return out

def param_II(p):
    """all triples from a+b+pc=4dabc  (s=4abd-p>0, s | a+b, c=(a+b)/s): {dab, pdbc, pdac}"""
    out = set()
    for a in range(1, 3 * p // 4 + 1):
        for b in range(a, 3 * p // (4 * a) + 1):
            for d in range(p // (4 * a * b) + 1, 3 * p // (4 * a * b) + 1):
                s = 4 * a * b * d - p
                if s > 0 and (a + b) % s == 0:
                    c = (a + b) // s
                    out.add(tuple(sorted((d * a * b, p * d * b * c, p * d * a * c))))
    return out

def param_I(p):
    """all triples from pa+pb+c=4dabc  (4dab-1=ps, s | a+b, c=(a+b)/s): {dbc, dac, pdab}"""
    out = set()
    for a in range(1, 3 * p // 4 + 1):
        for d in range(1, 3 * p // (4 * a) + 1):
            for s in divisors(4 * d * a * a + 1):
                if (p * s + 1) % (4 * d * a): continue
                b = (p * s + 1) // (4 * d * a)
                if (a + b) % s: continue
                c = (a + b) // s
                t = (d * b * c, d * a * c, p * d * a * b)
                assert 4 * t[0] * t[1] * t[2] == p * (t[0] * t[1] + t[0] * t[2] + t[1] * t[2])
                out.add(tuple(sorted(t)))
    return out

def nf_II(p):
    # (4acd-1) | (a+pc);  with j=acd: 4j-1 <= a+pc
    for c in range(1, p + 2):
        for a in range(1, p + 2):
            d = 1
            while 4 * a * c * d - 1 <= a + p * c:
                if (a + p * c) % (4 * a * c * d - 1) == 0: return True
                d += 1
    return False

def nf_I(p):
    # m=4acd-p>0, m | c+pa ; then m | 4a^2 d+1 so a,d bounded via k=acd<=p^2 scan (small p only)
    for a in range(1, p + 2):
        for c in range(1, p + 2):
            d = p // (4 * a * c) + 1
            while 4 * a * c * d - p <= c + p * a:
                m = 4 * a * c * d - p
                if m > 0 and (c + p * a) % m == 0: return True
                d += 1
    return False

def nm_II(p):
    for a in range(1, p + 2):
        for b in range(a, p * p):
            if 4 * a * b - (a + b) > p: break
            if gcd(a, b) != 1: continue
            r = (-p) % (4 * a * b)
            if r and (a + b) % r == 0: return True
    return False

def nm_I(p):
    for a in range(1, p + 2):
        for d in range(1, p + 2):
            M, N = 4 * a * d, 4 * a * a * d + 1
            r = (-p) % M
            while r <= N:
                if r and N % r == 0: return True
                r += M
    return False

def rd_II1(p):
    """triples (g,n,c): p+c=n^2-g^2, c|n, n=g mod 2 ; equivalently pf+b+d=4fbd"""
    sols = set()
    for c in range((-p) % 4, p + 5, 4):
        if c == 0: continue
        N = p + c
        if N % 4: continue
        K = N // 4
        for b in divisors(K):
            d = K // b
            if b > d: break
            n, g = b + d, d - b
            if n % c == 0: sols.add((g, n, c))
    return sols

def direct_II1(p):
    sols = set()
    for b in range(1, p + 2):
        for d in range(b, p + 2):
            if 4 * b * d - (b + d) > p: break
            s = 4 * b * d - p
            if s > 0 and (b + d) % s == 0: sols.add((d - b, b + d, s))
    return sols

def main():
    PMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 400
    nprimes = nI = nII = npent = nrd = nsol = 0
    for p in range(5, PMAX):
        if not is_prime(p): continue
        nprimes += 1
        SI, SII = brute_types(p)
        assert SI or SII, p
        assert SI == param_I(p), ("param I", p, SI ^ param_I(p))
        assert SII == param_II(p), ("param II", p, SII ^ param_II(p))
        bI, bII = bool(SI), bool(SII)
        assert (bI, bII) == (nf_I(p), nf_II(p)), ("normal form", p)
        assert (bI, bII) == (nm_I(p), nm_II(p)), ("next multiple", p)
        nI += bI; nII += bII; nsol += len(SI) + len(SII)
        # (RD)
        A, B = rd_II1(p), direct_II1(p)
        assert A == B, ("RD", p, A ^ B)
        for (g, n, c) in A:
            assert c % 4 == (-p) % 4 and (n - g) % 2 == 0
            Y = 2 * n // c; X = n * Y - 1; D = p + g * g
            assert X * X - D * Y * Y == 1, ("Pell", p, g, n, c)
            nrd += 1
        # (P) pentagon
        for u in range(1, p + 3):
            for v in range(u, p + 3):
                if (p + u + v) % (u * v) == 0:
                    w = (p + u + v) // (u * v)
                    t, s = (v + p) // u, (u + p) // v
                    assert u * t == v + p and v * s == u + p
                    assert v * w == t + 1 and t * s == p * w + 1 and w * u == s + 1
                    assert (s + 1) % u == 0 and (p + u) % s == 0 and w == (s + 1) // u   # u | s+1, s | p+u
                    for (uu, vv) in ((u, v), (v, u)):
                        if w % 4 == 0:      # Type II, c=1: (a,b,d)=(u,v,w/4)
                            d = w // 4
                            assert tuple(sorted((d * uu * vv, p * d * vv, p * d * uu))) in SII
                        if uu % 4 == 0:     # Type II, a=1: (b,c,d)=(vw-1,w,u/4)
                            d = uu // 4; b = vv * w - 1
                            assert tuple(sorted((d * b, p * d * b * w, p * d * w))) in SII
                    npent += 1
    # (A),(B),(C)
    nA = nB = nC = 0
    for p in range(5, 4000):
        if p % 4 != 1 or not is_prime(p): continue
        for m in range(3, 200, 4):
            if gcd(m, p) != 1: continue
            k = (p + m) // 4
            pf = prime_factors(k)
            for l in set(pf):
                if l == 2:
                    assert jacobi(2, m) == jacobi(2, p), ("A2", p, m)   # m = -p mod 8 when k is even
                    continue
                if m % l == 0: continue
                assert jacobi(l, m) == jacobi(l, p), ("A", p, m, l); nA += 1
            if is_prime(m) and gcd(k, m) == 1:
                gen = {1}; frontier = [1]
                gens = set(q % m for q in pf)
                while frontier:
                    x = frontier.pop()
                    for q in gens:
                        y = x * q % m
                        if y not in gen: gen.add(y); frontier.append(y)
                assert ((m - 1) in gen) == any(jacobi(q, m) == -1 for q in gens), ("B", p, m); nB += 1
            if jacobi(m, p) == -1 and gcd(k, m) == 1 and m < 60:
                # (m/p)=-1 forces a prime l | k with (l/m)=-1 (Lemma A + (k/m)=(m/p)); L = l-free part of k
                bad = [l for l in set(pf) if jacobi(l, m) == -1]
                assert bad, ("C0", p, m)
                ker = set(x for x in range(1, m) if gcd(x, m) == 1 and jacobi(x, m) == 1)
                for l in bad:
                    L = k
                    while L % l == 0: L //= l
                    ds = divisors(L)
                    pairs = [(a, b) for a in ds for b in ds if gcd(a, b) == 1 and L % (a * b) == 0]
                    R = set(a * pow(b, -1, m) % m for a, b in pairs)
                    if ker <= R:
                        hit = [(l * a, b) for a, b in pairs if (l * a + b) % m == 0]
                        assert hit, ("C", p, m, l)
                        a, b = hit[0]
                        f = (a + b) // m
                        y, z = p * k * f // a, p * k * f // b
                        assert (p * k * f) % a == 0 and (p * k * f) % b == 0
                        assert 4 * k * y * z == p * (k * y + k * z + y * z), ("C sol", p, m)
                        nC += 1
    # F1: odd squares n=N^2: every prime of k=(n+m)/4 has Jacobi symbol +1 mod m, so Lemma C never applies
    nF1 = 0
    for N in range(3, 302, 2):
        n = N * N
        for m in range(3, 200, 4):
            if gcd(m, N) != 1: continue
            k = (n + m) // 4
            for l in set(prime_factors(k)):
                assert jacobi(l, m) == 1, ("F1", N, m, l)
            assert jacobi(m, n) == 1
            nF1 += 1
    # F2: numerator 8 at 11, 17, 131, 241 (no solutions exist): the hypothesis of Lemma C holds at no window m=8k-p
    nF2 = 0
    for p in (11, 17, 131, 241):
        for k in range(p // 8 + 1, p):
            m = 8 * k - p
            if m % 4 != 3 or gcd(k, m) != 1: continue
            pf = prime_factors(k)
            ker = set(x for x in range(1, m) if gcd(x, m) == 1 and jacobi(x, m) == 1)
            for l in set(pf):
                if jacobi(l, m) != -1: continue
                L = k
                while L % l == 0: L //= l
                ds = divisors(L)
                R = set(a * pow(b, -1, m) % m for a in ds for b in ds if gcd(a, b) == 1 and L % (a * b) == 0)
                assert not (ker <= R), ("F2", p, k, m, l)
            nF2 += 1
    # Mordell: every prime p=1 (4) outside the six classes has an OPC window in {3,7,15}
    def opc(p, m):
        k = (p + m) // 4
        if gcd(k, m) != 1: return False
        ker = set(x for x in range(1, m) if gcd(x, m) == 1 and jacobi(x, m) == 1)
        for l in set(prime_factors(k)):
            if jacobi(l, m) != -1: continue
            L = k
            while L % l == 0: L //= l
            ds = divisors(L)
            R = set(a * pow(b, -1, m) % m for a in ds for b in ds if gcd(a, b) == 1 and L % (a * b) == 0)
            if ker <= R: return True
        return False
    nMo = 0
    for p in range(5, 20000, 4):
        if not is_prime(p): continue
        if p % 3 == 2 or p % 8 == 5 or p % 5 == 2: assert opc(p, 3), ("Remark m=3", p); nMo += 1
        if p % 8 == 1 and (jacobi(p, 7) == -1 or p % 5 == 3): assert opc(p, 7), ("Remark m=7", p); nMo += 1
        if p % 840 not in (1, 121, 169, 289, 361, 529): assert opc(p, 3) or opc(p, 7), ("Remark non-Mordell", p)
    print(f"Remark of section 2: {nMo} proved-case instances with p < 20000 verified; all non-Mordell primes have OPC at 3 or 7")
    print(f"F1 windows at odd squares: {nF1} (no symbol -1); F2 windows at 8/11, 8/17, 8/131, 8/241: {nF2} (no OPC)")
    print(f"primes checked: {nprimes} (5 <= p < {PMAX}); with Type I: {nI}; with Type II: {nII}; solutions matched: {nsol}")
    print(f"pentagon triples checked: {npent}; RD/Pell triples checked: {nrd}")
    print(f"Lemma A instances: {nA}; Lemma B instances: {nB}; Lemma C hits verified: {nC}")
    print("ALL CHECKS PASSED")

if __name__ == "__main__":
    main()
