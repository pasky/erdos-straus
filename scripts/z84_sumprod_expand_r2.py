"""z84 lane 6 round 2: Python-side checks for notes/z84/SUMPROD_EXPAND.md §4.6-§4.8 and §5.4-§5.6.

Run:  uv run --offline --no-project python -B scripts/z84_sumprod_expand_r2.py
Writes data/z84/sumprod_expand/r2/r2_checks.txt, only after every assertion has passed: the populations of X1/X2 are
regenerated here (not read off the transcript under test), and the reported numbers of X3-X5 are asserted against the
values quoted in the note.  Runtime ~10 s.

 X1  cross-engine: least hit / FC / PC cell of the fixture primes, recomputed here (lane Python library, explicit divisor
     lists), against the C engine's list output data/z84/sumprod_expand/r2/fc_list_fixed.txt.
 X2  cross-engine: the same for the first 60 primes of the CRT family crt43 (p ~ 10^17..4*10^18, least non-residue >= 47)
     against r2/fc_list_crt43.txt.
 X3  forced windows and the small-divisor form of Lemma GP on the R1 sample primes: per group, number of cells, forced
     cells ((p/k) = -1), PC cells, PC cells in forced windows, PC cells certified by the small-divisor form of Lemma GP
     (forced, more than phi(k)/4 divisors d < k of x with (d/p) = +1; this is narrower than the lemma, which allows any
     divisors with distinct residues), and cells certified by the integer count #{d | px : d < k} > phi(k)/2.
     Asserts the implication (certified => PC), (x/k) = (p/k), and at forced windows |R(x;k)| = 2 |R(x;k) in ker|.
 X4  Proposition D bookkeeping for K = 23: p == 1 (mod L) gives p + k = (k+1) r_k with r_k == 1 (mod k) for every
     k == 3 (mod 4), k <= K; and part (ii) with q = 31, s = the least prime > q that is a primitive root mod q:
     p == -q (mod s^(q-2)) keeps all forms admissible and makes 1, s, ..., s^(q-2) cover the units mod q.
     Checked on the residues only (no primes are searched).
 X5  composite calibration (F3): odd non-squares n < 20000, cells x in (n/4, 3n/4] with gcd(x, n) = 1,
     R = D(nx) mod k.  Lists the n without a hit, without an FC cell, without a PC cell.
"""
import math
import os
import random
import sys

sys.path.insert(0, os.path.dirname(__file__))
from z84_sumprod_expand_adversarial import family
from z84_sumprod_expand_lib import (HARD_PRIMES, MORDELL, STAR_ZERO_PRIMES, divisors, factor, hits, is_prime, jacobi, phi,
                                    primes_upto, residues)

OUT = []
DATA = "data/z84/sumprod_expand/r2"


def say(*a):
    s = " ".join(str(t) for t in a)
    print(s, flush=True)
    OUT.append(s)


def cell_flags(p, k, numer=4):
    x = (p + k) // numer
    assert numer * x == p + k
    ds = divisors(factor(x))
    R = {d % k for d in ds} | {p * d % k for d in ds}
    ph = phi(k)
    hit = any((k - r) % k in R for r in R) if k > 1 else True
    pc = 2 * len(R) > ph
    fc = pc or (len(R) ** 2 >= ph and len({a * b % k for a in R for b in R}) == ph)
    return hit, fc, pc


def least_cells(p, kmax):
    lh = lf = lp = 0
    for k in range(3 if p % 4 == 1 else 1, min(kmax, 2 * p) + 1, 4):
        h, f, c = cell_flags(p, k)
        assert (not c or f) and (not f or h)
        lh = lh or (k if h else 0)
        lf = lf or (k if f else 0)
        if c:
            lp = k
            break
    return lh, lf, lp


def parse_list(path):
    rows = {}
    for line in open(path):
        if line.startswith("p="):
            d = dict(t.split("=") for t in line.split())
            rows[int(d["p"])] = (int(d["least_hit"]), int(d["least_FC"]), int(d["least_PC"]))
    return rows


def x1():
    rows = parse_list(f"{DATA}/fc_list_fixed.txt")
    assert set(rows) == set(family("fixed")) and len(rows) == 33
    for p, c in rows.items():
        assert least_cells(p, 20000 if c[2] == 0 else 400) == c, p
    say(f"X1 cross-engine (C list vs Python, explicit divisors): {len(rows)} fixture primes, least hit/FC/PC cells agree")


