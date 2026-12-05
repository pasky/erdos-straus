#!/usr/bin/env python3
"""z84 lane 8 (R2) -- signed / character-weighted solution counts beyond mod 2 (Attack 2a).

For every prime p of a solution file (z84_egypt_descent_enum.c) and every character chi of the group {+-1}^12 of sign
data of a solution, the signed count  W_chi(p) = sum over solutions of chi(solution)  is computed by a Walsh-Hadamard
transform, separately on three populations: all solutions, Type I only, Type II only.  Sign bits of a solution
(t; a, b, C, D) [(C,D) = (c,d) for Type II, (d,e) for Type I; a < b]:
   0 (a/p) = -1      1 (C/p) = -1      2 (D/p) = -1
   3 a odd           4 b odd           5 C odd           6 D odd
   7 a mod 4 >= 2    8 b mod 4 >= 2    9 C mod 4 >= 2   10 D mod 4 >= 2
  11 m = 7 (mod 8)   [m = 4x - p, x the smallest denominator]
All these sums are 0 at odd squares and at 8/11, 8/17, 8/131, 8/241 for the trivial reason that the solution sets are
empty there (primitive shapes), so F1/F2 are automatic; the test is whether some W_chi is NON-ZERO, or non-zero modulo
q in {3,4,5,7,8}, at EVERY prime of the sample.  A character is called TRIVIAL on a population if at every prime of the
sample it is constant on the solutions of that prime, i.e. |W_chi(p)| = N(p) (then non-vanishing is ES itself).
Note W_chi = N (mod 2) for every character.  The sample must contain every prime p = 1 (4) [of M if MONLY] between its
smallest and largest prime; this is asserted, so that a prime without any solution row cannot be silently skipped.
The result is a statement about these 4096 characters, these moduli and the given sample only.
Output: for each population and each modulus (0 = exact vanishing), the number of non-trivial characters that never
vanish, and the non-trivial characters with the fewest vanishing primes.  For the exact case every never-vanishing
character is listed with its sign pattern and bias |W|/N: a biased ("majority") character is non-zero because one kind
of solution outnumbers another, which is not an identity and gives no forcing.
Usage: z84_egypt_descent_signed.py SOLFILE [MONLY]
"""
import sys
from collections import defaultdict
import numpy as np

MSET = {1, 121, 169, 289, 361, 529}
K = 12
NAMES = ["(a/p)", "(C/p)", "(D/p)", "a&1", "b&1", "C&1", "D&1", "a&2", "b&2", "C&2", "D&2", "m=7(8)"]


def leg(a, p):
    return 1 if pow(a % p, (p - 1) // 2, p) == 1 else -1


def wht(v):
    v = v.copy()
    h = 1
    n = len(v)
    while h < n:
        v = v.reshape(-1, 2, h)
        a = v[:, 0, :] + v[:, 1, :]
        b = v[:, 0, :] - v[:, 1, :]
        v = np.stack([a, b], axis=1).reshape(n)
        h *= 2
    return v


def chname(c):
    return "*".join(NAMES[i] for i in range(K) if (c >> i) & 1) or "1"


def main():
    fn = sys.argv[1]
    monly = len(sys.argv) > 2 and sys.argv[2] == "1"
    hist = defaultdict(lambda: np.zeros((3, 1 << K), dtype=np.int64))
    for line in open(fn):
        p, t, A, B, C, D = map(int, line.split())
        if monly and p % 840 not in MSET:
            continue
        x = A * B * D if t == 2 else A * C * D
        m = 4 * x - p
        bits = [leg(A, p) == -1, leg(C, p) == -1, leg(D, p) == -1, A & 1, B & 1, C & 1, D & 1,
                (A >> 1) & 1, (B >> 1) & 1, (C >> 1) & 1, (D >> 1) & 1, m % 8 == 7]
        idx = sum(1 << i for i, b in enumerate(bits) if b)
        h = hist[p]
        h[0, idx] += 1
        h[t, idx] += 1
    primes = sorted(hist)
    n = len(primes)
    from sympy import primerange
    expect = [q for q in primerange(primes[0], primes[-1] + 1) if q % 4 == 1 and (not monly or q % 840 in MSET)]
    assert expect == primes, "sample does not cover every prime of its range"
    print(f"# file {fn} M-only={monly} primes={n} characters={1 << K}")
    pops = ["all", "TypeI", "TypeII"]
    for pi in range(3):
        W = np.stack([wht(hist[p][pi]) for p in primes])          # n x 2^K
        tot = W[:, 0]
        trivial = np.all(np.abs(W) == tot[:, None], axis=0)
        ntriv = int(trivial.sum())
        print(f"## population {pops[pi]}: trivial characters {ntriv}; primes with empty population {int((tot == 0).sum())}")
        for q in (0, 3, 4, 5, 7, 8):
            Z = (W == 0).sum(axis=0) if q == 0 else ((W % q) == 0).sum(axis=0)
            Zn = np.where(trivial, n + 1, Z)
            order = np.argsort(Zn, kind="stable")[:3]
            never = int((Zn == 0).sum())
            best = ", ".join(f"{chname(int(c))}: {int(Zn[c])}" for c in order)
            tz = int(Z[0])
            print(f"   mod {q if q else 'exact'}: non-trivial characters never vanishing: {never};"
                  f" fewest vanishing primes: {best}; plain count vanishes at {tz} primes")
            if q == 0:
                # a never-vanishing signed count is only a "majority" statement unless its size stays bounded:
                # report sign pattern by p mod 8 and the bias |W|/N
                for c in np.nonzero(Zn == 0)[0]:
                    w = W[:, c]
                    ratio = np.abs(w) / np.maximum(tot, 1)
                    pm = np.array([pp % 8 for pp in primes])
                    sg = {r8: (int(((w > 0) & (pm == r8)).sum()), int(((w < 0) & (pm == r8)).sum())) for r8 in (1, 5)}
                    print(f"      never vanishing: {chname(int(c))}: (#W>0, #W<0) for p=1 mod 8: {sg[1]}, p=5 mod 8: {sg[5]};"
                          f" mean |W|/N = {float(ratio.mean()):.3f}; primes with |W| = 1: {int((np.abs(w) == 1).sum())};"
                          f" max |W| = {int(np.abs(w).max())}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
