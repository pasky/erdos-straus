#!/usr/bin/env python3
"""z84 lane 8 -- replay checks for notes/z84/EGYPT_DESCENT.md.

  tower   : Theorem T (dyadic tower).  For every odd n <= NMAX (primes, squares, composites), by exhaustive enumeration of
            the 4-term representations of M/n:
              N4(n)   = #ordered (x1..x4), sum 1/xi = 4/n        is ODD
              W(n)    = #ordered (x,y,z), 1/x+1/y+2/z = 4/n      is ODD, W_even(n) = #ordered ES solutions
              N4_8(n) = #ordered 4-term representations of 8/n   is EVEN
              N4(p) = 0 (mod 3) for primes p = 1 (4)
  legendre: Lemma Q on a solution file of z84_egypt_descent_enum: for every line
              Type II (a,b,c,d): (ab/p) = -1, (d/p) = -(m/p), (x/p) = (m/p)   [m = 4abd - p, x = abd]
              Type I  (a,b,d,e): (ab/p) = -1, (d/p) = -1
  satur   : box-vs-group census on a solution file: for each solution the smallest denominator x, m = 4x - p,
            box = 3*tau(x^2) = |DivBox(px)|, group = phi(m); a solution is SATURATED if box >= group/2 (the pigeonhole
            regime).  Reports the primes with no saturated solution.
  slices  : Proposition 6 on a solution file: for every prime p of the file and all 1 <= i, j, D <= 6 (< p)
              (a) #TypeII{a=j,c=i} = #{delta | p i + j : delta = -1 (mod 4ij), b=(pi+j)/delta > j, gcd(b,j)=1}
              (b) #TypeI {a=i,e=j} = #{delta | p i + j : delta = -p (mod 4ij), b > i, gcd(b,i)=1}
              (c) if gcd(i,j)=1 and p = 1 (mod 4ij): both equal #{delta | p i + j : delta = -1 (mod 4ij)}
              (d) if p > 4D: #TypeII{a=1,d=D} = #{delta | p + 4D : delta = -1 (mod 4D)}; even if p = 1 (mod 4D), p+4D non-square
  mlist   : print the primes p <= PMAX with p mod 840 in {1,121,169,289,361,529} (input list for the enumerator).
Usage: z84_egypt_descent_check.py tower NMAX | legendre FILE | satur FILE | slices FILE | mlist PMAX
"""
import sys
import os
from collections import Counter, defaultdict
from math import factorial

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sympy import isprime, factorint, totient  # noqa: E402


