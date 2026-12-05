#!/usr/bin/env python3
"""z84 GEOM_LATTICE: the genus parameter q3(p) = least prime l == 3 (mod 4) with (p/l) = -1.
(A Type II_1 modulus A == 3 (4) with (A/p) = -1 must contain such a prime to an odd power, Thm 3(a).)
  1. q3 at the 27 II_1 zeros in M up to 6e10 vs. random M-primes.
  2. N_1 on random M-primes near 1.1e10, against L(1,chi_{-4p}) and q3."""
import sys, random
from math import log
sys.path.insert(0, "scripts")
from z84_geom_lattice_probe import is_prime, jacobi, L1, small_primes
from z84_geom_lattice_tube import N1, corr

M = (1, 121, 169, 289, 361, 529)
PR = small_primes(20000)

def q3(p):
    for l in PR:
        if l % 4 == 3 and jacobi(p % l, l) == -1: return l

def rand_M(lo, hi, n, seed):
    random.seed(seed); out = []
    while len(out) < n:
        x = random.randrange(lo, hi); x -= x % 840; x += random.choice(M)
        if is_prime(x): out.append(x)
    return out

def main():
    zeros = [3361, 7681, 31081, 51361, 58321, 88729, 167521, 197521, 217681, 225289, 231961, 285121, 290761, 291481,
             370801, 704449, 711649, 1093681, 1312921, 1456921, 2084041, 2476321, 3622081, 3888889, 6193441, 18133369,
             11119687681]
    zq = sorted(q3(p) for p in zeros)
    ctrl = sorted(q3(p) for p in rand_M(10**4, 10**10, 5000, 1))
    print("q3 at the 27 II_1 zeros in M:", zq)
    print(f"q3 on 5000 random M-primes in [1e4,1e10]: median={ctrl[2500]} 90%={ctrl[4500]} 99%={ctrl[4950]} max={ctrl[-1]}")
    print("L1 at zeros:", " ".join(f"{L1(p, PR):.2f}" for p in zeros))
    ps = rand_M(10**10, 12 * 10**9, int(sys.argv[1]) if len(sys.argv) > 1 else 40, 2)
    cnt = [N1(p) for p in ps]; l1 = [L1(p, PR) for p in ps]; qq = [q3(p) for p in ps]
    model = [0.089 * l * log(p) ** 2 for l, p in zip(l1, ps)]
    print(f"M-primes near 1.1e10 (n={len(ps)}): mean N1={sum(cnt)/len(cnt):.1f} min={min(cnt)} max={max(cnt)}; "
          f"mean of 0.089*L1*log^2 p = {sum(model)/len(model):.1f}; corr(N1,L1)={corr(cnt, l1):.3f}")
    for lo, hi in ((0, 12), (12, 24), (24, 10**9)):
        sel = [(c, m) for c, m, q in zip(cnt, model, qq) if lo <= q < hi]
        if sel:
            print(f"  q3 in [{lo},{hi}): n={len(sel)} mean N1={sum(c for c, _ in sel)/len(sel):.1f} "
                  f"mean model={sum(m for _, m in sel)/len(sel):.1f} ratio={sum(c for c, _ in sel)/sum(m for _, m in sel):.2f}")
    print("  (p, N1, model, q3):", [(p, c, round(m, 1), q) for p, c, m, q in sorted(zip(ps, cnt, model, qq), key=lambda t: t[1])[:6]])

def v2():
    """N_1 on 25 random M-primes near 1.1e10 with 2^k || p-1, k = 3, 7, 11 (does 2-adic closeness to 1 matter?)."""
    random.seed(5)
    for k in (3, 7, 11):
        out = []
        while len(out) < 25:
            x = random.randrange(10**10, 12 * 10**9); x -= x % (2**k); x += 1
            if x % 840 in M and (x - 1) % (2**(k + 1)) != 0 and is_prime(x): out.append(x)
        cnt = [N1(p) for p in out]; mod = [0.089 * L1(p, PR) * log(p) ** 2 for p in out]
        mean = sum(cnt) / len(cnt); sd = (sum((c - mean) ** 2 for c in cnt) / (len(cnt) - 1)) ** .5
        print(f"2^{k} || p-1: n={len(out)} mean N1={mean:.1f} (sd {sd:.1f}, s.e. {sd/len(cnt)**.5:.1f}) min={min(cnt)} "
              f"mean model={sum(mod)/len(mod):.1f} ratio={sum(cnt)/sum(mod):.2f}", flush=True)

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "v2": v2()
    else: main()
