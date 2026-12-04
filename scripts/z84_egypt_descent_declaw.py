#!/usr/bin/env python3
"""z84 lane 8 -- "decorated odd count" law search (Attack 1).

A Zagier two-involution proof of ES(p) is equivalent to exhibiting a decorated set F(p) of ES solutions with
|F(p)| odd (note section 2).  This script tests, on the exhaustive solution lists produced by
z84_egypt_descent_enum.c, whether ANY decoration measurable with respect to a menu of residue data works.

For a menu (a function  solution -> cell key)  let N[p][cell] = number of solutions of 4/p in the cell.
  F_q test (q = 2, 3):  is the all-ones vector in the F_q-column span of N?  (<=> some F_q-combination of the
       cell counts is = 1 mod q at every prime of the sample; q = 2 is exactly "a union of cells of odd size")
  Q test:               is the all-ones vector in the Q-column span (rank mod two 61-bit primes)?
  classical test (q=2): does the F_2-column span of N meet the span of the classical columns
       {1, [p=5 mod 8], [p = 9..15 mod 16], [2 quartic residue], [p=1 mod 3], [(p/5)=1], [(p/7)=1], [h(-4p)/2.. via x^2+..]}
       nontrivially?  (a parity formula "decorated count = classical bit")
A planted-law control (ones + a random combination of real columns, appended as an extra cell) checks that the
linear algebra does detect a law when there is one.

Usage: z84_egypt_descent_declaw.py SOLFILE [MONLY]
   SOLFILE lines "p t A B C D" (t=2: a b c d ; t=1: a b d e);  MONLY=1 keeps only p in M mod 840.
"""
import sys
import random
from collections import defaultdict

MSET = {1, 121, 169, 289, 361, 529}


