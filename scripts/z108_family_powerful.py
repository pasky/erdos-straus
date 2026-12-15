"""z108 FAMILY: multiplicity profile of p+u at the 14 (star) zeros vs. control primes.
Tests whether (star)-failure forces any powerful structure in the auxiliary integers p+u
(the only place a multiplicity-weighted height inequality of family-385 type could bite).
Usage: uv run --offline --no-project python scripts/z108_family_powerful.py [U] [ncontrol]
"""
import sys, math, random
from sympy import factorint, isprime
U = int(sys.argv[1]) if len(sys.argv) > 1 else 200
NC = int(sys.argv[2]) if len(sys.argv) > 2 else 400
zeros = [int(l) for l in open('data/z58/screens/star_prime_zeros.txt') if l.strip() and not l.startswith('#')]

def has_witness(m, u):
    # divisor d of m with d = -1 mod 4u  (line u of (star): (4uC-1) | p+u)
    f = factorint(m); divs = [1]
    for q, e in f.items():
        divs = [d * q**k for d in divs for k in range(e + 1)]
    return any(d % (4*u) == 4*u - 1 for d in divs)

def profile(p):
    sq = 0; logpow = 0.0
    for u in range(1, U + 1):
        f = factorint(p + u)
        pw = 1
        for q, e in f.items():
            if e >= 2: pw *= q**e
        if pw == 1: sq += 1
        logpow += math.log(pw) / math.log(p + u)
    return sq / U, logpow / U

def check_zero(p):  # sanity: no witness on any line u <= min(U, ...)
    return all(not has_witness(p + u, u) for u in range(1, min(U, 60) + 1))

random.seed(108)
rows = []
for p in zeros:
    a, b = profile(p); rows.append(('zero', p, a, b, check_zero(p)))
ctrl = []
for p in zeros:
    n = 0
    while n < NC // len(zeros):
        q = random.randrange(p // 2, 2 * p) | 1
        if q % 4 == 1 and isprime(q):
            ctrl.append(profile(q)); n += 1
print(f"U={U}")
for r in rows: print("%s p=%d sqfree_frac=%.3f mean_logpow_ratio=%.4f nowitness_u<=60=%s" % r)
za = sum(r[2] for r in rows)/len(rows); zb = sum(r[3] for r in rows)/len(rows)
ca = sum(c[0] for c in ctrl)/len(ctrl); cb = sum(c[1] for c in ctrl)/len(ctrl)
print("zeros: mean sqfree frac %.4f, mean log(powerful part)/log(p+u) %.4f" % (za, zb))
print("control (%d primes =1 mod 4, same scales): %.4f, %.4f" % (len(ctrl), ca, cb))
