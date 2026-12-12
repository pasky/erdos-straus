"""z89 PROOF: core-pair K(p) decider.  K(p) = {(x,y,m): p = m x y - x - y}.
Reports hits in classes: star (4|m), I1 (m=3 mod 4, m*y=1 or m*x=1 mod 4); numerator-8 analogues.
Usage: uv run --offline --no-project python scripts/z89_proof_core.py N1 N2 ...   (or --verify P)"""
import sys, math
from fractions import Fraction

def primes_upto(n):
    s = bytearray([1]) * (n + 1); s[0:2] = b'\x00\x00'
    for i in range(2, int(n ** .5) + 1):
        if s[i]: s[i*i::i] = bytearray(len(s[i*i::i]))
    return [i for i in range(n + 1) if s[i]]

def kpoints(n):
    """all (x,y,m) with x<=y, n = m x y - x - y, m>=3 (x = smallest)."""
    X = math.isqrt(n) + 2
    fac = [[] for _ in range(X + 1)]
    rem = [n + x for x in range(X + 1)]
    for l in primes_upto(math.isqrt(n + X) + 1):
        x0 = (-n) % l
        for x in range(x0, X + 1, l):
            if x == 0: continue
            e = 0
            while rem[x] % l == 0: rem[x] //= l; e += 1
            fac[x].append((l, e))
    out = []
    for x in range(1, X + 1):
        f = fac[x] + ([(rem[x], 1)] if rem[x] > 1 else [])
        divs = [1]
        for l, e in f: divs = [d * l**i for d in divs for i in range(e + 1)]
        for y in divs:               # y | n + x
            if y < x: continue
            if (n + x + y) % (x * y): continue
            m = (n + x + y) // (x * y)
            if m >= 3: out.append((x, y, m))
    return out

def classify(pts, num=4):
    star = [t for t in pts if t[2] % num == 0]
    i1 = [t for t in pts if t[2] % num == num - 1 and ((t[2]*t[1]) % num == 1 or (t[2]*t[0]) % num == 1)]
    return star, i1

def verify(n, num, t, kind):
    x, y, m = t
    if kind == 'star':      # num/n = 1/(xyC)+1/(n y C)+1/(n x C), C=m/num
        C = m // num
        return Fraction(num, n) == Fraction(1, x*y*C) + Fraction(1, n*y*C) + Fraction(1, n*x*C)
    # Type I: e=m, N=(m n+1)/num, a=delta=m x-1 (or m y -1), b=1: num/n = 1/(nN) + e/N; e/N = 1/Y+1/Z
    e = m; N = (m*n + 1) // num
    a = m*x - 1 if N % (m*x - 1) == 0 and (m*y) % num == 1 else m*y - 1
    Y = N * (a + 1) // (e * a); Z = N * (a + 1) // e
    return (m*n+1) % num == 0 and Fraction(num, n) == Fraction(1, n*N) + Fraction(1, Y) + Fraction(1, Z)

if __name__ == '__main__':
    for arg in sys.argv[1:]:
        n = int(arg)
        pts = kpoints(n)
        s4, i4 = classify(pts, 4); s8, i8 = classify(pts, 8)
        ok = all(verify(n, 4, t, 'star') for t in s4[:5]) and all(verify(n, 4, t, 'I') for t in i4[:5]) \
             and all(verify(n, 8, t, 'star') for t in s8[:5]) and all(verify(n, 8, t, 'I') for t in i8[:5])
        print(n, n % 840, 'K', len(pts), 'star4', len(s4), 'I1_4', len(i4), 'star8', len(s8), 'I1_8', len(i8),
              'verified' if ok else 'VERIFY-FAIL')