def x2():
    rows = parse_list(f"{DATA}/fc_list_crt43.txt")
    fam = family("crt43")
    assert set(rows) == set(fam) and len(fam) == 400
    assert set(parse_list(f"{DATA}/fc_list_crt47.txt")) == set(family("crt47"))
    one = set(family("one43"))
    assert set(parse_list(f"{DATA}/fc_list_one43.txt")) == one and one <= set(fam)
    distinct = len(set(fam) | set(family("crt47")) | one)
    assert distinct == 795
    ps = sorted(rows)[:60]
    for p in ps:
        assert least_cells(p, 400) == rows[p], p
    say(f"X2 cross-engine on the CRT family crt43: first {len(ps)} primes (up to {ps[-1]}), least hit/FC/PC cells agree; "
        f"the lists crt43, crt47, one43 are the regenerated families and contain {distinct} distinct primes")


def sample_M(lo, n, rng):
    out = []
    while len(out) < n:
        t = rng.randrange(lo, 2 * lo)
        q = t - t % 840 + rng.choice(MORDELL)
        if lo <= q < 2 * lo and is_prime(q):
            out.append(q)
    return out


def x3():
    rng = random.Random(84)
    groups = [("star0", list(STAR_ZERO_PRIMES)), ("hard", list(HARD_PRIMES))]
    for e in (9, 12, 15, 18):
        groups.append((f"M1e{e}", sample_M(10**e, 25, rng)))
    say("X3 columns: group, cells (k == 3 mod 4, k <= 399), forced cells, PC cells, PC cells in forced windows, "
        "PC cells certified by the small-divisor form of Lemma GP, cells with more than phi(k)/2 divisors of px below k, "
        "hits in unforced windows")
    expect = {"star0": (1400, 623, 78, 42, 10, 0, 83), "hard": (1000, 388, 83, 34, 4, 0, 115),
              "M1e9": (2500, 1108, 358, 183, 33, 6, 380), "M1e12": (2500, 1085, 446, 212, 26, 1, 462),
              "M1e15": (2500, 1055, 536, 245, 28, 0, 563), "M1e18": (2500, 1118, 624, 299, 28, 1, 607)}
    for name, ps in groups:
        tot = forced = pcs = pcf = gp = small = hit_unforced = 0
        for p in ps:
            for k in range(3, 400, 4):
                x = (p + k) // 4
                f = factor(x)
                ds = divisors(f)
                R = residues(f, k, extra=(p,))
                ph = phi(k)
                pc = 2 * len(R) > ph
                isf = jacobi(p, k) == -1
                assert jacobi(x % k, k) == jacobi(p, k)  # (x/k) = (p/k): x == p/4 (mod k)
                if isf:  # complementation d -> x/d swaps the two cosets of ker(./k) on the residues of D(x)
                    Rx = {d % k for d in ds}
                    assert 2 * sum(1 for r in Rx if jacobi(r, k) == 1) == len(Rx)
                U = {d for d in ds if d < k and jacobi(d, p) == 1}
                cert = isf and 4 * len(U) > ph
                assert not cert or pc  # Lemma GP
                sm = 2 * len({d for d in ds + [p * d for d in ds] if d < k}) > ph
                assert not sm or pc
                tot += 1
                forced += isf
                pcs += pc
                pcf += pc and isf
                gp += cert
                small += sm
                hit_unforced += (not isf) and hits(R, k)
        assert (tot, forced, pcs, pcf, gp, small, hit_unforced) == expect[name], name
        say(f"X3 {name}: {tot} {forced} {pcs} {pcf} {gp} {small} {hit_unforced}")