def leg(a, p):
    a %= p
    if a == 0:
        return 0
    return 1 if pow(a, (p - 1) // 2, p) == 1 else -1


def menus():
    """cell-key functions of (p, t, A, B, C, D);  for t=2 (a,b,c,d), for t=1 (a,b,d,e); a<b."""
    def m_of(p, t, A, B, C, D):
        # modulus m = 4x - p of the smallest denominator x
        x = A * B * D if t == 2 else A * C * D
        return 4 * x - p, x
    M = {}
    M["mod4(a,b,C,D)"] = lambda p, t, A, B, C, D: (t, A % 4, B % 4, C % 4, D % 4)
    M["legendre(a,b,C,D)"] = lambda p, t, A, B, C, D: (t, leg(A, p), leg(B, p), leg(C, p), leg(D, p))
    M["par(a,b,C,D)xleg(ab,C,D)"] = lambda p, t, A, B, C, D: (
        t, A % 2, B % 2, C % 2, D % 2, leg(A * B, p), leg(C, p), leg(D, p))
    M["small(a,C,D)"] = lambda p, t, A, B, C, D: (t, min(A, 4), min(C, 4), min(D, 4))
    M["mod8(a,b)"] = lambda p, t, A, B, C, D: (t, A % 8, B % 8)
    M["mod8(C,D)"] = lambda p, t, A, B, C, D: (t, C % 8, D % 8)
    M["mod8(a+b,ab)"] = lambda p, t, A, B, C, D: (t, (A + B) % 8, (A * B) % 8)
    M["mod3(a,b,C,D)"] = lambda p, t, A, B, C, D: (t, A % 3, B % 3, C % 3, D % 3)
    M["mod5(C,D)"] = lambda p, t, A, B, C, D: (t, C % 5, D % 5)
    M["mod7(C,D)"] = lambda p, t, A, B, C, D: (t, C % 7, D % 7)
    def mm(p, t, A, B, C, D):
        m, x = m_of(p, t, A, B, C, D)
        return (t, m % 16, x % 4, leg(x, p))
    M["(m mod 16, x mod 4, (x/p))"] = mm
    def m840(p, t, A, B, C, D):
        m, x = m_of(p, t, A, B, C, D)
        return (t, m % 3, m % 5, m % 7, m % 8)
    M["m mod (3,5,7,8)"] = m840
    # QR-orientation menus (note Lemma 2: exactly one of a,b is a quadratic residue mod p, so (a/p) orients the pair)
    M["orient x mod4(a,b,C,D)"] = lambda p, t, A, B, C, D: (t, leg(A, p), A % 4, B % 4, C % 4, D % 4)
    M["orient x mod8(a,b)"] = lambda p, t, A, B, C, D: (t, leg(A, p), A % 8, B % 8)
    M["orient x par(a,b,C,D) x leg(C,D)"] = lambda p, t, A, B, C, D: (
        t, leg(A, p), A % 2, B % 2, C % 2, D % 2, leg(C, p), leg(D, p))
    return M


def rank_mod(rows, q):
    """rank over F_q of a list of row vectors (lists of ints); Gaussian elimination."""
    rows = [[v % q for v in r] for r in rows]
    ncol = len(rows[0]) if rows else 0
    rk = 0
    for c in range(ncol):
        piv = None
        for i in range(rk, len(rows)):
            if rows[i][c]:
                piv = i
                break
        if piv is None:
            continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        inv = pow(rows[rk][c], q - 2, q)
        pr = [(v * inv) % q for v in rows[rk]]
        rows[rk] = pr
        for i in range(len(rows)):
            if i != rk and rows[i][c]:
                f = rows[i][c]
                ri = rows[i]
                rows[i] = [(ri[j] - f * pr[j]) % q for j in range(ncol)]
        rk += 1
        if rk == len(rows):
            break
    return rk


def rank2(cols_as_ints):
    """F_2 rank of column vectors given as python ints (bit i = prime i)."""
    basis = {}
    rk = 0
    for v in cols_as_ints:
        while v:
            h = v.bit_length() - 1
            if h in basis:
                v ^= basis[h]
            else:
                basis[h] = v
                rk += 1
                break
    return rk


CL_NAMES = ["1", "p=5(8)", "p=9,13(16)", "p=1(3)", "(p/5)=1", "(p/7)=1", "(p/11)=1", "(p/13)=1",
            "2 quartic res", "3 quartic res", "5 quartic res"]


def dependencies(cl_cols, cell_names, cell_cols):
    """all F_2-dependencies found when inserting classical columns first, then cell columns (one per dependent column)."""
    basis = {}
    deps = []

    def red(v, combo):
        while v:
            h = v.bit_length() - 1
            if h not in basis:
                return v, combo
            bv, bc = basis[h]
            v ^= bv
            combo = combo ^ bc
        return 0, combo
    for j, c in enumerate(cl_cols):
        v, co = red(c, frozenset([("cl", CL_NAMES[j])]))
        if v:
            basis[v.bit_length() - 1] = (v, co)
    for k, c in zip(cell_names, cell_cols):
        v, co = red(c, frozenset([("cell",) + tuple(k[1:])]))
        if v:
            basis[v.bit_length() - 1] = (v, co)
        else:
            deps.append(sorted(co, key=str))
    return deps


def classical_bits(p):
    b = [1, int(p % 8 == 5), int(p % 16 in (9, 13)), int(p % 3 == 1), int(leg(p, 5) == 1), int(leg(p, 7) == 1),
         int(leg(p, 11) == 1), int(leg(p, 13) == 1)]
    # quartic character of 2 (p = 1 mod 8) and of -1 type bit: 2^((p-1)/4) = 1 ?
    b.append(int(pow(2, (p - 1) // 4, p) == 1))
    b.append(int(pow(3, (p - 1) // 4, p) == 1))
    b.append(int(pow(5, (p - 1) // 4, p) == 1))
    return b


def main():
    fn = sys.argv[1]
    monly = len(sys.argv) > 2 and sys.argv[2] == "1"
    sols = defaultdict(list)
    with open(fn) as f:
        for line in f:
            p, t, A, B, C, D = map(int, line.split())
            if monly and p % 840 not in MSET:
                continue
            sols[p].append((t, A, B, C, D))
    primes = sorted(sols)
    n = len(primes)
    print(f"# file {fn}  M-only={monly}  primes={n}  range=[{primes[0]},{primes[-1]}]  solutions={sum(len(v) for v in sols.values())}")
    ones_int = (1 << n) - 1
    cl = [classical_bits(p) for p in primes]
    ncl = len(cl[0])
    cl_cols = [sum((cl[i][j] & 1) << i for i in range(n)) for j in range(ncl)]
    rk_cl = rank2(cl_cols)
    Q1, Q2 = (1 << 61) - 1, (1 << 89) - 1
    rng = random.Random(84)
    pooled = {}
    print("# menu | cells | F2: rank, rank+ones, LAW? | F3: rank, rank+ones, LAW? | Q: rank, rank+ones, LAW? | classical F2: rank+cl - rank - rk_cl (0 = no parity formula) | planted control detected")
    for name, key in list(menus().items()) + [("POOLED(all menus)", None)]:
        if key is not None:
            cells = {}
            N = [defaultdict(int) for _ in range(n)]
            for i, p in enumerate(primes):
                for (t, A, B, C, D) in sols[p]:
                    k = (name,) + tuple(key(p, t, A, B, C, D))
                    N[i][k] += 1
                    cells[k] = 1
            cl_list = sorted(cells)
            cols = {k: [N[i].get(k, 0) for i in range(n)] for k in cl_list}
            pooled.update(cols)
        else:
            cols = pooled
            cl_list = sorted(cols)
        K = len(cl_list)
        c2 = [sum((cols[k][i] & 1) << i for i in range(n)) for k in cl_list]
        r2 = rank2(c2)
        r2o = rank2(c2 + [ones_int])
        r2c = rank2(c2 + cl_cols)
        # planted control: ones XOR random subset of real columns must be detected as a law
        planted = ones_int
        for v in rng.sample(c2, min(5, len(c2))):
            planted ^= v
        ctl = rank2(c2 + [planted] + [ones_int]) == rank2(c2 + [planted])
        if K <= 700:
            rowsZ = [[cols[k][i] for k in cl_list] for i in range(n)]
            r3 = rank_mod([r[:] for r in rowsZ], 3)
            r3o = rank_mod([r + [1] for r in rowsZ], 3)
            rq = rank_mod([r[:] for r in rowsZ], Q1)
            rqo = rank_mod([r + [1] for r in rowsZ], Q1)
            rq2 = rank_mod([r[:] for r in rowsZ], Q2)
            rqo2 = rank_mod([r + [1] for r in rowsZ], Q2)
            s3 = f"{r3}, {r3o}, {'LAW' if r3 == r3o else 'no'}"
            sq = f"{rq}, {rqo}, {'LAW' if (rq == rqo or rq2 == rqo2) else 'no'}"
        else:
            s3 = sq = "skipped (K>700)"
        print(f"{name} | {K} | {r2}, {r2o}, {'LAW' if r2 == r2o else 'no'} | {s3} | {sq} | {r2 + rk_cl - r2c} | {ctl}")
        if K <= 200 and (r2 < K or r2 + rk_cl - r2c > 0):
            for dep in dependencies(cl_cols, cl_list, c2):
                print("#   DEP (sum = 0 mod 2 on the whole sample):", dep)
        sys.stdout.flush()


if __name__ == "__main__":
    main()
