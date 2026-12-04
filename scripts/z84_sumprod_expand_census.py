"""z84 lane 6: census of the pigeonhole statement PC (notes/z84/SUMPROD_EXPAND.md §4).

PC_M(p):  exists an integer x in (p/M, 3p/M] (k := Mx - p, so 0 < k <= 2p; p !| x) with  |{d mod k : d | p x}| > phi(k)/2.
By Lemma P1, PC_M(p) implies a solution of M/p = 1/x + 1/y + 1/z (pure pigeonhole: a set A of units with A, -A disjoint
has at most phi(k)/2 elements).  EC_M(p) is the Cauchy-Schwarz weakening: exists x with
   N+_tot(x) := #{(a,b) in D(px)^2 : a == b (mod k)}  <  2 tau(px)^2 / phi(k).          (EC => PC => hit)

Usage:  uv run --offline --no-project python -B scripts/z84_sumprod_expand_census.py MODE LIMIT [M]
   MODE = mordell : primes p <= LIMIT with p mod 840 in {1,121,169,289,361,529}
   MODE = all     : all odd primes p <= LIMIT
   MODE = list    : the lane's falsifier primes (LIMIT ignored; certificates searched to k <= 60000, not exhaustive)
   MODE = sample  : 400 random Mordell-class primes in [LIMIT, 2 LIMIT) (seeded; k <= 60000, not exhaustive)
   M    = numerator (default 4)
Output: one line per prime WITHOUT a PC certificate (exhaustive in k, see `kbound`), then a summary with the
distribution of the least certified k and the number of primes without an EC certificate at k <= 399.
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from z84_sumprod_expand_lib import MORDELL, factor, hits, is_prime, primes_upto, residues

SIEVE_K = 70000
_phi = list(range(SIEVE_K + 1))
for _i in range(2, SIEVE_K + 1):
    if _phi[_i] == _i:
        for _j in range(_i, SIEVE_K + 1, _i):
            _phi[_j] -= _phi[_j] // _i


def max_tau_below(N):
    """max of tau(n) over n <= N (attained at a product of the first primes with non-increasing exponents)."""
    ps = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)
    best = 1

    def rec(i, n, t, emax):
        nonlocal best
        best = max(best, t)
        if i == len(ps):
            return
        q, e = ps[i], 1
        m = n * q
        while m <= N and e <= emax:
            rec(i + 1, m, t * (e + 1), e)
            e += 1
            m *= q

    rec(0, 1, 1, 64)
    return best


_KB = {}


def kbound(p):
    """K2 such that no PC certificate exists at any k in (K2, 2p].  A certificate needs phi(k) < 2|R| <= 4 tau(x) with
    x = (p+k)/M <= 3p/M <= 3p/4, hence phi(k) < 4 T, T := max tau below 2^ceil(log2(3p/4)) (max_tau_below, exact DFS); and
    phi(k) > k / (e^gamma lnln k + 3/lnln k) for k >= 3, k != 223092870 (Rosser-Schoenfeld 1962, Thm 15), where the
    right side is increasing for k >= 30.  We return the least multiple of 1000 at which that bound is >= 4 T."""
    key = (3 * p // 4).bit_length()
    if key not in _KB:
        T = max_tau_below(1 << key)
        K2 = 1000
        while K2 / (1.7810724179901979 * math.log(math.log(K2)) + 3 / math.log(math.log(K2))) < 4 * T:
            K2 += 1000
        assert K2 < 223092870 and K2 <= SIEVE_K, (K2, T)
        _KB[key] = K2
    return _KB[key]


def least_cert(p, M, kmax):
    """least k <= min(kmax, 2p) with a PC certificate; -1 if none."""
    k0 = (-p) % M
    for k in range(k0 if k0 else M, min(kmax, 2 * p) + 1, M):
        x = (p + k) // M
        if x % p == 0 or math.gcd(k, p) != 1:
            continue
        f = factor(x)
        tau = 2
        for e in f.values():
            tau *= e + 1
        ph = _phi[k]
        if 2 * tau <= ph:
            continue
        R = residues(f, k, extra=(p,))
        if 2 * len(R) > ph:
            assert hits(R, k)
            return k
    return -1


def ec_cert(p, M, kmax=399):
    k0 = (-p) % M
    for k in range(k0 if k0 else M, min(kmax, 2 * p) + 1, M):
        x = (p + k) // M
        if x % p == 0 or math.gcd(k, p) != 1:
            continue
        f = factor(x)
        mult = {1 % k: 1}
        tau = 2
        for q, e in list(f.items()) + [(p, 1)]:
            new = dict(mult)
            pw = 1
            for _ in range(e):
                pw = pw * q % k
                for r, c in mult.items():
                    y = r * pw % k
                    new[y] = new.get(y, 0) + c
            mult = new
        for e in f.values():
            tau *= e + 1
        if sum(c * c for c in mult.values()) * _phi[k] < 2 * tau * tau:
            return k
    return -1


if __name__ == "__main__":
    mode, limit = sys.argv[1], int(float(sys.argv[2]))
    M = int(sys.argv[3]) if len(sys.argv) > 3 else 4
    if mode == "mordell":
        def gen():
            for t in range(0, limit + 1, 840):
                for r in MORDELL:
                    q = t + r
                    if 1 < q <= limit and is_prime(q):
                        yield q
    elif mode == "all":
        def gen():
            for q in primes_upto(limit):
                if q > 2:
                    yield q
    elif mode == "list":
        from z84_sumprod_expand_lib import HARD_PRIMES, STAR_ZERO_PRIMES

        def gen():
            yield from STAR_ZERO_PRIMES + HARD_PRIMES
    else:
        import random

        def gen():
            rng = random.Random(84)
            n = 0
            while n < 400:
                t = rng.randrange(limit, 2 * limit)
                q = t - t % 840 + rng.choice(MORDELL)
                if is_prime(q):
                    n += 1
                    yield q
    exhaustive = mode in ("mordell", "all")
    hist, nfail, nprimes, noec, maxk = {}, 0, 0, [], (0, 0)
    for p in gen():
        nprimes += 1
        k = least_cert(p, M, 399)
        if k < 0:
            k = least_cert(p, M, kbound(p) if exhaustive else 60000)
        if k < 0:
            nfail += 1
            print(f"NO-PC p={p} (p mod 840 = {p % 840})" + ("" if exhaustive else " [k <= 60000 only]"), flush=True)
            continue
        if mode == "list":
            print(f"p={p}: least PC-certified k = {k}", flush=True)
        if k > maxk[0]:
            maxk = (k, p)
            print(f"record least PC-certified k = {k} at p = {p}", flush=True)
        b = k if k < 100 else (k // 100) * 100
        hist[b] = hist.get(b, 0) + 1
        if ec_cert(p, M) < 0:
            noec.append(p)
    print(f"SUMMARY mode={mode} limit={limit} M={M}: primes={nprimes}, without PC certificate ({'exhaustive in k' if exhaustive else 'k <= 60000'})={nfail}, "
          f"max least-certified k={maxk[0]} at p={maxk[1]}, PC-certified primes without EC certificate at k<=399: {len(noec)} "
          f"(first few: {noec[:12]})")
    print("least-certified-k histogram (k<100 exact, else by hundreds):", dict(sorted(hist.items())))
