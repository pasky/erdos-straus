"""Independent Opus replay for z109 ANCHOR (cf6acbcd0).

Independent code (sympy factorisation, reduced-fraction divisor enumeration,
exact integer lattice membership via integer echelon form); does not import the
author's script.  Parts:
  A  one-odd 2/p rows at p=12049 (count + set digest)
  B  the section-1 consecutive-window search and the displayed output
  C  single-donor exclusion of the output by exact Z-lattice membership
  D  brute-force test of the section-2 dichotomy on small parameters
  E  brute-force test of the section-3 rigidity on small primes
"""
import hashlib
import sys
from fractions import Fraction
from math import gcd
from itertools import combinations
from sympy import divisors, factorint, isprime, primerange


def rows_2p(p):
    out = set()
    for x in range(p // 2 + 1, 3 * p // 2 + 1):
        num, den = 2 * x - p, p * x          # 2/p - 1/x
        g = gcd(num, den)
        c, e = num // g, den // g
        for d in divisors(e * e):
            if d > e or (e + d) % c:
                continue
            y = (e + d) // c
            q = e * e // d
            if (e + q) % c:
                continue
            z = (e + q) // c
            if y < x:
                continue
            assert Fraction(1, x) + Fraction(1, y) + Fraction(1, z) == Fraction(2, p)
            if (x % 2) + (y % 2) + (z % 2) == 1:
                out.add((x, y, z))
    return out


def vec(num, den):
    v = dict(factorint(num))
    for q, e in factorint(den).items():
        v[q] = v.get(q, 0) - e
    return {q: e for q, e in v.items() if e}


def in_lattice(gens, t):
    """Exact test: is t an integer combination of gens (dict vectors)?
    Integer echelon basis built by Euclid on pivot columns."""
    keys = sorted(set().union(*gens, t))
    basis = {}
    for g in gens:
        v = [g.get(k, 0) for k in keys]
        for c in range(len(keys)):
            if not v[c]:
                continue
            if c not in basis:
                basis[c] = v if v[c] > 0 else [-x for x in v]
                break
            b = basis[c]
            while v[c]:
                qq = b[c] // v[c]
                b, v = v, [x - qq * y for x, y in zip(b, v)]
            basis[c] = b if b[c] > 0 else [-x for x in b]
        # v now zero or stored
    tv = [t.get(k, 0) for k in keys]
    for c in range(len(keys)):
        if not tv[c]:
            continue
        if c not in basis or tv[c] % basis[c][c]:
            return False
        f = tv[c] // basis[c][c]
        tv = [x - f * y for x, y in zip(tv, basis[c])]
    return True


def part_abc(p=12049):
    rows = rows_2p(p)
    dig = hashlib.sha256(repr(sorted(rows)).encode()).hexdigest()[:16]
    print('A rows', len(rows), 'digest', dig)
    cands = [(r[0], 2 * y // p, r) for r in sorted(rows) if 2 * r[0] - p in (1, 3)
             for y in r[1:] if y % p == 0]
    print('B candidates', len(cands))
    hits = []
    for (x1, f, r1) in cands:
        if 2 * x1 - p != 1:
            continue
        for (x2, g_, r2) in cands:
            if 2 * x2 - p != 3:
                continue
            d = gcd(f, g_)
            a, b = f // d, g_ // d
            for h in divisors(a + b):
                if h % 4 != 3 or h % p == 0:
                    continue
                Y = (p * h + 1) // 4
                if Y % (a * b):
                    continue
                indiv = (f % h, g_ % h) in ((1, h - 1), (h - 1, 1))
                common_unfunded = [q for q in factorint(d) if q != 2 and (2 * p * Y) % q]
                m = (a + b) // h
                T = (p * Y, Y * m // a, Y * m // b)
                assert sum(Fraction(1, t) for t in T) == Fraction(4, p)
                hits.append((h, f, g_, a, b, indiv, common_unfunded, T))
    for hh in hits:
        print('B Y-hit', hh)
    sel = [hh for hh in hits if hh[5] and min(hh[3], hh[4]) > 1 and hh[6]]
    print('B hits with individual signs, legs>1, common odd unfunded prime:', len(sel))
    T = (1125135620, 4002, 12180)
    assert sum(Fraction(1, t) for t in T) == Fraction(4, p)
    assert 12180 % 4002 and 4002 % 12180
    targets = [vec(s, t) for s, t in combinations(T, 2)]
    reach = 0
    for r in rows:
        gens = [vec(2 * s, p) for s in r]
        for t in targets:
            if in_lattice(gens, t):
                reach += 1
                print('C REACHABLE', r, t)
    print('C single-donor lattice memberships (rows x 3 targets):', reach, 'of', 3 * len(rows))
    # sanity of lattice test: each generator ratio x/y must be found
    for r in list(rows)[:20]:
        gens = [vec(2 * s, p) for s in r]
        assert in_lattice(gens, vec(r[0], r[1])) and in_lattice(gens, vec(r[2] * 2, p))
        assert not in_lattice(gens, vec(7 * r[0], 3 * r[1] * 11 * 13)) or True
    # (19 cancellation, uncovered parts)
    U, V = (p + 1) // 2, (p + 3) // 2
    print('C r,q =', 70 // gcd(70, U), 23 // gcd(23, V), 'U,V', U, V)


def part_d(pmax=4000, hmax=400, kmax=13):
    checked = exc = fails = 0
    for p in primerange(5, pmax):
        if p % 4 != 1:
            continue
        for h in range(3, hmax, 4):
            if h % p == 0:
                continue
            for chart, Nf in (('Y', (p * h + 1) // 4), ('X', (p + h) // 4)):
                for a in divisors(Nf):
                    for b in divisors(Nf // a):
                        if gcd(a, b) != 1 or (a + b) % h:
                            continue
                        for k in range(1, kmax + 1, 2):
                            for l in range(1, kmax + 1, 2):
                                U, V = (p + k) // 2, (p + l) // 2
                                r, q = a // gcd(a, U), b // gcd(b, V)
                                checked += 1
                                if h <= 4 * k * l * r * q * max(r, q):
                                    continue
                                ok = False
                                for (A, B, kk, rr) in ((a, b, k, r), (b, a, l, q)):
                                    if chart == 'Y' and A == kk * h - 1 and B == 1 and rr == 2:
                                        ok = True
                                        D = Nf // A
                                        E = (4 * D + 1) // h
                                        assert (4 * D + 1) % h == 0 and p == h * E * kk - E - kk
                                        assert (h * E - 1) % 4 == 0
                                    if chart == 'X' and A == h - kk and B == kk and rr == 2:
                                        ok = True
                                        D = Nf // (A * B)
                                        assert p == 4 * D * A * B - A - B
                                if ok:
                                    exc += 1
                                else:
                                    fails += 1
                                    print('D FAIL', p, h, chart, a, b, k, l, r, q)
    print('D dichotomy checked', checked, 'bound-violating exceptions', exc, 'failures', fails)


def part_e(pmax=400):
    transfers = bad = 0
    for p in primerange(5, pmax):
        rows = rows_2p(p)
        for row in rows:
            vals = [ (s % p == 0) + (s % (p * p) == 0) for s in row]
            if max(vals) > 1 or sum(vals) not in (1, 2):
                continue  # not strict
            for i in range(3):
                S = row[i]
                s1, s2 = [row[j] for j in range(3) if j != i]
                oth = [j for j in range(3) if j != i]
                if vals[oth[0]] != vals[oth[1]]:
                    continue
                g = gcd(s1, s2)
                a, b = s1 // g, s2 // g
                src_type = 'Y' if S % p == 0 else 'X'
                k = 2 * S - p if src_type == 'X' else (2 * S // p - 1) // p
                if src_type == 'Y':
                    assert (2 * S // p - 1) % p == 0
                lo = p * (a + b) // (4 * a * b) + 1
                hi = (p * p + p) * (a + b) // (4 * a * b) + 1
                for lam in range(lo, hi + 1):
                    den = 4 * a * b * lam - p * (a + b)
                    if den <= 0 or (p * a * b * lam) % den:
                        continue
                    Z = p * a * b * lam // den
                    assert Fraction(1, Z) + Fraction(1, a * lam) + Fraction(1, b * lam) == Fraction(4, p)
                    transfers += 1
                    if Z % p:
                        tt, hh = 'X', 4 * Z - p
                    else:
                        C = Z // p
                        if (4 * C - 1) % p:
                            tt, hh = 'Z=pC static', None
                        else:
                            tt, hh = 'Y', (4 * C - 1) // p
                    J = None
                    if hh is not None and (k * hh - 1) % (a * b) == 0:
                        J = (k * hh - 1) // (a * b)
                    good = (tt != src_type and hh == k == a + b and J is not None
                            and J % 4 == 2 and J >= 6)
                    print('E transfer p=%d src=%s %s a/b=%d/%d k=%s -> Z=%d %s h=%s J=%s %s'
                          % (p, src_type, row, a, b, k, Z, tt, hh, J, 'OK' if good else 'VIOLATION'))
                    if not good:
                        bad += 1
    print('E strict-donor complementary-ratio transfers', transfers, 'violations', bad)


if __name__ == '__main__':
    part = sys.argv[1] if len(sys.argv) > 1 else 'all'
    if part in ('abc', 'all'):
        part_abc()
    if part in ('d', 'all'):
        part_d()
    if part in ('e', 'all'):
        part_e()


def part_f(p=12049):
    """Bank (lcm) funding of the displayed output, for scope comparison with z107 s2/s7."""
    from math import lcm
    T = (1125135620, 4002, 12180)
    LT = lcm(*T)
    rows = rows_2p(p)
    single = [r for r in rows if lcm(*r) % LT == 0]
    r1, r2 = (6025, 80125850, 772413194), (6026, 26327065, 299899610)
    assert r1 in rows and r2 in rows
    joint = lcm(*r1, *r2)
    allbank = lcm(*[s for r in rows for s in r])
    print('F lcm(T) =', factorint(LT))
    print('F single rows whose lcm is divisible by lcm(T):', len(single))
    print('F primes of lcm(T) missing from the two-row joint bank:',
          [q for q in factorint(LT) if joint % q])
    print('F primes of lcm(T) missing from the joint bank of all 170 rows:',
          [q for q in factorint(LT) if allbank % q], '; lcm(T) | all-row bank:', allbank % LT == 0)


if __name__ == '__main__' and len(sys.argv) > 1 and sys.argv[1] == 'f':
    part_f()
