"""z84 lane 6 round 2: adversarial prime lists with a large least quadratic non-residue, for the C engine's list mode.

Run:  uv run --offline --no-project python -B scripts/z84_sumprod_expand_adversarial.py FAMILY > primes.txt
  FAMILY = crt43 : 400 primes p = m^2 + j*Q,  Q = 8 * prod_{3 <= q <= 43} q,  gcd(m, Q) = 1, p < 2^62.
                   Then p == m^2 modulo 8 and modulo every odd prime <= 43, so the least non-residue is >= 47,
                   and p == 1 (mod 840) when m == +-1 mod 3, 5, 7 ... (all Mordell classes occur).
  FAMILY = crt47 : 400 primes p = m^2 + Q', Q' = 8 * prod_{3 <= q <= 47} q, least non-residue >= 53.
  FAMILY = one43 : all primes p = 1 + j*Q < 2^62 (p == 1 modulo 8 and every odd prime <= 43: the 'p looks like 1' family).
                   These 18 primes are the m = 1 part of crt43; crt43 and crt47 share 5 further primes; the three
                   families contain 795 distinct primes.
  FAMILY = fixed : the lane's fixture primes below 2^62 ((*)-zeros, hard primes, the four PC-zeros, item-14 fixtures).
  FAMILY = summarize : reads the C engine's list output on stdin and prints a compact summary (for the two large
                   least-non-residue families produced by the engine's lqnr mode, whose full lists exceed the data cap).
Every output is asserted to be prime (13-base Miller-Rabin of the lane library) and to have the stated residues.
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from z84_sumprod_expand_lib import HARD_PRIMES, STAR_ZERO_PRIMES, is_prime, jacobi, primes_upto

LIM = 1 << 62


def Qof(Y):
    Q = 8
    for q in primes_upto(Y):
        if q > 2:
            Q *= q
    return Q


def check(p, Y):
    assert is_prime(p) and p < LIM and p % 8 == 1
    for q in primes_upto(Y):
        if q > 2:
            assert jacobi(q, p) == 1


def crt(Y, want, single_j):
    Q = Qof(Y)
    out = []
    m = 1
    while len(out) < want:
        if math.gcd(m, Q) == 1:
            js = [1] if single_j else range(1, (LIM - m * m) // Q + 1)
            for j in js:
                p = m * m + j * Q
                if p < LIM and is_prime(p):
                    check(p, Y)
                    out.append(p)
                    if len(out) >= want:
                        break
        m += 2
        assert m < 3 * 10**6
    return out


def summarize():
    rows = []
    tail = []
    for line in sys.stdin:
        if line.startswith("p="):
            try:
                d = dict(t.split("=") for t in line.split())
                rows.append(tuple(int(d[key]) for key in ("p", "n_odd", "least_hit", "least_FC", "least_PC")))
            except (ValueError, KeyError):
                raise SystemExit("summarize: malformed input line (truncated stream?)")
        elif line.startswith("SUMMARY"):
            tail.append(line.strip())
    print(f"# {len(rows)} primes, p in [{min(r[0] for r in rows)}, {max(r[0] for r in rows)}], "
          f"least odd prime non-residue between {min(r[1] for r in rows)} and {max(r[1] for r in rows)}")
    if len(tail) != 1:
        raise SystemExit("summarize: expected exactly one SUMMARY line (truncated or concatenated input?)")
    m = {key: int(val) for key, val in __import__("re").findall(r"(primes|no hit|no FC|no PC)=(\d+)", tail[0])}
    if m["primes"] != len(rows) or len({r[0] for r in rows}) != len(rows):
        raise SystemExit("summarize: SUMMARY line inconsistent with the listed primes")
    if (m["no hit"], m["no FC"], m["no PC"]) != tuple(sum(1 for r in rows if r[i] == 0) for i in (2, 3, 4)):
        raise SystemExit("summarize: SUMMARY counts inconsistent with the listed rows")
    for t in tail:
        print(t)
    bins = (3, 7, 11, 15, 19, 23, 31, 47, 63, 95, 127, 20000)
    for name, i in (("least hit k", 2), ("least FC k", 3), ("least PC k", 4)):
        h = [0] * (len(bins) + 1)
        for r in rows:
            v = r[i]
            h[len(bins) if v == 0 else next(j for j, b in enumerate(bins) if v <= b)] += 1
        print(f"HIST {name} (<= {bins}, none): {h}")
    print(f"least hit cell is an FC cell: {sum(1 for r in rows if r[2] == r[3])}; least FC cell later: "
          f"{sum(1 for r in rows if r[3] > r[2])}; least PC cell later than least FC cell: {sum(1 for r in rows if r[4] > r[3])}")
    for name, i in (("least hit", 2), ("least FC", 3), ("least PC", 4)):
        top = sorted(rows, key=lambda r: -r[i])[:5]
        print(f"TOP {name}: " + "; ".join(f"p={r[0]} (n_odd={r[1]}): hit {r[2]}, FC {r[3]}, PC {r[4]}" for r in top))


def family(fam):
    if fam == "crt43":
        return crt(43, 400, False)
    if fam == "crt47":
        return crt(47, 400, True)
    if fam == "one43":
        Q = Qof(43)
        ps = [1 + j * Q for j in range(1, LIM // Q + 1) if 1 + j * Q < LIM and is_prime(1 + j * Q)]
        for p in ps:
            check(p, 43)
        return ps
    if fam == "fixed":
        return [p for p in STAR_ZERO_PRIMES + HARD_PRIMES + (87481, 944329, 1915201, 5410441, 193, 66529, 5101441, 8803369,
                                                             35350561, 566181001) if p < LIM]
    raise SystemExit("unknown FAMILY")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("usage: z84_sumprod_expand_adversarial.py crt43|crt47|one43|fixed|summarize")
    fam = sys.argv[1]
    if fam == "summarize":
        summarize()
        raise SystemExit(0)
    ps = family(fam)
    print(f"# family {fam}: {len(ps)} primes")
    for p in ps:
        print(p)
