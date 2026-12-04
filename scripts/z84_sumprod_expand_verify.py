"""z84 lane 6: replay of the exact equivalences and the F1-F4 falsifier calibration of notes/z84/SUMPROD_EXPAND.md §1-§2.

Run:  uv run --offline --no-project python -B scripts/z84_sumprod_expand_verify.py
Writes data/z84/sumprod_expand/verify.txt (also printed).  Runtime ~1-2 min.

Checks
 V1  literal triple search for 4/p (all primes p < 300) == divisor-sumset criterion, per x.
 V2  independent classical criterion  (k/N = 1/y+1/z  <=>  exists d | N^2, d == -N (mod k))  == sumset criterion,
     per x, for Type II (N = x) and full (N = p x), all primes p < 3000.
 V3  character transfer  (a/k) = (n*/a)  [Jacobi / Kronecker], n* = (-1)^((n-1)/2) n, for every a | x, gcd(x, n) = 1.
 V4  T1: at odd squares n = m^2 (m < 250) no x with gcd(x, m) = 1 has 0 in {1,n}D(x) + {1,n}D(x) (mod 4x - n).
     Also the corrected product identity (4Ga'-1)(4Gb'-1) = 4 g c m0^2 n + 1, G = g c m0, on every Type II solution
     of primes p < 2000, and a count of how often the lane brief's form (2 g c m0)^2 n + 1 is the true value.
 V5  numerator 8: primes p < 20000 with no x having 0 in D(px)+D(px) mod (8x - p)   (expected 11, 17, 131, 241).
 V6  composites: odd non-squares n < 2*10^5 without a Type II hit, for (i) a, b | x and (ii) ab | x (= N_II of ET (2.15);
     expected zero set {4545}).  For prime n the two coincide.
 V7  witnesses (smallest k) at the 14 (*)-zero primes and the listed hard primes.
 V8  the four PC-exceptional primes 87481, 944329, 1915201, 5410441: independent re-check that no k <= 19000 has more than
     phi(k)/2 divisor residues (19000 = kbound of the census script for p < 10^8), and their least hits.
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
    say(f"V4b product identity on {tot} Type II solutions (a<=b) of primes p<2000: "
        f"(4Ga'-1)(4Gb'-1) = 4gc*m0^2*n+1 holds in {ok}; brief's (2gc*m0)^2*n+1 holds in {brief}; solutions with gc=1: {gc1}")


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
        if res is None:
            say(f"V7 p={p}: NO witness with k<400000")
            continue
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


def v8():
    """independent re-check (explicit divisor lists, phi by gcd count / factorisation) of the four PC-exceptional primes."""
    from z84_sumprod_expand_lib import phi
    for p in (87481, 944329, 1915201, 5410441):
        worst, first, mimic = 0.0, None, []
        for k in range(3, 19001, 4):
            x = (p + k) // 4
            ds = divisors(factor(x))
            R = {d % k for d in ds} | {p * d % k for d in ds}
            ph = phi(k) if k > 400 else sum(1 for a in range(1, k) if math.gcd(a, k) == 1)
            hit = any((k - r) in R for r in R)
            assert 2 * len(R) <= ph, (p, k)
            worst = max(worst, 2 * len(R) / ph)
            if hit and first is None:
                first = (k, len(R), ph // 2)
            if 2 * len(R) == ph and not hit and k < 400:
                mimic.append(k)
        q = 3
        while jacobi(q, p) != -1 or not is_prime(q):
            q += 2
        say(f"V8 p={p} (mod 840: {p % 840}): |R(px;k)| <= phi(k)/2 for every k == 3 (mod 4), k <= 19000 (max ratio {worst:.3f}); "
            f"least hit (k, |R|, phi/2) = {first}; k < 400 with |R| = phi(k)/2 and no hit: {mimic}; least prime non-residue mod p: {q}")


if __name__ == "__main__":
    v1()
    v3()
    v4()
    v5()
    v7()
    v8()
    v2()
    v6()
    os.makedirs("data/z84/sumprod_expand", exist_ok=True)
    with open("data/z84/sumprod_expand/verify.txt", "w") as fh:
        fh.write("\n".join(OUT) + "\n")
