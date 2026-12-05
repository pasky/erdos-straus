"""z84 lane 6: extremal non-hitting sets (notes/z84/SUMPROD_EXPAND.md §3).

Run:  uv run --offline --no-project python -B scripts/z84_sumprod_expand_extremal.py
Writes data/z84/sumprod_expand/extremal.txt.  Runtime ~1-3 min.

Part A (abstract, Theorem B):  for primes k == 3 (mod 4) the two sets
     QR_k   = squares mod k                      (a subgroup; the T1 shape)
     HB_k   = { g^j : 0 <= j < (k-1)/2 }, g a primitive root   (a half geometric progression; generates F_k^*)
  have |A| = (k-1)/2 = phi(k)/2 and A disjoint from -A (so 0 not in A+A).  QR_k + QR_k contains every nonzero residue
  for k >= 7 (proved); for HB_k the table shows this for the listed k >= 11 only (at k = 7 one nonzero residue is
  missed).  Proved Fourier bounds: (sqrt(k)+1)/2 for QR_k, 1 + sqrt(k)(1 + ln(k)/2) for HB_k (k >= 7).
  Printed: #nonzero residues missed by A+A, |A*A|, and max_t |sum_{a in A} e(ta/k)| / sqrt(k) (floating point; evidence).
Part B (inside the ES family, CERTIFIED examples):  primes p with p mod 840 in the Mordell classes and x = (p+k)/4 squarefree
  with r prime factors such that  (i) the 2^{r+1} divisors of p*x occupy exactly phi(k)/2 distinct classes mod k
  (pigeonhole ratio rho = 1, the largest value compatible with a miss),  (ii) the prime factors of p*x generate
  (Z/k)^*, in particular -1 lies in the generated group and some prime factor of x is a non-residue mod p,
  (iii) 0 is NOT in D(px)+D(px) mod k.
  Construction: l_i == g^(2^i) (mod k), i < r, with 2^r = (k-3)/2; the search keeps only directly verified examples.
  For the printed examples R(px;k) is also checked to be a multiplicative translate c*HB_k(g') of a half-progression,
  and |R*R| = phi(k) - 1 (the largest value compatible with a miss, since a miss means -px is not in R*R).
Part C: the power-map invariance of Lemma Z on the Part B examples (hit status invariant; the Fourier maximum varies).
"""
import cmath
import itertools
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from z84_sumprod_expand_lib import MORDELL, factor, hits, is_prime, jacobi, primes_upto, residues

OUT = []


def say(*a):
    s = " ".join(str(t) for t in a)
    print(s, flush=True)
    OUT.append(s)


