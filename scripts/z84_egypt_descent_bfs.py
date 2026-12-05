#!/usr/bin/env python3
"""z84 lane 8 (R2) -- on-the-fly breadth-first search in the 2-flip graph G4(p) of 4-term representations of 4/p.

Nodes are sorted 4-tuples x1<=x2<=x3<=x4 with sum 1/xi = 4/p; a flip re-splits one pair keeping its sum (Lemma 5 of the
note: the re-splittings of a pair with reduced sum al/be are the divisors dl | be^2, dl = -be (mod al)).  A node is
MERGEABLE if some pair sums to a unit fraction (then the node collapses to an ES triple).

  dist P [SEED] [MAXDEPTH=8] [THRESHOLD=400000]
      flip distance from the seed to the mergeable set, by level-synchronous BFS: all nodes of level k are expanded
      (all six pairs, all admissible divisors) before level k+1 is examined, so the first level containing a mergeable
      node is the distance.  SEED = canon (p,p,p,p) [default] | greedy (greedy 4-term node, p = 1 mod 8) | x1,x2,x3,x4.
      Output: one summary line
          P seed=SEED dist=K EXACT|UPPER-BOUND(divisor cap hit) levels=[...] nodes=N      and one line
          CERT P | node0 -> node1 -> ... -> nodeK | merge i j        (a path of K flips and the mergeable pair), or
          P seed=SEED BARREN EXACT levels=[...] nodes=N    (the whole connected component of the seed was enumerated,
                                                             no cap was hit, and it contains no mergeable node), or
          P seed=SEED UNDETERMINED (cap reached) ...         (exit status 3).
      Caps: a pair whose be^2 has more than 2*10^6 divisors is skipped (then a later hit is only an UPPER BOUND and an
      empty frontier is UNDETERMINED); the search stops BETWEEN levels when the depth reaches MAXDEPTH or the number
      of nodes seen exceeds THRESHOLD (a level is always completed, so more than THRESHOLD nodes can be held).
  batch LO HI [M=0] [SEED=canon] [MAXDEPTH=10] [THRESHOLD=200000]      (or: batch list FILE [M] [SEED] ...)
      the same for every prime p = 1 (4), LO <= p <= HI (M = 1: only p mod 840 in {1,121,169,289,361,529};
      SEED = greedy: only p = 1 mod 8).  Exit status 3 if some prime is UNDETERMINED.
      The archived files were produced with MAXDEPTH = 12 and THRESHOLD = 300000 (canon, all / M), 200000 (hard, greedy).
  skeleton LO HI
      check Theorem 7 of the note for every prime p = 1 (4), LO <= p <= HI, with h = (p+1)/2:
        (a) (p,p,p,p) has the single neighbour A = (h,p,p,ph);
        (b) the reduced sums of the pairs (h,p), (p,ph) of A are (3h-1)/(ph), (h+1)/(ph), and the neighbours of A are
            (p,p,p,p), B = (h,h,ph,ph) and one node for each divisor pair {dl, p^2h^2/dl} other than {h^2,p^2}, resp.
            {p,ph^2}, with dl = -ph mod 3h-1, resp. mod h+1;
        (c) the neighbours of B are A, C(dl) (dl | h^2, dl < h), C'(ep) (ep | p^2h^2, ep < ph): 2 tau(h^2) nodes in all;
        (d) for dl | h^2, dl < h, D(dl) = (u,v,pu,pv), u=(h+dl)/2, v=hu/dl, is a neighbour of C(dl); if dl | h and
            h/dl = 3 (mod 4) it is mergeable with ES triple (u, pu, pu/(2 dl));
        (e) F = (x0,px0,px0,px0), x0=(p+3)/4, is a neighbour of D(1).
      Exit 1 on any violation.
  verify FILE SEED LO HI MODE
      audit an archived file against its declared population, by exact arithmetic only (no search):
        MODE = all | M | 1mod24 | 1mod8 | list:FILE  selects the expected primes p = 1 (4) in [LO, HI];
        * the primes of the summary lines are exactly the expected primes, each once; no UNDETERMINED line;
        * every CERT line: four sorted positive integers per node, reciprocal sum 4/p, first node = the declared SEED
          node of p, consecutive nodes distinct and sharing two entries (a flip), 0 <= i < j < 4, last node mergeable
          at (i, j), no earlier node mergeable;
        * if the file contains CERT lines: every summary line "dist=K" has exactly one CERT line, with exactly K
          flips, and BARREN lines have none; a file without CERT lines is reported as "summaries only".
      A valid certificate proves "distance <= K from the declared seed"; it does not prove minimality.
      Exit 1 on any failure (including an empty file).
Factorisations of the entries of expanded nodes are obtained with sympy.factorint and cached.
"""
import sys
from collections import deque
from fractions import Fraction
from math import gcd
from sympy import factorint, isprime

