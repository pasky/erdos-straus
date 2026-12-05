#!/usr/bin/env python3
"""z84 lane 8 -- Attack 2: the 2-flip graph G4(p) on 4-term Egyptian representations of 4/p.

Nodes : multisets x1<=x2<=x3<=x4 of positive integers with sum 1/xi = 4/p  (exhaustive enumeration).
Edges : 2-flips -- replace a pair {xi,xj} by another pair with the same sum 1/xi+1/xj  (the other two terms fixed).
Merge : a node is MERGEABLE iff some pair has 1/xi+1/xj = 1/c  (then 4/p = 1/c + the other two terms: an ES solution).
ES(p) <=> the mergeable set is non-empty.

Reported per prime p = 1 (4):
  nodes, mergeable nodes, connected components (and how many are BARREN = contain no mergeable node), BFS distance (in flips) from the canonical node (p,p,p,p) and from the
  greedy node to the mergeable set, and for each potential Phi in a menu the outcome of STEEPEST DESCENT
  (move to the neighbour of smallest Phi while it is strictly smaller) from each start node:
  'M' = stops at / passes through a mergeable node, 'T(n)' = trapped at a non-mergeable local minimum after n moves.
  The six tested rules (exactly as coded; ties are part of the rule):
    sum        : x1+x2+x3+x4
    max        : (x4, x3, x2, x1) lexicographically  (largest denominator first)
    prod       : x1 x2 x3 x4
    lcm        : lcm(x1..x4)
    min        : (x1, x2, x3, x4) lexicographically  (smallest denominator first)
    minpairnum : (smallest reduced numerator of a pair sum 1/xi+1/xj, then x1+x2+x3+x4)
  For p = 5 (mod 12) the explicit two-flip path of the note (Remark after Lemma 5) is checked: 'twoflip=OK'.
Usage: z84_egypt_descent_flipgraph.py PMAX [PMIN]
"""
import sys
from collections import defaultdict, deque
from fractions import Fraction
from math import gcd, lcm, log
from sympy import factorint, isprime