def prim_roots(k):
    fs = list(factor(k - 1))
    return [g for g in range(2, k) if all(pow(g, (k - 1) // q, k) != 1 for q in fs)]


def fourier_max(A, k):
    best = 0.0
    w = [cmath.exp(2j * math.pi * t / k) for t in range(k)]
    for t in range(1, k):
        s = sum(w[t * a % k] for a in A)
        best = max(best, abs(s))
    return best


def sumset(A, k):
    S = set()
    for a in A:
        S |= {(a + b) % k for b in A}
    return S


def part_a():
    say("PART A: extremal sets in F_k^*  (columns: k, set, |A|, phi(k)/2, 0 in A+A, #nonzero residues missed by A+A, |A*A|, max|hat A(t)|/sqrt(k), generates F_k^*)")
    for k in (7, 11, 19, 67, 131, 499, 1019, 2003):
        h = (k - 1) // 2
        g = prim_roots(k)[0]
        qr = {a * a % k for a in range(1, k)}
        hb = {pow(g, j, k) for j in range(h)}
        for name, A, gen in (("QR", qr, False), ("HB", hb, True)):
            S = sumset(A, k)
            assert not (A & {(k - a) % k for a in A})
            AA = {a * b % k for a in A for b in A}
            say(f"  {k}\t{name}\t{len(A)}\t{h}\t{0 in S}\t{k - 1 - len(S - {0})}\t{len(AA)}\t{fourier_max(A, k) / math.sqrt(k):.3f}\t{gen}")


def subgroup_size(gens, k):
    H = {1}
    fr = [1]
    while fr:
        nx = []
        for y in fr:
            for g in gens:
                z = y * g % k
                if z not in H:
                    H.add(z)
                    nx.append(z)
        fr = nx
    return len(H)


def part_b():
    say("PART B: primes p (Mordell classes) and x=(p+k)/4 squarefree with rho(px;k) = 1, <prime factors of px> = (Z/k)^*, and NO hit")
    P = primes_upto(4000)
    found = {}
    for k, r in ((19, 3), (67, 5), (131, 6)):
        h = (k - 1) // 2
        byclass = {}
        for q in P:
            if q != k and q > 2:
                byclass.setdefault(q % k, []).append(q)
        best = []
        for g in prim_roots(k):
            cls = [pow(g, 2**i, k) for i in range(r)]
            lists = [byclass.get(c, [])[:5] for c in cls]
            if any(not L for L in lists):
                continue
            for combo in itertools.product(*lists):
                x = math.prod(combo)
                p = 4 * x - k
                if p % 840 not in MORDELL or not is_prime(p):
                    continue
                f = {q: 1 for q in combo}
                R2 = residues(f, k)
                Rf = residues(f, k, extra=(p,))
                if hits(Rf, k):
                    continue
                gen = subgroup_size([q % k for q in combo] + [p % k], k)
                if gen != k - 1:
                    continue
                best.append((len(Rf), -p, p, x, combo, len(R2), g))
        best.sort(reverse=True)
        say(f"  k={k} (phi(k)/2={h}): {len(best)} verified non-hitting generating examples; "
            f"{sum(1 for b in best if b[0] == h)} of them with |R(px;k)| = phi(k)/2 exactly")
        for nR, _, p, x, combo, nR2, g in best[:3]:
            nq = [q for q in combo if jacobi(q, p) == -1]
            R = residues({q: 1 for q in combo}, k, extra=(p,))
            RR = {a * b % k for a in R for b in R}
            tr = [(c, gg) for gg in prim_roots(k) for c in range(1, k) if R == {c * pow(gg, j, k) % k for j in range(h)}]
            assert tr and len(RR) == k - 2 and (-p * x) % k not in RR
            say(f"    p={p} (mod 840: {p % 840}), x={x} = {'*'.join(map(str, combo))}, tau(px)={2 ** (len(combo) + 1)}, "
                f"|R(x;k)|={nR2}, |R(px;k)|={nR}, rho={nR / h:.4f}, |R*R|={len(RR)}=phi(k)-1, "
                f"R = c*HB_k(g) with (c,g)={tr[0]}, primes of x that are non-residues mod p: {nq}, hit=False")
        if best:
            found[k] = best[0]
    return found


def part_c(found):
    say("PART C: power maps u -> a^u on (Z/k)^* (gcd(u,k-1)=1) applied to R = R(px;k) of the first Part B example: "
        "hit status is invariant (Lemma Z); the Fourier maximum is not")
    for k, (nR, _, p, x, combo, nR2, g) in found.items():
        R = residues({q: 1 for q in combo}, k, extra=(p,))
        rows = []
        for u in range(1, k - 1):
            if math.gcd(u, k - 1) != 1:
                continue
            Ru = {pow(a, u, k) for a in R}
            rows.append((u, hits(Ru, k), len(sumset(Ru, k)), fourier_max(Ru, k) / math.sqrt(k)))
        assert all(not r[1] for r in rows)
        say(f"  k={k}, p={p}: {len(rows)} power maps, hit in none; |R^u + R^u| ranges over [{min(r[2] for r in rows)}, {max(r[2] for r in rows)}], "
            f"max|hat(R^u)|/sqrt(k) over [{min(r[3] for r in rows):.3f}, {max(r[3] for r in rows):.3f}]")


if __name__ == "__main__":
    part_a()
    fnd = part_b()
    part_c(fnd)
    os.makedirs("data/z84/sumprod_expand", exist_ok=True)
    with open("data/z84/sumprod_expand/extremal.txt", "w") as fh:
        fh.write("\n".join(OUT) + "\n")
