#!/usr/bin/env python3
"""z84 lane 8 (R2) -- bridge between cap-one rational points and the 4-term flip graph (Attack 3).

A cap-one seed (in the sense of notes/z84/CAP_TO_ZERO.md section 1, branch side-agent/z84-cap-to) is a rational point
   4/p = 1/x + 1/y + r^2/Z,   x <= y positive integers, r > 1 squarefree, gcd(r, 2p) = 1, r | x, r | y, gcd(r, Z) = 1.
CAP_TO_ZERO shows that every chain of its conic root exchanges preserves the squareclass [x y z] = [x y Z] in Q*/Q*^2.
Here the third term is split into unit fractions:
  * two terms, r^2/Z = 1/u + 1/v (Lemma 5: dl | Z^2, dl = -Z mod r^2): a node (x, y, u, v) of the flip graph G4(p);
  * if that fails (or no mergeable node is reached), three terms r^2/Z = 1/u + 1/v + 1/w such that the 5-term
    representation (x, y, u, v, w) has a pair with unit sum; merging that pair gives a node of G4(p).  (Capped search:
    u0 <= u <= u0 + 120 000 with u0 the least admissible u; the scan stops after the first u at which at least 400
    start nodes have been collected; BFS from each start with depth <= 6 and stop threshold 20 000 nodes.)
The chain reported for a seed is the shortest among those FOUND by this capped search; it is not claimed to be a
shortest path, and "no chain found" is not a proof that the seed cannot be cleared.
From such a node a shortest flip path to a mergeable node is searched (z84_egypt_descent_bfs), and the squareclass of
the ES triple reached is compared with that of the seed.

  seeds P          : list the cap-one seeds of the search box (p/4 < x <= 3p/4, x <= y <= 60 p), their squareclass
                     (squarefree part of x y Z), the number of 2-term splittings of r^2/Z, and whether the class is the
                     class of some ES triple of p (ES triples from the exhaustive 3-term enumerator).
  bridge P         : as "seeds", and for every seed the shortest chain found; prints a CHAIN line
                     "CHAIN p | m0 -> m1 -> ... -> mk" of multisets (entries integers or Z/r^2), m0 the seed, mk an ES triple.
  verify FILE      : audit a "bridge" output file by exact rational arithmetic only: every CHAIN line starts at a seed
                     listed in a SEED line of the same file (x <= y, the cap-one conditions re-checked), every SEED line
                     followed by "chain found" has exactly one CHAIN line, the file is non-empty;
                     every multiset has reciprocal sum 4/p;
                     the first step splits the rational term of the seed into 2 or 3 unit fractions, every later step
                     is a merge of two entries into one or a 2-flip (two entries replaced by two); m0 is a cap-one seed;
                     mk consists of three positive integers.  Prints the two squareclasses.  Exit 1 on any failure.
"""
import sys
import os
from math import gcd, isqrt

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sympy import factorint, isprime  # noqa: E402
import z84_egypt_descent_bfs as B  # noqa: E402
from z84_egypt_descent_parity import solutions  # noqa: E402


def sqfree_part(n):
    r = 1
    for q, e in factorint(n).items():
        if e & 1:
            r *= q
    return r


