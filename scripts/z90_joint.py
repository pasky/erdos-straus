"""One fixed-p inverse-fibre packet; diagnostic only, no exhaustive ES test."""
from math import gcd
from pathlib import Path


def root(n, b):
    lo, hi = 0, n + 1
    while hi - lo > 1:
        m = (lo + hi) // 2
        if m**b <= n:
            lo = m
        else:
            hi = m
    return lo


def packet(p):
    H, D = root(p**7, 10), root(p, 5)
    assert H * D < p
    seen, reps, strip, cheap_keys = set(), {}, set(), set()
    canon_joint = canon_paid = canon_cheap = 0
    count = cheap = full = shared = joint_cheap = joint_full = 0
    aligned = aligned_hits = 0
    best = None
    for d in range(1, D + 1):
        for k in range((-p) % (4*d), H+1, 4*d):
            if pow(k, (p-1)//2, p) != p-1:
                continue
            c = (p+k)//(4*d)
            if d >= k:
                continue
            t = pow(4*c, -1, p)
            assert t not in seen
            seen.add(t)
            a = (k*t-d)//p
            h = (4*c*t-1)//p
            assert a == (-d*pow(p, -1, k)) % k and d*h == a+t
            assert 4*d*c == p+k and 4*c*t == p*h+1
            debt = a // gcd(a, d*d)
            assert debt == a // gcd(a, t*t)
            g = gcd(d, t)
            u, v = a//g, d//g
            key = (k, h)
            value = (u, v, t//g, c % debt == 0, (k+1) % (4*u*v) == 0)
            if g == 1:
                assert key not in reps
                reps[key] = value
                canon_joint += h <= H
                canon_paid += h <= H and c % debt == 0
                canon_cheap += h <= H and u == 1
            else:
                assert reps[key] == value
            if h <= H and debt == 1:
                cheap_keys.add(key)
            cheap += debt == 1
            full += c % debt == 0
            shared += h <= H
            joint_cheap += (h <= H and debt == 1)
            joint_full += (h <= H and c % debt == 0)
            if a % (d*d) == 0:
                s = t//d
                assert k*s == 1+p*d*debt and s % d == -pow(p, -1, d) % d
                if H <= 2*k and H <= 2*s <= 2*H:
                    assert g == d and reps[key][:3] == (d*debt, 1, s)
                    if d == 1:
                        strip.add(key)
                    else:
                        assert key in strip
                    aligned += 1
                    aligned_hits += (c % debt == 0)
            count += 1
            if best is None or debt < best[0]:
                best = (debt, k, d, a)
            if c % debt == 0:
                g = gcd(a, d)
                u, v = a // g, d // g
                X = d*c
                assert X % (u*v) == 0
                b = (p*u + v)//k
                y, z = (X//(u*v))*p*u*b, (X//(u*v))*v*b
                assert 4*X*y*z == p*(y*z+X*z+X*y)
    print(p, H, D, count, shared, cheap, full, joint_cheap, joint_full,
          aligned, aligned_hits, best, len(reps), canon_joint, canon_paid,
          canon_cheap, len(cheap_keys), len(strip))


if __name__ == '__main__':
    print('p H D labels h<=H cheap full Jcheap Jfull aligned Ahits min(debt,k,d,a) classes Jclasses Jpaid Junit JcheapClasses stripClasses')
    for line in Path('data/z58/screens/star_prime_zeros.txt').read_text().splitlines():
        if line and not line.startswith('#'):
            packet(int(line))
    for p in (1201, 3361, 87481, 944329, 1915201, 5410441, 1299601, 183783601):
        packet(p)
