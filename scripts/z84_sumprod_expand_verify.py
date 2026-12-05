"""z84 lane 6: replay of the exact equivalences and the F1-F4 falsifier calibration of notes/z84/SUMPROD_EXPAND.md §1-§2.

Run:  uv run --offline --no-project python -B scripts/z84_sumprod_expand_verify.py
Writes data/z84/sumprod_expand/verify.txt (also printed).  Runtime ~1 min.  Every expectation is asserted; the
transcript is written only if all assertions pass.  The checks are separately coded but share the factor routine of
z84_sumprod_expand_lib.py (the cross-lab C++ replay of the censuses, scripts/z84_sumprod_r1_crosscheck.cpp, shares nothing).

Checks
 V1  literal triple search for 4/p (all primes p < 300) == divisor-sumset criterion, per x.
 V2  independent classical criterion  (k/N = 1/y+1/z  <=>  exists d | N^2, d == -N (mod k))  == sumset criterion,
     per x, for Type II (N = x) and full (N = p x), all primes p < 3000.
 V3  character transfer  (a/k) = (n*/a)  [Jacobi / Kronecker], n* = (-1)^((n-1)/2) n, for every a | x, gcd(x, n) = 1.
 V4  T1: at odd squares n = m^2 (m < 250) no x with gcd(x, m) = 1 has 0 in {1,n}D(x) + {1,n}D(x) (mod 4x - n).
     Also the corrected product identity (4Ga'-1)(4Gb'-1) = 4 g c m0^2 n + 1, G = g c m0, on every Type II divisor-pair
     witness (a <= b; several witnesses may give the same solution) of primes p < 2000, and a count of how often the
     lane brief's form (2 g c m0)^2 n + 1 is the true value.
 V5  numerator 8: primes p < 20000 with no x having 0 in D(px)+D(px) mod (8x - p)   (expected 11, 17, 131, 241).
 V6  composites: odd non-squares n < 2*10^5 without a Type II hit, for (i) a, b | x and (ii) ab | x (= N_II of ET (2.15);
     expected zero set {4545}).  For prime n the two coincide.
 V7  witnesses (smallest k) at the 14 (*)-zero primes and the listed hard primes.
 V8  the four PC-exceptional primes 87481, 944329, 1915201, 5410441: re-check with explicit divisor lists that no
     k <= 19000 has more than phi(k)/2 divisor residues (19000 = kbound of the census script for p < 10^8); all cells
     with exactly phi(k)/2 residues, split into misses and hits; for the equality misses with k < 400 whether R is the
     kernel of the Jacobi symbol; the least hit; the least cell with R*R = all units (FC).
 V9  cells quoted in the R1 cross-review and in the note: (|R|, |R*R|, |R+R|, hit).
 V10 consistency with Z61_PIGEON.md §3: its 17 Type II PH-zero primes (p == 1 mod 24, p <= 2*10^6) have no Type II
     pigeonhole cell here either (divisors of x only), and exactly 87481, 944329, 1915201 of them have no full PC cell.
"""
import math
import os
import random
import sys

sys.path.insert(0, os.path.dirname(__file__))
from z84_sumprod_expand_lib import (HARD_PRIMES, STAR_ZERO_PRIMES, divisors, factor, hits, is_prime, jacobi,
                                    primes_upto, residues)

OUT = []


def say(*a):
    s = " ".join(str(t) for t in a)
    print(s, flush=True)
    OUT.append(s)