FACT = {}


def fact(n):
    f = FACT.get(n)
    if f is None:
        f = FACT[n] = factorint(n)
    return f


def pair_reduced(a, b):
    g = gcd(a * b, a + b)
    return (a + b) // g, a * b // g, g


def splits(a, b, limit=None):
    """all (u<=v) with 1/u+1/v = 1/a+1/b, as a list; None if the divisor count exceeds limit."""
    al, be, g = pair_reduced(a, b)
    f = dict(fact(a))
    for q, e in fact(b).items():
        f[q] = f.get(q, 0) + e
    gg = g
    for q in list(f):
        while gg % q == 0:
            gg //= q
            f[q] -= 1
    assert gg == 1
    tau = 1
    for e in f.values():
        tau *= 2 * e + 1
    if limit is not None and tau > limit:
        return None
    ds = [1]
    for q, e in f.items():
        if e:
            ds = [d * q**j for d in ds for j in range(2 * e + 1)]
    r = (-be) % al
    out = []
    for d in ds:
        if d <= be and d % al == r:
            u = (d + be) // al
            v = (be * be // d + be) // al
            out.append((u, v))
    return out


def mergeable(nd):
    for i in range(4):
        for j in range(i + 1, 4):
            if (nd[i] * nd[j]) % (nd[i] + nd[j]) == 0:
                return (i, j)
    return None


def neighbours(nd, limit=None):
    out = set()
    capped = False
    for i in range(4):
        for j in range(i + 1, 4):
            rest = [nd[k] for k in range(4) if k != i and k != j]
            sp = splits(nd[i], nd[j], limit)
            if sp is None:
                capped = True
                continue
            for (u, v) in sp:
                nn = tuple(sorted(rest + [u, v]))
                if nn != nd:
                    out.add(nn)
    return out, capped


def seed_node(p, seed):
    if seed == "canon":
        return (p, p, p, p)
    if seed == "greedy":
        r = Fraction(4, p)
        gr = []
        for _ in range(3):
            x = -(-r.denominator // r.numerator)
            gr.append(x)
            r -= Fraction(1, x)
        assert r.numerator == 1, "greedy does not give exactly four terms"
        return tuple(sorted(gr + [r.denominator]))
    nd = tuple(sorted(int(t) for t in seed.split(",")))
    if len(nd) != 4 or min(nd) <= 0 or sum(Fraction(1, t) for t in nd) != Fraction(4, p):
        raise ValueError("seed must consist of four positive integers with reciprocal sum 4/p")
    return nd


def bfs(p, seed="canon", maxdepth=8, maxnodes=400000, limit=2000000, quiet=False):
    s = seed_node(p, seed)
    parent = {s: None}
    level = [s]
    sizes = [1]
    depth = 0
    hit = s if mergeable(s) else None
    undet = False
    while hit is None and depth < maxdepth:
        nxt = []
        for nd in level:
            nb, capped = neighbours(nd, limit)
            undet = undet or capped
            for nn in nb:
                if nn not in parent:
                    parent[nn] = nd
                    nxt.append(nn)
                    if hit is None and mergeable(nn):
                        hit = nn
        depth += 1
        sizes.append(len(nxt))
        level = nxt
        if hit is None and (len(parent) > maxnodes or not level):
            break
    if hit is None:
        if not level and not undet:
            # the whole connected component of the seed has been enumerated and contains no mergeable node
            if not quiet:
                print(f"{p} seed={seed} BARREN EXACT levels={sizes} nodes={len(parent)}")
            return -1, sizes, sorted(parent)
        if not quiet:
            print(f"{p} seed={seed} UNDETERMINED (cap reached) depth={depth} levels={sizes} nodes={len(parent)}")
        return None, sizes, None
    path = []
    nd = hit
    while nd is not None:
        path.append(nd)
        nd = parent[nd]
    path.reverse()
    i, j = mergeable(hit)
    status = "EXACT" if not undet else "UPPER-BOUND(divisor cap hit)"
    if not quiet:
        print(f"{p} seed={seed} dist={depth} {status} levels={sizes} nodes={len(parent)}")
        print(f"CERT {p} | " + " -> ".join(",".join(map(str, t)) for t in path) + f" | merge {i} {j}")
    return depth, sizes, (path, i, j)


def expected_primes(lo, hi, mode):
    if mode.startswith("list:"):
        ps = [int(t) for t in open(mode[5:]).read().split()]
        return sorted(q for q in ps if lo <= q <= hi)
    out = []
    for q in range(lo, hi + 1):
        if q % 4 != 1 or not isprime(q):
            continue
        if mode == "M" and q % 840 not in (1, 121, 169, 289, 361, 529):
            continue
        if mode == "1mod24" and q % 24 != 1:
            continue
        if mode == "1mod8" and q % 8 != 1:
            continue
        out.append(q)
    return out


def verify(fn, seed, lo, hi, mode):
    if mode not in ("all", "M", "1mod24", "1mod8") and not mode.startswith("list:"):
        print("unknown MODE")
        return 1
    summ = {}
    certs = {}
    bad = 0
    for line in open(fn):
        w = line.split()
        if not w:
            continue
        if w[0] == "CERT":
            try:
                head, chain, mg = line[5:].split("|")
                p = int(head)
                nodes = [tuple(int(t) for t in part.split(",")) for part in chain.split("->")]
                i, j = (int(t) for t in mg.split()[1:3])
            except ValueError:
                bad += 1
                print("MALFORMED", line.strip()[:100])
                continue
            ok = isprime(p) and p not in certs and 0 <= i < j < 4
            for nd in nodes:
                ok = ok and len(nd) == 4 and min(nd) > 0 and tuple(sorted(nd)) == nd
                ok = ok and sum(Fraction(1, t) for t in nd) == Fraction(4, p)
            ok = ok and nodes[0] == seed_node(p, seed)
            for x, y in zip(nodes, nodes[1:]):
                cx = list(x)
                common = 0
                for t in y:
                    if t in cx:
                        cx.remove(t)
                        common += 1
                ok = ok and x != y and common >= 2
            ok = ok and all(mergeable(nd) is None for nd in nodes[:-1])
            if ok:
                last = nodes[-1]
                ok = (last[i] * last[j]) % (last[i] + last[j]) == 0
            if ok:
                wv = last[i] * last[j] // (last[i] + last[j])
                tri = [wv] + [last[k] for k in range(4) if k not in (i, j)]
                ok = sum(Fraction(1, t) for t in tri) == Fraction(4, p)
            if not ok:
                bad += 1
                print("INVALID CERT", line.strip()[:100])
            else:
                certs[p] = len(nodes) - 1
        else:
            try:
                p = int(w[0])
            except ValueError:
                bad += 1
                print("UNRECOGNISED LINE", line.strip()[:100])
                continue
            if p in summ or w[1] != f"seed={seed}" or w[2] == "UNDETERMINED":
                bad += 1
                print("BAD SUMMARY", line.strip()[:100])
                continue
            summ[p] = -1 if w[2] == "BARREN" else int(w[2].split("=")[1])
    exp = expected_primes(lo, hi, mode)
    if sorted(summ) != exp:
        bad += 1
        print(f"COVERAGE MISMATCH: {len(summ)} summary primes, {len(exp)} expected")
    if certs:
        for p, k in summ.items():
            if (k >= 0) != (p in certs) or (k >= 0 and certs[p] != k):
                bad += 1
                print("SUMMARY/CERT MISMATCH", p)
        for p in certs:
            if p not in summ:
                bad += 1
                print("CERT WITHOUT SUMMARY", p)
    if not summ:
        bad += 1
    nb = sum(1 for k in summ.values() if k < 0)
    print(f"# verify {fn}: seed {seed}, population {mode} in [{lo},{hi}]: {len(summ)} summary primes ({nb} barren),"
          f" {len(certs)} certificates{'' if certs else ' (summaries only)'}, failures {bad}")
    return bad


def skeleton(lo, hi):
    from sympy import divisors
    bad = n = 0
    for p in range(lo, hi + 1):
        if p % 4 != 1 or not isprime(p):
            continue
        n += 1
        FACT.clear()
        h = (p + 1) // 2
        x0 = (p + 3) // 4
        canon = (p, p, p, p)
        A = tuple(sorted((h, p, p, p * h)))
        Bn = (h, h, p * h, p * h)
        ok = neighbours(canon)[0] == {A}
        ok = ok and pair_reduced(h, p)[:2] == (3 * h - 1, p * h) and pair_reduced(p, p * h)[:2] == (h + 1, p * h)
        dv = divisors(p * p * h * h)
        be = p * h
        exp = {canon, Bn}
        for dl in dv:
            if dl <= be and dl % (3 * h - 1) == (-be) % (3 * h - 1):
                exp.add(tuple(sorted(((dl + be) // (3 * h - 1), (be * be // dl + be) // (3 * h - 1), p, p * h))))
            if dl <= be and dl % (h + 1) == (-be) % (h + 1):
                exp.add(tuple(sorted(((dl + be) // (h + 1), (be * be // dl + be) // (h + 1), h, p))))
        exp.discard(A)
        ok = ok and neighbours(A)[0] == exp
        dh = divisors(h * h)
        expB = {A}
        for dl in dh:
            if dl < h:
                expB.add(tuple(sorted(((h + dl) // 2, (h + h * h // dl) // 2, p * h, p * h))))
        for ep in dv:
            if ep < be:
                expB.add(tuple(sorted((h, h, (be + ep) // 2, (be + be * be // ep) // 2))))
        ok = ok and neighbours(Bn)[0] == expB and len(expB) == 2 * len(dh)
        for dl in dh:
            if dl < h:
                u = (h + dl) // 2
                v = h * u // dl
                C = tuple(sorted((u, v, p * h, p * h)))
                D = tuple(sorted((u, v, p * u, p * v)))
                ok = ok and h * u % dl == 0 and D in neighbours(C)[0]
                if h % dl == 0 and (h // dl) % 4 == 3:
                    ok = ok and u % (2 * dl) == 0 and mergeable(D) is not None
                    ok = ok and Fraction(1, u) + Fraction(1, p * u) + Fraction(2 * dl, p * u) == Fraction(4, p)
        D1 = tuple(sorted((x0, h * x0, p * x0, p * h * x0)))
        ok = ok and tuple(sorted((x0, p * x0, p * x0, p * x0))) in neighbours(D1)[0]
        if not ok:
            bad += 1
            print("SKELETON FAIL", p)
    print(f"# skeleton check, primes p = 1 (4) in [{lo},{hi}]: {n} primes, violations {bad}")
    return bad


if __name__ == "__main__":
    a = sys.argv[1:]
    if a and a[0] == "dist":
        p = int(a[1])
        seed = a[2] if len(a) > 2 else "canon"
        md = int(a[3]) if len(a) > 3 else 8
        mn = int(a[4]) if len(a) > 4 else 400000
        d, _, _ = bfs(p, seed, md, mn)
        sys.exit(3 if d is None else 0)
    elif a and a[0] == "batch":
        if a[1] == "list":
            ps = [int(t) for t in open(a[2]).read().split()]
            rest = a[3:]
        else:
            ps = [q for q in range(int(a[1]), int(a[2]) + 1) if q % 4 == 1 and isprime(q)]
            rest = a[3:]
        monly = len(rest) > 0 and rest[0] == "1"
        seed = rest[1] if len(rest) > 1 else "canon"
        md = int(rest[2]) if len(rest) > 2 else 10
        mn = int(rest[3]) if len(rest) > 3 else 200000
        und = 0
        for q in ps:
            if monly and q % 840 not in (1, 121, 169, 289, 361, 529):
                continue
            if seed == "greedy" and q % 8 != 1:
                continue
            FACT.clear()
            d, _, _ = bfs(q, seed, md, mn)
            und += d is None
            sys.stdout.flush()
        sys.exit(3 if und else 0)
    elif a and a[0] == "skeleton":
        sys.exit(1 if skeleton(int(a[1]), int(a[2])) else 0)
    elif len(a) == 6 and a[0] == "verify":
        sys.exit(1 if verify(a[1], a[2], int(a[3]), int(a[4]), a[5]) else 0)
    print(__doc__)
    sys.exit(2)