def two_term(al, be):
    """all (a<=b) with 1/a+1/b = al/be (al/be reduced or not)."""
    g = gcd(al, be)
    al //= g
    be //= g
    out = []
    ds = [1]
    for q, e in factorint(be).items():
        ds = [d * q**j for d in ds for j in range(2 * e + 1)]
    r = (-be) % al
    for d in ds:
        if d <= be and d % al == r:
            a = (d + be) // al
            b2 = be * be // d + be
            if b2 % al == 0:
                out.append((a, b2 // al))
    return out


def nodes_of(p, M=4):
    """all multisets x1<=x2<=x3<=x4 with sum 1/xi = M/p (any positive integers p, M)."""
    N = set()
    for x1 in range(p // M + 1, 4 * p // M + 1):
        a1, b1 = M * x1 - p, p * x1          # remainder a1/b1 > 0
        lo = max(x1, b1 // a1 + 1)
        hi = 3 * b1 // a1
        for x2 in range(lo, hi + 1):
            al = a1 * x2 - b1
            be = b1 * x2
            if al <= 0:
                continue
            for (x3, x4) in two_term(al, be):
                if x3 >= x2:
                    N.add((x1, x2, x3, x4))
    return N


def mergeable(nd):
    for i in range(4):
        for j in range(i + 1, 4):
            if (nd[i] * nd[j]) % (nd[i] + nd[j]) == 0:
                return True
    return False


def compl_pairs(nd):
    out = []
    for i in range(4):
        for j in range(i + 1, 4):
            out.append(tuple(nd[k] for k in range(4) if k != i and k != j))
    return out


POT = {
    "sum": lambda nd: sum(nd),
    "max": lambda nd: (nd[3], nd[2], nd[1], nd[0]),
    "prod": lambda nd: nd[0] * nd[1] * nd[2] * nd[3],
    "lcm": lambda nd: lcm(*nd),
    "min": lambda nd: nd,                      # lexicographic: lower the smallest denominator first
    "minpairnum": None,   # filled below
}


def minpairnum(nd):
    best = None
    for i in range(4):
        for j in range(i + 1, 4):
            num = Fraction(1, nd[i]) + Fraction(1, nd[j])
            if best is None or num.numerator < best:
                best = num.numerator
    return (best, sum(nd))


POT["minpairnum"] = minpairnum


def analyse(p):
    N = nodes_of(p)
    idx = defaultdict(list)                  # complementary pair -> nodes containing it
    for nd in N:
        for cp in set(compl_pairs(nd)):
            idx[cp].append(nd)
    merg = {nd for nd in N if mergeable(nd)}
    # components (union-find over cliques)
    par = {nd: nd for nd in N}

    def find(a):
        while par[a] != a:
            par[a] = par[par[a]]
            a = par[a]
        return a
    for cp, lst in idx.items():
        r = find(lst[0])
        for nd in lst[1:]:
            par[find(nd)] = r
    roots = {find(nd) for nd in N}
    good = {find(nd) for nd in merg}
    comps = f"{len(roots)}({len(roots) - len(good)}barren)"

    def bfs(start):
        dist = {start: 0}
        dq = deque([start])
        done = set()
        while dq:
            u = dq.popleft()
            if u in merg:
                return dist[u]
            for cp in set(compl_pairs(u)):
                if cp in done:
                    continue
                done.add(cp)
                for v in idx[cp]:
                    if v not in dist:
                        dist[v] = dist[u] + 1
                        dq.append(v)
        return None

    def descend(start, phi):
        u, steps = start, 0
        while True:
            if u in merg:
                return "M"
            best, bv = None, phi(u)
            for cp in set(compl_pairs(u)):
                for v in idx[cp]:
                    pv = phi(v)
                    if pv < bv:
                        best, bv = v, pv
            if best is None:
                return f"T({steps})"
            u, steps = best, steps + 1

    canon = (p, p, p, p)
    # greedy node: repeatedly subtract the largest unit fraction, 4 terms
    r = Fraction(4, p)
    gr = []
    for _ in range(3):
        x = -(-r.denominator // r.numerator)
        gr.append(x)
        r -= Fraction(1, x)
        if r == 0:
            break
    greedy = None
    if r != 0 and r.numerator == 1:
        greedy = tuple(sorted(gr + [r.denominator]))
    starts = [("canon", canon)] + ([("greedy", greedy)] if greedy in N else [])
    res = []
    for sname, s in starts:
        res.append(f"{sname}:dist={bfs(s)}")
        for pn, phi in POT.items():
            res.append(f"{sname}/{pn}={descend(s, phi)}")
    if p % 12 == 5:
        h = (p + 1) // 2
        A = tuple(sorted((h, p * h, p, p)))
        B = tuple(sorted(((p + 1) // 3, p * (p + 1), p * h, p)))
        okp = (A in N and B in N and B in merg
               and tuple(sorted((p, p))) in set(compl_pairs(A)) and tuple(sorted((p, p))) in set(compl_pairs(canon))
               and tuple(sorted((p * h, p))) in set(compl_pairs(A)) and tuple(sorted((p * h, p))) in set(compl_pairs(B)))
        res.append("twoflip=" + ("OK" if okp else "FAIL"))
    nmin = {pn: sum(1 for nd in N if all(phi(v) >= phi(nd) for cp in set(compl_pairs(nd)) for v in idx[cp]) and nd not in merg)
            for pn, phi in POT.items()} if len(N) <= 60000 else {}
    return len(N), len(merg), comps, res, nmin


def main():
    PMAX = int(sys.argv[1])
    PMIN = int(sys.argv[2]) if len(sys.argv) > 2 else 5
    print("# p nodes mergeable components | per-start results | non-mergeable local minima per potential")
    for p in range(PMIN, PMAX + 1):
        if p % 4 == 1 and isprime(p):
            n, m, c, res, nmin = analyse(p)
            print(p, n, m, c, "|", " ".join(res), "|", " ".join(f"{k}:{v}" for k, v in nmin.items()))
            sys.stdout.flush()


if __name__ == "__main__":
    main()