def x4():
    K = 23
    ks = list(range(3, K + 1, 4))
    L = 840
    for k in ks:
        L = math.lcm(L, k)
    for q in primes_upto(K + 1):
        L = math.lcm(L, q ** (1 + max(factor(k + 1).get(q, 0) for k in ks)))
    for k in ks:
        assert L % k == 0 and L % (k + 1) == 0
        for t in range(1, 2000):
            p = 1 + L * t
            r = (p + k) // (k + 1)
            assert (p + k) % (k + 1) == 0 and r % k == 1 and p % k == 1 and math.gcd(r, L) == 1 and p % 840 == 1
            x = (p + k) // 4
            assert x == (k + 1) // 4 * r
    # admissibility of the forms 1 + L t and 1 + (L/(k+1)) t: no fixed prime divisor
    slopes = [L] + [L // (k + 1) for k in ks]
    for q in primes_upto(200):
        if q <= K + 1:
            assert all(a % q == 0 for a in slopes)  # all forms == 1 (mod q)
        roots = {(-pow(a, -1, q)) % q for a in slopes if a % q}
        assert len(roots) < q, q
    # part (ii): an extra window q carrying s^(q-2)
    q = 31
    assert is_prime(q) and q % 4 == 3 and q > K + 1
    s2 = q + 1
    while not (is_prime(s2) and all(pow(s2, (q - 1) // r, q) != 1 for r in factor(q - 1))):
        s2 += 1
    S = s2 ** (q - 2)
    assert math.gcd(S, L) == 1
    t0 = (-(q + 1) * pow(L, -1, S)) % S  # 1 + L t0 == -q (mod S)
    assert (1 + L * t0 + q) % S == 0
    assert (-q) % s2 != 0 and all(((k - q) * pow(k + 1, -1, s2)) % s2 != 0 for k in ks)  # forms are units at s
    assert {pow(s2, i, q) for i in range(q - 1)} == set(range(1, q))  # 1, s, ..., s^(q-2) cover the units mod q
    for u in range(50):
        p = 1 + L * (t0 + S * u)
        assert (p + q) % (4 * S) == 0 and p % 840 == 1 and all(p % k == 1 for k in ks)
    slopes2 = [a * S for a in slopes]
    for r in primes_upto(200):
        if r <= K + 1:
            continue
        consts = [1 + L * t0] + [1 + (L // (k + 1)) * t0 for k in ks]
        roots = {(-c * pow(a, -1, r)) % r for a, c in zip(slopes2, consts) if a % r}
        assert len(roots) < r and all(c % r for a, c in zip(slopes2, consts) if a % r == 0), r
    say(f"X4 Proposition D (ii), K = {K}: q = {q}, s = {s2}; p == -q (mod s^{q - 2}) is compatible with p == 1 (mod L), "
        f"keeps the {len(slopes)} forms without fixed prime divisor (primes < 200 checked), and the powers of s below "
        f"s^{q - 1} cover all {q - 1} units mod q")
    say(f"X4 Proposition D, K = {K}: L = {L}; for t < 2000 every p = 1 + L t has p + k = (k+1) r_k, r_k == p == 1 (mod k), "
        f"gcd(r_k, L) = 1 for k in {ks}; the {len(slopes)} linear forms have no fixed prime divisor (primes < 200 checked; "
        f"primes > {len(slopes)} not dividing L cannot be fixed divisors)")


def x5():
    nohit, nofc, nopc = [], [], []
    for n in range(3, 20000, 2):
        r = math.isqrt(n)
        if r * r == n:
            continue
        fn = factor(n)
        dn = divisors(fn)
        h = f = c = False
        for x in range(n // 4 + 1, 3 * n // 4 + 1):
            if math.gcd(x, n) != 1:
                continue
            k = 4 * x - n
            if k == 1:
                h = f = c = True
                break
            ds = divisors(factor(x))
            R = {a * b % k for a in dn for b in ds}
            ph = phi(k)
            hh = any((k - t) in R for t in R)
            cc = 2 * len(R) > ph
            ff = cc or (len(R) ** 2 >= ph and len({a * b % k for a in R for b in R}) == ph)
            assert (not cc or ff) and (not ff or hh)
            h, f, c = h or hh, f or ff, c or cc
            if c:
                break
        if not h:
            nohit.append(n)
        if not f:
            nofc.append(n)
        if not c:
            nopc.append(n)
    assert nohit == [] and nofc == [] and nopc == []
    say(f"X5 odd non-squares n < 20000, cells with gcd(x, n) = 1, R = D(nx) mod (4x-n): no hit at n in {nohit}; "
        f"no FC cell at n in {nofc}; no PC cell at n in {nopc}")


if __name__ == "__main__":
    x1()
    x2()
    x4()
    x3()
    x5()
    os.makedirs(DATA, exist_ok=True)
    with open(f"{DATA}/r2_checks.txt", "w") as fh:
        fh.write("\n".join(OUT) + "\n")