def cap_one_seeds(p, ymax=None):
    """all cap-one seeds with p/4 < x <= 3p/4, x <= y <= ymax (default 60p); loop over the root r | gcd(x, y)."""
    ymax = ymax or 60 * p
    out = []
    r = 3
    while r <= 3 * p // 4:
        if r % p and all(e == 1 for e in factorint(r).values()):
            for x in range(r * (p // (4 * r) + 1), 3 * p // 4 + 1, r):
                if 4 * x <= p:
                    continue
                a1, b1 = 4 * x - p, p * x
                y0 = max(x, b1 // a1 + 1)
                y0 += (-y0) % r
                rr = r * r
                for y in range(y0, ymax + 1, r):
                    num = a1 * y - b1
                    if num % rr:
                        continue
                    den = b1 * y
                    g = gcd(num, den)
                    if num // g == rr:
                        out.append((x, y, den // g, r))
        r += 2
    return sorted(out)


def es_classes(p):
    return {sqfree_part(x * y * z): (x, y, z) for (x, y, z) in solutions(p, 4)}


def splittings(Z, r):
    al, be = r * r, Z
    ds = [1]
    for q, e in factorint(be).items():
        ds = [d * q**j for d in ds for j in range(2 * e + 1)]
    res = []
    t = (-be) % al
    for d in ds:
        if d <= be and d % al == t:
            res.append(((d + be) // al, (be * be // d + be) // al))
    return res


def three_split_nodes(x, y, Z, r, limit=400, usteps=120000):
    """4-term nodes obtained from 3-term splittings (u,v,w) of r^2/Z by merging one unit-sum pair of (x,y,u,v,w).
    Only the first `usteps` values of the smallest new denominator u are scanned (a search cap, not exhaustive)."""
    al, be = r * r, Z
    out = []
    seen = set()
    u0 = be // al + 1
    for u in range(u0, min(3 * be // al, u0 + usteps) + 1):
        num, den = al * u - be, be * u
        g = gcd(num, den)
        a2, b2 = num // g, den // g
        ds = [1]
        for q, e in factorint(b2).items():
            ds = [d * q**j for d in ds for j in range(2 * e + 1)]
        t = (-b2) % a2
        for d in ds:
            if d <= b2 and d % a2 == t:
                v, w = (d + b2) // a2, (b2 * b2 // d + b2) // a2
                if v < u:
                    continue
                nd = [x, y, u, v, w]
                for i in range(5):
                    for j in range(i + 1, 5):
                        if nd[i] * nd[j] % (nd[i] + nd[j]) == 0:
                            mg = nd[i] * nd[j] // (nd[i] + nd[j])
                            four = tuple(sorted([mg] + [nd[k] for k in range(5) if k not in (i, j)]))
                            if four not in seen:
                                seen.add(four)
                                out.append((four, tuple(sorted(nd))))
        if len(out) >= limit:
            break
    return out


def fmt(ms):
    return ",".join(str(t) for t in ms)


def best_chain(p, x, y, Z, r):
    """shortest chain found: seed -> [5-term ->] 4-term node -> flips -> ES triple; None if nothing found."""
    best = None
    starts = [(tuple(sorted((x, y, u, v))), None) for (u, v) in splittings(Z, r)]
    for phase in (0, 1):
        if phase == 1:
            if best is not None:
                break
            starts = three_split_nodes(x, y, Z, r)
        for (four, five) in starts:
            B.FACT.clear()
            d, sizes, cert = B.bfs(p, fmt(four), 6, 20000, quiet=True)
            if d is not None and d >= 0 and (best is None or d < best[0]):
                best = (d, cert, five)
    if best is None:
        return None
    d, (path, i, j), five = best
    last = path[-1]
    w = last[i] * last[j] // (last[i] + last[j])
    tri = tuple(sorted([w] + [last[k] for k in range(4) if k not in (i, j)]))
    chain = [f"{x},{y},{Z}/{r * r}"]
    if five is not None:
        chain.append(fmt(five))
    chain += [fmt(t) for t in path] + [fmt(tri)]
    return d, five is not None, tri, chain


def verify(fn):
    from fractions import Fraction
    bad = n = 0
    seeds = {}
    found = set()
    chains = set()
    last_seed = None
    for line in open(fn):
        if line.startswith("SEED "):
            kv = dict(t.split("=") for t in line.split()[1:] if "=" in t)
            last_seed = (int(kv["p"]), int(kv["x"]), int(kv["y"]), int(kv["Z"]), int(kv["r"]))
            seeds[last_seed] = int(kv["class"])
            continue
        if line.strip().startswith("chain found"):
            found.add(last_seed)
            continue
        if not line.startswith("CHAIN "):
            continue
        n += 1
        head, body = line[6:].split("|")
        p = int(head)
        ms = [[Fraction(t) for t in part.strip().split(",")] for part in body.split("->")]
        ok = isprime(p) and all(t > 0 for m in ms for t in m)
        ok = ok and all(sum(1 / t for t in m) == Fraction(4, p) for m in ms)
        for step, (m1, m2) in enumerate(zip(ms, ms[1:])):
            rest = list(m2)
            removed = []
            for t in m1:
                if t in rest:
                    rest.remove(t)
                else:
                    removed.append(t)
            kind = (len(removed), len(rest))
            if step == 0:
                # the rational third term of the seed is split into 2 or 3 unit fractions
                ok = ok and kind in ((1, 2), (1, 3)) and removed[0].denominator > 1
            else:
                # merge of a unit-sum pair, or a 2-flip
                ok = ok and kind in ((2, 1), (2, 2))
            ok = ok and all(t.denominator == 1 for t in m2)
        seed, tri = ms[0], ms[-1]
        ok = ok and len(tri) == 3 and all(t.denominator == 1 for t in tri)
        ok = ok and len(seed) == 3 and seed[0].denominator == 1 and seed[1].denominator == 1
        cs = ct = None
        if ok:
            x, y, z = int(seed[0]), int(seed[1]), seed[2]
            r = isqrt(z.denominator)
            ok = (r * r == z.denominator and r > 1 and r % 2 == 1 and r % p != 0 and x % r == 0 and y % r == 0
                  and x <= y and all(e == 1 for e in factorint(r).values()))
            cs = sqfree_part(x * y * z.numerator)
            ct = sqfree_part(int(tri[0]) * int(tri[1]) * int(tri[2]))
            key = (p, x, y, z.numerator, r)
            ok = ok and seeds.get(key) == cs and key not in chains
            chains.add(key)
        bad += (not ok)
        print(f"# chain p={p}: steps {len(ms) - 1}, seed class {cs}, ES triple class {ct},"
              f" class changed {cs != ct} -> {'VALID' if ok else 'INVALID'}")
    if chains != found or n == 0:
        bad += 1
        print("CHAIN / 'chain found' MISMATCH or empty file")
    print(f"# verify {fn}: {len(seeds)} seeds, {n} chains, failures {bad}")
    return 1 if bad else 0


def main():
    a = sys.argv[1:]
    if len(a) == 2 and a[0] == "verify":
        return verify(a[1])
    if len(a) != 2 or a[0] not in ("seeds", "bridge"):
        print(__doc__)
        return 2
    p = int(a[1])
    assert isprime(p) and p % 4 == 1
    seeds = cap_one_seeds(p)
    cls = es_classes(p)
    print(f"# p={p}: {len(seeds)} cap-one seeds in the box p/4 < x <= 3p/4, x <= y <= 60p; ES triples {len(solutions(p, 4))},"
          f" ES squareclasses {sorted(cls)}")
    for (x, y, Z, r) in seeds:
        c = sqfree_part(x * y * Z)
        sp = splittings(Z, r)
        print(f"SEED p={p} x={x} y={y} Z={Z} r={r} class={c} class_is_ES_class={c in cls} 2-splittings={len(sp)}")
        if a[0] == "bridge":
            res = best_chain(p, x, y, Z, r)
            if res is None:
                print("   no chain found (no admissible splitting, barren component, or caps reached)")
                continue
            d, via5, tri, chain = res
            ct = sqfree_part(tri[0] * tri[1] * tri[2])
            print(f"   chain found: {'3-splitting + merge' if via5 else '2-splitting'}, then {d} flips, merge -> ES triple {tri}"
                  f" class={ct} class_changed={ct != c}")
            print(f"CHAIN {p} | " + " -> ".join(chain))
    return 0


if __name__ == "__main__":
    sys.exit(main())
