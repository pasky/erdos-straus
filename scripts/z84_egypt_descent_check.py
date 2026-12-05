#!/usr/bin/env python3
"""z84 lane 8 -- replay checks for notes/z84/EGYPT_DESCENT.md.  Every check exits non-zero on any violation.

  tower NMAX     : Theorem 3 (dyadic tower).  For every odd n, 3 <= n <= NMAX (primes, squares, composites), by exhaustive
                   enumeration of the 4-term representations of M/n:
                     N4(n)   = #ordered (x1..x4), sum 1/xi = 4/n        is ODD
                     W(n)    = #ordered (x,y,z), 1/x+1/y+2/z = 4/n      is ODD
                     W_even(n) is EVEN and equals the ordered ES count of the independent 3-term enumerator
                     N4_8(n) = #ordered 4-term representations of 8/n   is EVEN
                     N4(p) = 0 (mod 3), W_even(p) = 0 (mod 6) for primes p = 1 (4)
  legendre FILE  : Lemma 2 on a solution file of z84_egypt_descent_enum: for every line
                     Type II (a,b,c,d): (ab/p) = -1, (d/p) = -(m/p), (x/p) = (m/p)   [m = 4abd - p, x = abd]
                     Type I  (a,b,d,e): (ab/p) = -1, (d/p) = -1
  slices FILE    : Proposition 6 on a solution file: for every prime p of the file and all 1 <= i, j, D <= 6 (< p)
                     (a) #TypeII{a=j,c=i} = #{delta | p i + j : delta = -1 (mod 4ij), b=(pi+j)/delta > j, gcd(b,j)=1}
                     (b) #TypeI {a=i,e=j} = #{delta | p i + j : delta = -p (mod 4ij), b > i, gcd(b,i)=1}
                     (c) if gcd(i,j)=1 and p = 1 (mod 4ij): both equal #{delta | p i + j : delta = -1 (mod 4ij)}
                     (d) if p > 4D: #TypeII{a=1,d=D} = #{delta | p + 4D : delta = -1 (mod 4D)}; even if p = 1 (mod 4D)
                         and p+4D is not a square
  satur FILE     : POST-HIT statistic (section 3.4; it does not locate x).  For each solution, x = smallest denominator,
                   m = 4x - p.  Ordinary-divisor criterion: tau(px) = 2 tau(x) > phi(m)/2 forces two distinct divisors
                   d1, d2 of px with d1 = +-d2 (mod m), i.e. a non-trivial point d1/d2 = +-1 of DivBox(px).
                   Reports, per sample, the primes having no solution whose x satisfies the criterion, and for
                   information the box size 3 tau(x^2) (which is NOT a forcing criterion: R1 review, finding 1).
  compare PMAX FILE : the set of solution triples in FILE (C engine) equals the set found by the independent sympy
                   enumerator (z84_egypt_descent_parity.solutions) for every prime p = 1 (4), p <= PMAX.
  cert FILE CERTFILE TAG [1] : verify an F_2 inconsistency certificate (review R1): CERTFILE has lines "TAG HEX"; HEX
                   encodes a set T of primes of the sample (bit i = i-th prime in ascending order; trailing "1" = keep only
                   p in M mod 840).  Checks |T| odd and that every pooled cell of all 15 menus contains an even number of
                   solutions over T.  Then no F_2-combination w of pooled cell counts can have N w = 1 at every prime.
  mlist PMAX     : print the primes p <= PMAX with p mod 840 in {1,121,169,289,361,529} (input list for the enumerator).
Usage: z84_egypt_descent_check.py tower NMAX | legendre FILE | slices FILE | satur FILE | compare PMAX FILE |
                                  cert FILE CERTFILE TAG [1] | mlist PMAX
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
    from z84_egypt_descent_parity import solutions
    bad = 0
    print("# n kind N4 N4mod2 N4mod3 W W_even(=ordered ES) W_odd N4_8 N4_8mod2 status")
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
        es_ordered = sum(ordered(t) for t in solutions(n, 4))      # independent 3-term engine
        kind = "P" if isprime(n) else ("SQ" if int(round(n**0.5))**2 == n else "C")
        ok = (N4 % 2 == 1) and (W % 2 == 1) and (N8 % 2 == 0) and (We % 2 == 0) and (We == es_ordered)
        if kind == "P" and n % 4 == 1:
            ok = ok and (N4 % 3 == 0) and (We % 6 == 0)
        bad += (not ok)
        print(n, kind, N4, N4 % 2, N4 % 3, W, We, W - We, N8, N8 % 2, "ok" if ok else "FAIL")
    print("# tower check:", "ALL OK" if bad == 0 else f"{bad} FAILURES")
    return bad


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
    return bad


def satur(fn):
    best = {}          # ordinary-divisor ratio phi(m) / (2 tau(px)); criterion holds iff < 1
    bestbox = {}       # phi(m) / (2 * 3 tau(x^2))  (information only)
    nsol = defaultdict(int)
    tau = {}
    for line in open(fn):
        p, t, A, B, C, D = map(int, line.split())
        x = A * B * D if t == 2 else A * C * D
        m = 4 * x - p
        if x not in tau:
            r1 = r2 = 1
            for e in factorint(x).values():
                r1 *= e + 1
                r2 *= 2 * e + 1
            tau[x] = (r1, r2)
        phi = int(totient(m))
        ratio = phi / (2 * 2 * tau[x][0])               # tau(px) = 2 tau(x)
        rbox = phi / (2 * 3 * tau[x][1])
        nsol[p] += 1
        if p not in best or ratio < best[p][0]:
            best[p] = (ratio, t, x, m)
        if p not in bestbox or rbox < bestbox[p][0]:
            bestbox[p] = (rbox, t, x, m)
    uns = sorted(p for p in best if best[p][0] >= 1)
    print(f"# satur census on {fn}: primes {len(best)}")
    print(f"# ordinary-divisor criterion tau(px) > phi(m)/2 at some SUCCESSFUL x: holds for {len(best) - len(uns)} primes,"
          f" fails for {len(uns)}: {uns[:40]}")
    worst = max(best, key=lambda q: best[q][0])
    print(f"# worst prime for the criterion: p={worst} min phi(m)/(2 tau(px))={best[worst][0]:.3f} (type, x, m)={best[worst][1:]}")
    mm = Counter(best[q][3] for q in best)
    print("# modulus m of the best solution (m: #primes):", sorted(mm.items()))
    wb = max(bestbox, key=lambda q: bestbox[q][0])
    print(f"# information only (NOT a forcing criterion): box size 3 tau(x^2); worst prime p={wb}"
          f" min phi(m)/(2*box)={bestbox[wb][0]:.3f}, largest m used {max(v[3] for v in bestbox.values())}")
    hard = [409, 577, 2521, 3361, 5569, 9601, 21841, 23929, 76441, 83449, 102001, 329617, 712321, 1134241]
    print("# hard / (star)-zero primes present in file (p, #solutions, min phi(m)/(2 tau(px)), type, x, m):")
    for p in hard:
        if p in best:
            print(p, nsol[p], round(best[p][0], 3), *best[p][1:])
    return 0


def compare(pmax, fn):
    from z84_egypt_descent_parity import solutions
    got = defaultdict(set)
    for line in open(fn):
        p, t, A, B, C, D = map(int, line.split())
        if p > pmax:
            continue
        tr = (A * B * D, p * A * C * D, p * B * C * D) if t == 2 else (A * C * D, B * C * D, p * A * B * C)
        tr = tuple(sorted(tr))
        if tr in got[p]:
            print("DUPLICATE", p, tr)
            return 1
        got[p].add(tr)
    bad = n = 0
    for p in range(5, pmax + 1, 4):
        if isprime(p):
            n += 1
            ref = set(solutions(p, 4))
            if ref != got[p]:
                bad += 1
                print("MISMATCH", p, len(ref), len(got[p]))
    print(f"# compare: C engine vs sympy engine, primes p = 1 (4), p <= {pmax}: {n} primes,"
          f" {sum(len(v) for v in got.values())} triples, mismatches {bad}")
    return bad


def cert(fn, certfile, tag, monly):
    import z84_egypt_descent_declaw as DL
    hx = None
    for line in open(certfile):
        w = line.split()
        if len(w) == 2 and w[0] == tag:
            hx = w[1]
    if hx is None:
        print("no certificate with tag", tag)
        return 1
    sols = defaultdict(list)
    for line in open(fn):
        p, t, A, B, C, D = map(int, line.split())
        if monly and p % 840 not in DL.MSET:
            continue
        sols[p].append((t, A, B, C, D))
    primes = sorted(sols)
    T = int(hx, 16)
    if T >> len(primes):
        print("certificate longer than the sample")
        return 1
    sel = [primes[i] for i in range(len(primes)) if (T >> i) & 1]
    menus = DL.menus()
    par = set()
    for p in sel:
        for sol in sols[p]:
            for name, key in menus.items():
                par ^= {(name,) + tuple(key(p, *sol))}
    ok = (len(sel) % 2 == 1) and not par
    print(f"# cert {tag} on {fn}: sample primes {len(primes)}, |T| = {len(sel)} (max {sel[-1]}), menus {len(menus)},"
          f" cells with odd count over T: {len(par)} -> {'VALID' if ok else 'INVALID'}")
    return 0 if ok else 1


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
    return bad


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) == 2 and a[0] == "tower":
        rc = tower(int(a[1]))
    elif len(a) == 2 and a[0] == "legendre":
        rc = legendre(a[1])
    elif len(a) == 2 and a[0] == "slices":
        rc = slices(a[1])
    elif len(a) == 2 and a[0] == "satur":
        rc = satur(a[1])
    elif len(a) == 3 and a[0] == "compare":
        rc = compare(int(a[1]), a[2])
    elif len(a) in (4, 5) and a[0] == "cert":
        rc = cert(a[1], a[2], a[3], len(a) == 5 and a[4] == "1")
    elif len(a) == 2 and a[0] == "mlist":
        from sympy import primerange
        for q in primerange(5, int(a[1]) + 1):
            if q % 840 in (1, 121, 169, 289, 361, 529):
                print(q)
        rc = 0
    else:
        print(__doc__)
        rc = 2
    sys.exit(1 if rc else 0)
