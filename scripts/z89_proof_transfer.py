"""z89 PROOF R2a: exact share-letter transfer graph on length-3 words of p (incl. boundary letter 1).
Points (t,u,v) = (m,x,y), p = m x y - x - y, m >= 2.  Edges: share an outer letter value, or share the middle letter m
(both are exact refactorizations: p+y = x(my-1);  mp+1 = (mx-1)(my-1)).
Good = an explicit ES identity (4|t Type II (★); 4|tu-1 or 4|tv-1 Type I a=1 (DK Cor 1.2); 4|u or 4|v Type II e-slice
(DK Thm 4.5)) verified in exact rationals.  Seeds = points with x = 1 (divisors of p+1).
Usage: uv run --offline --no-project python scripts/z89_proof_transfer.py P ..."""
import sys, math
from fractions import Fraction as F
sys.path.insert(0, 'scripts')
from z89_proof_core import primes_upto

MMIN = 2
def kpoints2(n):
    X = math.isqrt(n) + 2
    rem = [n + x for x in range(X + 1)]; fac = [[] for _ in range(X + 1)]
    for l in primes_upto(math.isqrt(n + X) + 1):
        for x in range((-n) % l or l, X + 1, l):
            e = 0
            while rem[x] % l == 0: rem[x] //= l; e += 1
            if e: fac[x].append((l, e))
    out = []
    for x in range(1, X + 1):
        f = fac[x] + ([(rem[x], 1)] if rem[x] > 1 else [])
        divs = [1]
        for l, e in f: divs = [d * l**i for d in divs for i in range(e + 1)]
        for y in divs:
            if y < x or (n + x + y) % (x * y): continue
            m = (n + x + y) // (x * y)
            if m >= MMIN: out.append((m, x, y))
    return out

def good(n, t, u, v):
    T = F(4, n)
    for (a, b) in ((u, v), (v, u)):
        if t % 4 == 0:
            C = t // 4
            if T == F(1, a*b*C) + F(1, n*b*C) + F(1, n*a*C): return '4|t'
        A = t*a - 1
        if A % 4 == 0 and (n + b) % a == 0:
            d = A // 4; c = b; bb = (n + b) // a
            if T == F(1, bb*d*n) + F(1, c*d) + F(1, bb*c*d): return 'I:4|tu-1'
        if a % 4 == 0:
            w = a // 4; f = t*b - 1
            if T == F(1, w*f) + F(1, t*n*w) + F(1, t*n*w*f): return 'II:4|u'
    return None

def leg(a, p):
    r = pow(a % p, (p - 1)//2, p); return -1 if r == p - 1 else r

def run(p):
    pts = kpoints2(p); idx = {}
    for i, (m, x, y) in enumerate(pts):
        for key in (('o', x), ('o', y), ('m', m)): idx.setdefault(key, []).append(i)
    g = [good(p, *w) for w in pts]
    seeds = [i for i, w in enumerate(pts) if w[1] == 1]
    seen = set(seeds); stack = list(seeds)
    while stack:
        i = stack.pop(); m, x, y = pts[i]
        for key in (('o', x), ('o', y), ('m', m)):
            for j in idx[key]:
                if j not in seen: seen.add(j); stack.append(j)
    # sign-flip lemma check on fibre edges with letters >= 2: (A'/p) = (A/p) (x x'/p)
    bad_lemma = 0
    for key, lst in idx.items():
        if key[0] != 'o' or key[1] < 2: continue
        L = key[1]
        for i in lst[:20]:
            for j in lst[:20]:
                mi, xi, yi = pts[i]; mj, xj, yj = pts[j]
                oi = xi + yi - L; oj = xj + yj - L          # the other letters
                if min(oi, oj) < 2: continue
                Ai = mi*L - 1; Aj = mj*L - 1
                if leg(Ai, p) != leg(Aj, p) * leg(oi*oj, p): bad_lemma += 1
    q = next(r for r in range(2, p) if leg(r, p) == -1)
    ng = sum(1 for z in g if z); rg = sum(1 for i in seen if g[i]); sg = sum(1 for i in seeds if g[i])
    print(p, p % 840, 'q', q, 'K', len(pts), 'good', ng, 'seeds', len(seeds), 'goodseeds', sg,
          'reach', len(seen), 'goodreach', rg, 'unreached_good', ng - rg, 'lemma_viol', bad_lemma)

if __name__ == "__main__":
    if sys.argv[1] == "--m1": MMIN = 1; sys.argv.pop(1)
    for a in sys.argv[1:]: run(int(a))