def literal(p):
    """set of x in (p/4, 3p/4] admitting 4/p = 1/x+1/y+1/z with integers y <= z, by exhaustive search over y."""
    good = set()
    for x in range(p // 4 + 1, 3 * p // 4 + 1):
        k, N = 4 * x - p, p * x
        # k/N = 1/y + 1/z, y <= z  =>  N/k < y <= 2N/k
        y = N // k + 1
        while k * y <= 2 * N:
            num, den = k * y - N, N * y  # 1/z = num/den
            if den % num == 0:
                good.add(x)
                break
            y += 1
    return good


def classical(N, k):
    """exists d | N^2 with d == -N (mod k)  (then y=(N+d)/k, z=(N+N^2/d)/k)."""
    f = {q: 2 * e for q, e in factor(N).items()}
    t = (-N) % k
    return t in residues(f, k)


def v1():
    bad = 0
    cnt = 0
    for p in primes_upto(300):
        if p < 5:
            continue
        L = literal(p)
        for x in range(p // 4 + 1, 3 * p // 4 + 1):
            if x % p == 0:
                continue
            k = 4 * x - p
            s = hits(residues(factor(x), k, extra=(p,)), k)
            cnt += 1
            if s != (x in L):
                bad += 1
    assert bad == 0
    say(f"V1 literal-vs-sumset: {cnt} (p,x) pairs, primes 5<=p<300, mismatches = {bad}")


def v2():
    bad2 = badf = cnt = 0
    for p in primes_upto(3000):
        if p < 5:
            continue
        for x in range(p // 4 + 1, 3 * p // 4 + 1):
            k = 4 * x - p
            f = factor(x)
            cnt += 1
            if hits(residues(f, k), k) != classical(x, k):
                bad2 += 1
            if hits(residues(f, k, extra=(p,)), k) != classical(p * x, k):
                badf += 1
    assert bad2 == 0 and badf == 0
    say(f"V2 classical-vs-sumset: {cnt} (p,x) pairs, primes 5<=p<3000, Type II mismatches = {bad2}, full mismatches = {badf}")


def kron(n, a):
    """Kronecker (n/a), n == 1 (mod 4) (possibly negative), a > 0."""
    r = 1
    while a % 2 == 0:
        a //= 2
        r *= 1 if n % 8 == 1 else -1
    return r * jacobi(n % a, a) if a > 1 else r


def v3():
    rng = random.Random(1)
    bad = cnt = 0
    for _ in range(20000):
        n = rng.randrange(3, 10**6) | 1
        x = rng.randrange(n // 4 + 1, 3 * n // 4 + 2)
        if math.gcd(x, n) != 1:
            continue
        k = 4 * x - n
        nstar = n if n % 4 == 1 else -n  # n* = (-1)^((n-1)/2) n == 1 (mod 4)
        for a in divisors(factor(x)):
            cnt += 1
            if jacobi(a, k) != kron(nstar, a):
                bad += 1
    assert bad == 0
    say(f"V3 character transfer (a/k) = (n*/a), n* = (-1)^((n-1)/2) n: {cnt} (n,x,a) triples, random odd n < 10^6, mismatches = {bad}")


def v4():
    bad = cnt = 0
    for m in range(3, 250, 2):
        n = m * m
        for x in range(n // 4 + 1, 3 * n // 4 + 1):
            if math.gcd(x, m) != 1:
                continue
            k = 4 * x - n
            cnt += 1
            if hits(residues(factor(x), k, extra=(n,)), k):
                bad += 1
    assert bad == 0
    say(f"V4a T1: {cnt} (m,x) pairs, odd m<250, gcd(x,m)=1: hits of 0 in {{1,n}}D(x)+{{1,n}}D(x) = {bad}")
    # product identity on real Type II solutions
    tot = ok = brief = gc1 = 0
    for p in primes_upto(2000):
        if p < 5:
            continue
        for x in range(p // 4 + 1, 3 * p // 4 + 1):
            k = 4 * x - p
            ds = divisors(factor(x))
            for a in ds:
                for b in ds:
                    if a <= b and (a + b) % k == 0:
                        g = math.gcd(a, b)
                        a1, b1 = a // g, b // g
                        if x % (g * a1 * b1):
                            continue  # (does not occur: g a1 b1 = lcm(a,b) | x)
                        c = x // (g * a1 * b1)
                        m0 = (a1 + b1) // k
                        assert (a1 + b1) % k == 0
                        G = g * c * m0
                        lhs = (4 * G * a1 - 1) * (4 * G * b1 - 1)
                        tot += 1
                        gc1 += g * c == 1
                        ok += lhs == 4 * g * c * m0 * m0 * p + 1
                        brief += lhs == (2 * g * c * m0) ** 2 * p + 1
    assert ok == tot and brief == gc1
    say(f"V4b product identity on {tot} Type II divisor-pair witnesses (a<=b) of primes p<2000: "
        f"(4Ga'-1)(4Gb'-1) = 4gc*m0^2*n+1 holds in {ok}; brief's (2gc*m0)^2*n+1 holds in {brief}; witnesses with gc=1: {gc1}")


def v5():
    z = []
    for p in primes_upto(20000):
        if p < 3:
            continue
        found = False
        for x in range(p // 8 + 1, 3 * p // 8 + 1):
            if x % p == 0:
                continue
            k = 8 * x - p
            if hits(residues(factor(x), k, extra=(p,)), k):
                found = True
                break
        if not found:
            z.append(p)
    assert z == [3, 11, 17, 131, 241]
    say(f"V5 numerator 8, odd primes p<20000 with no x in (p/8,3p/8] hitting 0 in D(px)+D(px) mod (8x-p): {z}")


def nii_hit(f, k):
    """exists a, b with ab | x and a + b == 0 (mod k)   (the ET (2.15) / N_II object; a = b allowed)."""
    ds = divisors(f)
    x = 1
    for q, e in f.items():
        x *= q**e
    for a in ds:
        fa = {q: e for q, e in factor(x // a).items()}
        if (-a) % k in residues(fa, k):
            return True
    return False


def v6():
    z_len, z_nii = [], []
    for n in range(3, 200000, 2):
        r = math.isqrt(n)
        if r * r == n:
            continue  # squares: V4
        f_len = f_nii = False
        for x in range(n // 4 + 1, 3 * n // 4 + 1):
            k = 4 * x - n
            f = factor(x)
            if hits(residues(f, k), k):
                f_len = True
                if nii_hit(f, k):
                    f_nii = True
                    break
        if not f_len:
            z_len.append(n)
        if not f_nii:
            z_nii.append(n)
    assert z_len == [] and z_nii == [4545]
    say(f"V6 odd non-squares n<2*10^5: no x with a,b | x, a+b == 0 mod (4x-n): {z_len};  "
        f"no x with ab | x, a+b == 0 mod (4x-n) [= N_II(n)=0, ET (2.15)]: {z_nii}")


def v7():
    for p in STAR_ZERO_PRIMES + HARD_PRIMES:
        assert is_prime(p)
        res = None
        k = 3
        while res is None and k < 400000:
            x = (p + k) // 4
            if (p + k) % 4 == 0:
                f = factor(x)
                R2 = residues(f, k)
                if hits(R2, k):
                    res = ("II", k, x, f)
                elif hits(residues(f, k, extra=(p,)), k):
                    res = ("I", k, x, f)
            k += 1
        assert res is not None, p
        typ, k, x, f = res
        ds = divisors(f)
        ds2 = ds if typ == "II" else ds + [p * d for d in ds]
        byres = {}
        for d in ds2:
            byres.setdefault(d % k, d)
        a, b = min(((d, byres[(-d) % k]) for d in ds2 if (-d) % k in byres), key=lambda t: t[0] + t[1])
        m = (a + b) // k
        N = p * x
        y, z = m * N // a, m * N // b
        assert 4 * x * y * z == p * (y * z + x * z + x * y)
        say(f"V7 p={p} (p mod 840 = {p % 840}): smallest k = {k}, type {typ}, x = {x} = {dict(f)}, a = {a}, b = {b}, m = {m}; identity 4/p=1/x+1/y+1/z verified")


def cell(p, k):
    """explicit residue set of D(px) mod k, x = (p+k)/4, and derived sets."""
    x = (p + k) // 4
    assert 4 * x == p + k and x % p
    ds = divisors(factor(x))
    R = {d % k for d in ds} | {p * d % k for d in ds}
    return x, R


def v8():
    from z84_sumprod_expand_lib import phi
    expect = {87481: (31, 63), 944329: (47, 47), 1915201: (47, 55), 5410441: (31, 31)}  # (least hit, least FC)
    for p in (87481, 944329, 1915201, 5410441):
        first, fc, eq_miss, eq_hit, kernel = None, None, [], [], []
        for k in range(3, 19001, 4):
            x, R = cell(p, k)
            ph = phi(k) if k > 400 else sum(1 for a in range(1, k) if math.gcd(a, k) == 1)
            hit = any((k - r) in R for r in R)
            assert 2 * len(R) <= ph, (p, k)
            if hit and first is None:
                first = (k, len(R), ph // 2)
            if fc is None and len(R) * len(R) >= ph and len({a * b % k for a in R for b in R}) == ph:
                fc = k
                assert hit
            if 2 * len(R) == ph:
                (eq_hit if hit else eq_miss).append(k)
                if not hit and k < 400:
                    # R = ker of the Jacobi symbol (./k)?  (|ker| = phi(k)/2 since k == 3 mod 4)
                    if all(jacobi(r, k) == 1 for r in R):
                        kernel.append(k)
        q = 3
        while jacobi(q, p) != -1 or not is_prime(q):
            q += 2
        assert (first[0], fc) == expect[p]
        say(f"V8 p={p} (mod 840: {p % 840}): |R(px;k)| <= phi(k)/2 for every k == 3 (mod 4), k <= 19000; "
            f"least hit (k, |R|, phi/2) = {first}; least k with R*R = all units: {fc}; "
            f"cells with |R| = phi(k)/2: misses at k = {eq_miss}, hits at k = {eq_hit}; "
            f"equality misses with k < 400 where R = ker(./k): {kernel}; least prime non-residue mod p: {q}")
    # PC fixtures named in the cross-review (FRONTIER §4 item 14 primes)
    from z84_sumprod_expand_census import least_cert
    fx = {q: least_cert(q, 4, 400) for q in (193, 66529, 5101441)}
    assert fx == {193: 7, 66529: 31, 5101441: 19}
    say(f"V8 least PC-certified k at the b=1 / a=1 fixture primes: {fx}")


def v9():
    from z84_sumprod_expand_lib import phi
    exp = {(944329, 47): (22, 46, 47, True), (5410441, 31): (14, 30, 31, True), (87481, 215): (84, 168, 215, True),
           (944329, 95): (36, 72, 95, True), (87481, 31): (8, 10, 25, True), (1915201, 47): (15, 32, 46, True),
           (21156407699281, 67): (33, 65, 66, False), (25938529, 19): (9, 17, 18, False)}
    for (p, k), e in exp.items():
        x, R = cell(p, k)
        RR = {a * b % k for a in R for b in R}
        S = {(a + b) % k for a in R for b in R}
        got = (len(R), len(RR), len(S), 0 in S)
        assert got == e, (p, k, got)
        # complement symmetry R = c R^{-1}, c = px, and hit <=> -c in R*R (Lemma C)
        c = p * x % k
        assert R == {c * pow(r, -1, k) % k for r in R} and (((-c) % k in RR) == (0 in S))
        say(f"V9 p={p}, k={k}: |R| = {got[0]} (phi/2 = {phi(k) // 2}), |R*R| = {got[1]} (phi = {phi(k)}), |R+R| = {got[2]}, hit = {got[3]}")


def v10():
    from z84_sumprod_expand_census import _phi, kbound, least_cert
    z61 = (18481, 67369, 87481, 94441, 386401, 427249, 474049, 532249, 546841, 670849, 806521, 878089, 944329, 1282009,
           1299601, 1450849, 1915201)
    full_zero = []
    for p in z61:
        K = kbound(p)
        for k in range(3, min(K, 2 * p) + 1, 4):
            x = (p + k) // 4
            R2 = residues(factor(x), k)  # Type II: divisors of x only
            assert 2 * len(R2) <= _phi[k], (p, k)
        if least_cert(p, 4, K) < 0:
            full_zero.append(p)
    assert full_zero == [87481, 944329, 1915201]
    say(f"V10 the 17 Type II PH-zero primes of Z61_PIGEON §3: no Type II pigeonhole cell at any k <= kbound (re-checked); "
        f"without a full PC cell (generator p included): {full_zero}; the other {len(z61) - len(full_zero)} are PC-certified")


if __name__ == "__main__":
    v1()
    v3()
    v4()
    v5()
    v7()
    v8()
    v9()
    v10()
    v2()
    v6()
    os.makedirs("data/z84/sumprod_expand", exist_ok=True)
    with open("data/z84/sumprod_expand/verify.txt", "w") as fh:
        fh.write("\n".join(OUT) + "\n")
