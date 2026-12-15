#!/usr/bin/env python3
"""z110 NOVA: census of the one-opaque-prime certificate (OPC) of notes/z110/NOVA.md, Lemma C.

For a prime p = 1 (4) and a window m = 3 (4), k = (p+m)/4 (so gcd(k,m)=1):
  OPC(p,m): some prime l | k has Jacobi (l/m) = -1 and, with L = k / l^{v_l(k)}, the ratio set
            R(L) = { a/b mod m : a,b coprime, ab | L }  contains  ker(Jacobi_m) = { x in (Z/m)^* : (x/m)=+1 }.
  OPC  ==> Type II solution with smallest denominator k (Lemma C);  the script re-derives and verifies the solution.
  strict OPC: additionally (m/p) = -1 (then the prime l exists automatically by reciprocity).
Usage: uv run --offline --no-project python scripts/z110_nova_opc.py PMAX [MMAX=999] [all|M]
  'M' (default) restricts to Mordell classes p mod 840 in {1,121,169,289,361,529}; 'all' = all primes p = 1 (4).
Output: counts and the list of primes with no OPC window m <= MMAX, each tagged with its least Type II window
(least m such that a Type II solution with x=(p+m)/4 exists; exhaustive in m <= (p+4)/3).
"""
import sys
from math import gcd

def jacobi(a, n):
    a %= n; r = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5): r = -r
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3: r = -r
        a %= n
    return r if n == 1 else 0

def main():
    PMAX = int(sys.argv[1]); MMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 999
    mode = sys.argv[3] if len(sys.argv) > 3 else 'M'
    KMAX = (PMAX + MMAX) // 4 + 2
    spf = list(range(KMAX + 1))
    i = 2
    while i * i <= KMAX:
        if spf[i] == i:
            for j in range(i * i, KMAX + 1, i):
                if spf[j] == j: spf[j] = i
        i += 1
    # primes up to PMAX by a plain sieve
    sv = bytearray([1]) * (PMAX + 1); sv[0] = sv[1] = 0
    i = 2
    while i * i <= PMAX:
        if sv[i]: sv[i * i::i] = bytearray(len(range(i * i, PMAX + 1, i)))
        i += 1
    MORD = {1, 121, 169, 289, 361, 529}
    def fac(n):
        f = {}
        while n > 1:
            q = spf[n]; f[q] = f.get(q, 0) + 1; n //= q
        return f
    kercache = {}
    def ker(m):
        if m not in kercache:
            kercache[m] = frozenset(x for x in range(1, m) if gcd(x, m) == 1 and jacobi(x, m) == 1)
        return kercache[m]
    def ratio_set(f, m, skip):
        R = {1}
        for q, v in f.items():
            if q == skip: continue
            qi = pow(q, -1, m); pw = [1]
            for _ in range(v): pw.append(pw[-1] * q % m)
            ipw = [1]
            for _ in range(v): ipw.append(ipw[-1] * qi % m)
            mult = set(pw) | set(ipw)
            R = {x * y % m for x in R for y in mult}
        return R
    def typeII_at(p, m, k, f):
        # exact: coprime a,b with ab | k and m | a+b  <=>  -1 in ratio set of k
        return (m - 1) in ratio_set(f, m, None)
    nP = nstrict = nopc = 0; miss = []; firstwin = {}
    for p in range(5, PMAX + 1, 4):
        if not sv[p]: continue
        if mode == 'M' and p % 840 not in MORD: continue
        nP += 1
        got = gots = None
        for m in range(3, min(MMAX, (p + 4) // 3) + 1, 4):
            k = (p + m) // 4
            f = fac(k)
            K = ker(m); need = len(K)
            tot = 1
            for q, v in f.items(): tot *= 2 * v + 1
            if tot < need: continue
            for l in f:
                if jacobi(l, m) != -1: continue
                R = ratio_set(f, m, l)
                if K <= R:
                    assert typeII_at(p, m, k, f), (p, m)      # Lemma C replay
                    if got is None: got = m
                    if gots is None and jacobi(m % p, p) == -1: gots = m
                    break
            if gots is not None: break
        if got is not None: nopc += 1
        if gots is not None: nstrict += 1
        if got is None or gots is None:
            # least Type II window, exhaustive
            lw = None
            for m in range(3, (p + 4) // 3 + 1, 4):
                k = (p + m) // 4
                if k > KMAX:  # factor by trial division beyond the table
                    f = {}; n = k; d = 2
                    while d * d <= n:
                        while n % d == 0: f[d] = f.get(d, 0) + 1; n //= d
                        d += 1
                    if n > 1: f[n] = f.get(n, 0) + 1
                else: f = fac(k)
                if typeII_at(p, m, k, f): lw = m; break
            miss.append((p, got, gots, lw))
    print(f"mode={mode} PMAX={PMAX} MMAX={MMAX}: primes={nP}; with OPC window: {nopc}; with strict OPC window: {nstrict}")
    print("primes lacking a strict OPC window (p, least OPC m, least strict OPC m, least Type II window m):")
    for t in miss: print("  ", t)

if __name__ == "__main__":
    main()