def leg(a, p):
    a %= p
    return 0 if a == 0 else (1 if pow(a, (p - 1) // 2, p) == 1 else -1)


def ordered(nd):
    c = Counter(nd)
    r = factorial(len(nd))
    for v in c.values():
        r //= factorial(v)
    return r


def tower(nmax):
    from z84_egypt_descent_flipgraph import nodes_of
    bad = 0
    print("# n kind N4 N4mod2 N4mod3 W W_even(=ordered ES) W_odd N4_8 N4_8mod2")
    for n in range(3, nmax + 1, 2):
        N = nodes_of(n, 4)
        N4 = sum(ordered(nd) for nd in N)
        # W: ordered (x,y,z) with 1/x+1/y+2/z: nodes with a repeated value z (choose which value is the doubled one)
        W = We = 0
        for nd in N:
            c = Counter(nd)
            for z, mult in c.items():
                if mult >= 2:
                    rest = list(nd)
                    rest.remove(z)
                    rest.remove(z)
                    k = 1 if rest[0] == rest[1] else 2
                    W += k
                    if z % 2 == 0:
                        We += k
        N8 = sum(ordered(nd) for nd in nodes_of(n, 8))
        kind = "P" if isprime(n) else ("SQ" if int(round(n**0.5))**2 == n else "C")
        ok = (N4 % 2 == 1) and (W % 2 == 1) and (N8 % 2 == 0)
        if kind == "P" and n % 4 == 1 and n > 3:
            ok = ok and (N4 % 3 == 0) and ((W - We) % 2 == 1) and (We % 6 == 0)
        bad += (not ok)
        print(n, kind, N4, N4 % 2, N4 % 3, W, We, W - We, N8, N8 % 2, "" if ok else "FAIL")
    print("# tower check:", "ALL OK" if bad == 0 else f"{bad} FAILURES")


def legendre(fn):
    cnt = Counter()
    bad = 0
    for line in open(fn):
        p, t, A, B, C, D = map(int, line.split())
        if t == 2:
            m, x = 4 * A * B * D - p, A * B * D
            ok = leg(A * B, p) == -1 and leg(D, p) == -leg(m, p) and leg(x, p) == leg(m, p) and A < B
        else:
            ok = leg(A * B, p) == -1 and leg(C, p) == -1 and A < B
        cnt[t] += 1
        bad += (not ok)
    print(f"# legendre check on {fn}: Type I lines {cnt[1]}, Type II lines {cnt[2]}, violations {bad}")


def satur(fn):
    best = {}
    nsol = defaultdict(int)
    tau2 = {}
    for line in open(fn):
        p, t, A, B, C, D = map(int, line.split())
        x = A * B * D if t == 2 else A * C * D
        m = 4 * x - p
        if x not in tau2:
            r = 1
            for e in factorint(x).values():
                r *= 2 * e + 1
            tau2[x] = r
        box = 3 * tau2[x]
        ratio = int(totient(m)) / (2 * box)          # <= 1  <=> saturated (box >= phi(m)/2)
        nsol[p] += 1
        if p not in best or ratio < best[p][0]:
            best[p] = (ratio, t, x, m)
    uns = sorted(p for p in best if best[p][0] > 1)
    print(f"# satur census on {fn}: primes {len(best)}, with NO saturated solution: {len(uns)}")
    worst = max(best, key=lambda q: best[q][0])
    print(f"# worst prime: p={worst} best ratio phi(m)/(2*box)={best[worst][0]:.3f} (type, x, m)={best[worst][1:]}")
    mm = Counter(min(1000, best[q][3]) for q in best)
    print("# distribution of the modulus m of the best-ratio solution (m: #primes):", sorted(mm.items()))
    print("# first unsaturated primes (p, #solutions, best phi(m)/(2*box), type, x, m):")
    for p in uns[:25]:
        print(p, nsol[p], round(best[p][0], 2), *best[p][1:])
    hard = [409, 577, 2521, 3361, 5569, 9601, 21841, 23929, 76441, 83449, 102001, 329617, 712321, 1134241]
    print("# hard / (star)-zero primes present in file:")
    for p in hard:
        if p in best:
            print(p, nsol[p], round(best[p][0], 3), *best[p][1:])


def slices(fn):
    from math import gcd, isqrt
    from sympy import divisors
    II = defaultdict(int)
    I = defaultdict(int)
    IId = defaultdict(int)
    primes = set()
    for line in open(fn):
        p, t, A, B, C, D = map(int, line.split())
        primes.add(p)
        if t == 2:
            II[(p, A, C)] += 1          # (a, c)
            if A == 1:
                IId[(p, D)] += 1        # a = 1, d
        else:
            I[(p, A, D)] += 1           # (a, e)
    bad = tested = 0
    cnt = Counter()
    for p in sorted(primes):
        for i in range(1, 7):
            for j in range(1, 7):
                if max(i, j) >= p:
                    continue
                ds = divisors(p * i + j)
                md = 4 * i * j
                ra = sum(1 for dl in ds if dl % md == md - 1 and (p * i + j) // dl > j and gcd((p * i + j) // dl, j) == 1)
                rb = sum(1 for dl in ds if (dl + p) % md == 0 and (p * i + j) // dl > i and gcd((p * i + j) // dl, i) == 1)
                tested += 2
                ok = (II[(p, j, i)] == ra) and (I[(p, i, j)] == rb)
                cnt["a,b"] += 1
                if gcd(i, j) == 1 and p % md == 1:
                    rc = sum(1 for dl in ds if dl % md == md - 1)
                    ok = ok and ra == rc and rb == rc
                    cnt["c"] += 1
                bad += (not ok)
        for Dd in range(1, 7):
            if p > 4 * Dd:
                ds = divisors(p + 4 * Dd)
                rd = sum(1 for dl in ds if dl % (4 * Dd) == 4 * Dd - 1)
                ok = IId[(p, Dd)] == rd
                cnt["d"] += 1
                if p % (4 * Dd) == 1 and isqrt(p + 4 * Dd) ** 2 != p + 4 * Dd:
                    ok = ok and rd % 2 == 0
                    cnt["d-even"] += 1
                bad += (not ok)
    print(f"# slices check on {fn}: primes {len(primes)}, instances {dict(cnt)}, violations {bad}")


if __name__ == "__main__":
    if sys.argv[1] == "tower":
        tower(int(sys.argv[2]))
    elif sys.argv[1] == "mlist":
        from sympy import primerange
        for q in primerange(5, int(sys.argv[2]) + 1):
            if q % 840 in (1, 121, 169, 289, 361, 529):
                print(q)
    elif sys.argv[1] == "slices":
        slices(sys.argv[2])
    elif sys.argv[1] == "legendre":
        legendre(sys.argv[2])
    else:
        satur(sys.argv[2])
