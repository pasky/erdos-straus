# Opus hostile supplement — SEVENTEEN R1c (666175574..383bda638)

Reviewer: Claude Opus (cross-lab; author Astra). Range: b57798492 (R1b fixes, §9, `scripts/z98_seventeen_lift.py`) and
383bda638 (§§10–11, `scripts/z98_seventeen_norm.py`), read with `git show`. Prior: `REVIEW_SEVENTEEN_OPUS.md` (R1a),
`REVIEW_SEVENTEEN_R1B_OPUS.md` (R1b). STOP absent throughout. No ES claim; nothing to ALERT.

## Verdict

| item | verdict |
|---|---|
| R1b S1 (2521 has M=5·89) | **Fixed** (§8 now names the prime–prime inputs). |
| R1b S2 (prime-source refutation only at 2521) | **Fixed**; Opus data quoted correctly; "next pivot" revised. |
| R1b S3 (labels/Review) | **Fixed.** O1–O3 also applied (larger arm; K=3F justification; 43\|p+1 as (e,f,b)=(11,1,1)). |
| §9 m=2 falsifier at 14401 | **Correct**, replayed with an independent engine. Scope ("no prime t≤2p, m≤2") is exactly right; see coverage data below. |
| §10 real-quadratic proposition (1)⇔(2)⇔(3), narrow order 2, not ordinary order 1 | **Correct** (elementary rel. standard ideal theory for an order at a prime not dividing the conductor). Checked line by line and on 43 212 instances. |
| §11 3361 falsifier, guard, prime-r payments, (11) sufficiency, circularity map, Z=89 minimality, local solubility | **Correct**; Z=89 minimality replayed by an independent (Y-loop) exhaustion. |
| Triage NULL, STATUS delta none | **Agree.** §10 is a clean reformulation (restricted Type II ⇔ narrow 2-torsion at a specified level); not a STATUS item. |

No required fixes. Optional items in §5.

## 1. R1b fixes

S1–S3 and O1–O3 are present at 383bda638 as requested. The (e,f,b)=(11,1,1) payment at the stress prime is right: D=4·11−1=43 divides pf+b=p+1.

## 2. §9 — the half-integral (m=2) falsifier

* Construction: A²+tv²=(p+t)H, H=m²F, A²−u²=m²(pF+K) give m²K=t(H−v²)−u²; t is determined by (A,v) as (A²−pH)/(H−v²), A²>pH so t>0, and t≤2p ⇔ A²≤3pH-type pruning is valid (A²=pH+t(H−v²)≤3pH). m=1 lifts embed in m=2 by doubling (A,u,v) ✓. Enumeration over all paid rows (primitive × s, s²|e) and all equal-parity factor pairs is exhaustive ✓.
* 14401≡121 mod 840, ≢5 mod 17 (≡2), R=3601=13·277 ✓.
* **Independent replay** (x-loop Type II engine, own divisor engine): 13 primitive rows, 28 paid (F,K,D); no prime t≤2p at m=1 or m=2 ✓.
* **Coverage beyond the claim (information, consistent with "no claim for unrestricted t or m"):** at 14401, m=1 already has a prime source with t>2p: t=33967 (F=17, K=1206, D=246023, A=528, u=181, v=4; exact identity checked); and m=3 has a prime t≤2p: t=11027 (F=3, K=82, D=3935, A=641, u=146, v=5; primitive, checked). m=4, 5 have none ≤2p. So the kill is specific to (t≤2p, m≤2); the author's reason for dropping the route (the inverse construction always takes a paid divisor as input) is the decisive one, not the finite failure. Suggest recording the m=3 / t>2p data in one sentence so nobody reruns it.

## 3. §10 — the proposition

Checked every step:
* N(λ)=(1+2Q)²−4f²D=1 ✓; (Bf)²<D=B²f²+B<(Bf+1)² so D is not a square ✓; disc O=16D, so for p∤D, O is maximal at p and split-prime ideal theory applies ✓.
* **(2)⇒(3).** λ totally positive; reduce to p<α<pλ (equality ⇒ α∈pO) ✓. fα=a+bλ with b=y, a=fx−(1+2Q)b ✓. b>0 ⇔ α>ᾱ ✓; solving the two embeddings gives a(λ²−1)=f(ᾱλ²−α), so a>0 ⇔ α/ᾱ<λ² ✓. Norms give f²p²=(a+b)²+4Qab ⇒ p²=s²+4Bab ✓; s odd, 0<s<p ✓. r prime, r|B: p−s even in (0,3r) ⇒ 2r; p+s even in (2r,6r) ⇒ 4r, then ab=(p−2r)/e and 4r−p≤a+b≤ab+1 gives 6r≤2p+1, contradicting 3r≥p+1 ✓ (the "p≡1 mod 3" qualifier is unnecessary). Hence p+s=4eab ⇒ pf+a+b=4efab ✓.
* **(3)⇒(2).** α=(a+bλ)/f=s+2Bfb+2b√D∈O ✓, totally positive ✓, N(α)=s²+4Bab=p² using p+s=4eab, p−s=2r ✓; 0<b≤ab=(p−r)/(2e)<p ⇒ α∉pO ✓. p∤Q+1: mod p, Q+1≡1−ef(a+b) and 4efab≡a+b give (a−b)²≡0, a=b, then 4ea²−p | 2a, coprime to a, odd ⇒ =1 ⇒ p≡3 mod 4 ✗ ✓. So (3)⇒p∤D ✓.
* **(1)⇔(2).** N(α)=p², α∉pO forces p split and (α)=𝔭² (or 𝔭̄²) ✓; α totally positive ⇒ narrow order |2 ✓; conversely narrow order 2 gives a totally positive generator not in pO (𝔭̄∤𝔭²) ✓.
* **Not ordinary order one (signs).** Totally positive units = λ^ℤ: any norm-one unit >1 exceeds 4√D and λ<16D, so λ is not a proper power ✓. Scalar coefficient is multiplicative mod 2B (4D≡0 mod 2B) and ≡1 for λ ✓; for ξ of norm ±p it is ≡±p for ξ² ✓; the reduced α has scalar ≡s mod 2B; 0<p−s<p+s=2(p−r)<4r≤2B ⇒ contradiction ✓. Hence narrow order exactly 2 and ordinary order exactly 2.
  * *Simpler alternative (optional):* at these levels no element of norm ±p exists at all. Reducing ξ=x+2y√D by λ-powers to |ξ|∈[√(p/λ),√(pλ)], norm +p gives 4|y|√D≤√p(√λ−1/√λ)=2√(pQ), and norm −p gives 4|y|√D≤√p(√λ+1/√λ)=2√(p(Q+1)). Either way |y|≤√(p/(4B))<1 since 4B=8er>8p/3. So y=0 and x²=±p, which is impossible. The ideals above p are therefore never principal at these levels, regardless of (2).
* **Independent numerical check (two directions).** All Mordell-class primes p<20 000, all primes r∈(p/3,p/2), e,f∈{1,2}, p∤D: 43 212 instances, (2) (by exhaustive y≤p²/(4B) with the a>0 window) agrees with (3) (by the x-loop Type II engine including all nonprimitive scalings) in every case; 32 positives, each with (D/p)=1, s=p−2r, and no norm ±p element. Also (3)⇒(2) for every Type II row with prime r∈(p/3,p/2) at any e,f. An extended run to p<33 889 (121 308 instances, 58 positives) also agreed (75 s; the committed replay uses 20 000).

## 4. §11

* **3361:** independent engine gives exactly the two primitive rows (1,29,29,10), (5,34,5,1), with r=1679=23·73, 1661=11·151 ✓; scaling preserves s ✓. Thus §10(2) fails for **every** prime r∈(p/3,p/2) and every e,f at 3361 — the claimed "false uniformly at 3361" ✓.
* **Guard:** p²=s²+4Bab and fs=a+b≤ab+1 put s on the guard list, so a singleton list {p−2r} forces p−s=2r and p+s=4eab without primality ✓; both 3361 rows meet it (author assertion) ✓.
* **Prime-r payments** (1249,2,7), (33937,1,1), (48259,7,2) at 2521, 68209, 96769: r prime in range, witnesses found by my own cond2 ✓.
* **(11):** θ=dX+2Y√D, θ²/d=(dX²+4cY²)+2(2XY)√D∈O, totally positive for d>0, norm p² ✓; α∈pO ⇒ p|XY ⇒ p|X and p|Y (p∤c, p∤d) ⇒ p²|p ✗ ✓. (Implicitly d,c>0; say so.)
* **Circularity map:** forward y=2XY even, λ^{±1} changes y by xf mod 2, preserved for f even, and fs odd for f odd ✓. Converse: (2efb−1)(2efa−1)=ef²(p−s)+1=Q+1 ✓ and d−cb²=2eb(f(2r−p)+b)−r=−2eab−r=−p ✓; at (5,34,5,1): d=563079, c=490 ✓ (replayed).
* **Z=89 minimality:** the λ-reduction bound |X|≤Z√(pQ/d) is correct ((√λ−1/√λ)²=4Q; d|D keeps the lattice). **Independent replay** with the *other* variable: opposite-sign conjugates give |Y|≤Z√(p(Q+1)/(4c)); exhausting Z≤89 finds only (Z,X,Y)=(89,549,2887) ✓. D=2·3·7·107·1123, (D/p)=1, and r=1123 has no §10 witness ✓.
* **Local solubility:** −p/d≡1 mod 8 at 2; nonsingular solutions found by brute force mod q² for q=3,7,107 and mod 1123, and an odd-X solution mod 32 ✓; the arguments at p and at unramified odd primes are standard ✓.

## 5. Optional

* O1. §9: record that at 14401, m=1 has prime t=33967>2p and m=3 has prime t=11027≤2p (so the finite kill is (t≤2p, m≤2)-specific).
* O2. §10: drop "at p≡1 mod 3" (integer r>p/3 already gives 3r≥p+1); optionally add the one-line "no element of norm ±p" argument (§3 above), which makes non-principality automatic at these levels.
* O3. §11: state d,c>0 in (11); "divisor of pf+a" should presumably read "pf+a+b".
* O4. §0: §§9,11 finite tests can now be labelled CERTIFIED (author + Opus replay); §10 has had one cross-model review.

## 6. Not checked

Author's `rows()` was not re-audited beyond R1b; ideal-theoretic background for non-maximal orders taken as standard; no Lean; no literature search on narrow 2-torsion formulations of ES.

## 7. Replay

Author scripts at 383bda638: `z98_seventeen_lift` 0.13 s (2521: t=599; 68209: 54799; 96769: 92383; 14401: None), `z98_seventeen_norm` 0.15 s — outputs match the note. Independent: `(ulimit -v 2000000; timeout 89 uv run --offline --no-project python -B rep17r1c.py)`, 15.8 s:

```
1 14401 primitive rows 13 payments (F,K,D) 28 R = {13: 1, 277: 1}
  m=1: sources 29, prime t: 3, prime t<=2p: [], least prime t: [33967, 13032143, 907902287]
  m=2: sources 42, prime t: 5, prime t<=2p: [], least prime t: [33967, 342071, 13032143]
  m=3: sources 54, prime t: 9, prime t<=2p: [11027], least prime t: [11027, 33967, 110567]
  m=4: sources 55, prime t: 6, prime t<=2p: [], least prime t: [31319, 33967, 342071]
  m=5: sources 47, prime t: 5, prime t<=2p: [], least prime t: [33967, 13032143, 319730471]
2 prop (2)<=>(3): checked 43212 agree 43212 with (2) true 32 max p 19999
3 3361 rows [(1, 29, 29, 10), (5, 34, 5, 1)] r: [(1661, {11: 1, 151: 1}), (1679, {23: 1, 73: 1})]
4 points with Z<=89: [(89, 549, 2887)]
  local mod q^2 (nonsingular) for q=3,7,107: [True, True, True] q=1123 mod q: True mod 32: True
```

```python
"""Independent Opus replay for SEVENTEEN R1c (666175574..383bda638). Own engines, bounded loops."""
from math import gcd, isqrt
import time
t0 = time.time()

def factor(n):
    f = {}; d = 2
    while d * d <= n:
        while n % d == 0: f[d] = f.get(d, 0) + 1; n //= d
        d += 1 if d == 2 else 2
    if n > 1: f[n] = f.get(n, 0) + 1
    return f
def isprime(n): return n > 1 and factor(n) == {n: 1}
def divisors_f(fa):
    ds = [1]
    for q, e in fa.items(): ds = [d * q**k for d in ds for k in range(e + 1)]
    return ds
def divisors(n): return divisors_f(factor(n))
def issq(n): return n >= 0 and isqrt(n)**2 == n
MORD = {1, 121, 169, 289, 361, 529}

def typeII(p):
    """primitive rows (a<=b, e, f), via the x-loop (mY-x)(mZ-x)=x^2."""
    out = set()
    for x in range(p // 4 + 1, 3 * p // 4 + 1):
        m = 4 * x - p
        X2 = x * x
        for a in divisors_f({q: 2 * e for q, e in factor(x).items()}):
            if a * a > X2 or (a + x) % m or (X2 // a + x) % m: continue
            Y, Z = (a + x) // m, (X2 // a + x) // m
            g = gcd(Y, Z); b, d = Y // g, Z // g
            e = x // (b * d); f = g // e
            assert 4 * e * f * b * d == p * f + b + d
            out.add((min(b, d), max(b, d), e, f))
    return out

def all_rows(p, rows=None):
    """all (a,b,e,f), including nonprimitive scalings (sa,sb,e/s^2,sf)."""
    res = set()
    for a, b, e, f in (rows or typeII(p)):
        for s in range(1, isqrt(e) + 1):
            if e % (s * s) == 0: res.add((s * a, s * b, e // (s * s), s * f))
    return res

def payments(p, rows):
    res = set()
    for a, b, e, f in all_rows(p, rows):
        for k, d in ((a, b), (b, a)):
            res.add((f, k, 4 * e * f * k - 1))
    return res

# (1) §9 at 14401, m = 1..5, prime t <= 2p and also all t (census)
def sources(p, m, pays):
    out = set()
    for F, K, D in pays:
        H = m * m * F; N = m * m * (p * F + K)
        for a in divisors(N):
            b2 = N // a
            if a > b2 or (a + b2) % 2: continue
            A = (a + b2) // 2; u = (b2 - a) // 2
            for v in range(isqrt(H - 1) + 1):
                num, den = A * A - p * H, H - v * v
                if num > 0 and num % den == 0 and (num // den) % 4 == 3:
                    t = num // den
                    assert A * A + t * v * v == (p + t) * H and A * A - u * u == N
                    out.add((t, m, F, K, D, A, u, v))
    return out
p = 14401
assert isprime(p) and p % 840 == 121 and all(q % 3 == 1 for q in factor((p + 3) // 4))
rows = typeII(p); pays = payments(p, rows)
print("1 14401 primitive rows", len(rows), "payments (F,K,D)", len(pays), "R =", factor((p + 3) // 4))
for m in range(1, 6):
    S = sources(p, m, pays)
    pr = sorted({x[0] for x in S if isprime(x[0])})
    print("  m=%d: sources %d, prime t: %d, prime t<=2p: %s, least prime t: %s" %
          (m, len({x[0] for x in S}), len(pr), [t for t in pr if t <= 2 * p][:5], pr[:3]), f"{time.time()-t0:.1f}s")
    if time.time() - t0 > 40: break

# (2) §10 proposition: (2) <=> (3) on Mordell-class primes, all primes r in (p/3,p/2), e,f <= 2;
#     plus (3)=>(2) for every (r,e,f) arising from any Type II row; and non-principality of p-ideals.
def cond2(p, r, e, f):
    B = 2 * e * r; Q = B * f * f; D = B * (Q + 1)
    hits = []
    for y in range(1, p * p // (4 * B) + 1):
        h = p * p + 4 * D * y * y; x = isqrt(h)
        if x * x == h:
            s = x - 2 * B * f * y; a = f * s - y
            if a > 0 and y % p: hits.append((a, y, s))
    return hits
def principal_pm_p(p, D):
    # brute norm +-p elements x+2y sqrt(D) with |y| <= 3 (the note's level forces y=0 anyway)
    return any(issq(4 * D * y * y + sgn * p) for y in range(0, 4) for sgn in (1, -1))
checked = agree = n2 = 0; PMAX = 20000
for p in range(2, PMAX):
    if p % 840 not in MORD or not isprime(p): continue
    rows = typeII(p); ar = all_rows(p, rows)
    three = {((p - (a + b) // f) // 2, e, f) for a, b, e, f in ar}
    for r in range(p // 3 + 1, (p + 1) // 2):
        if not isprime(r): continue
        for e in (1, 2):
            for f in (1, 2):
                B = 2 * e * r; D = B * (B * f * f + 1)
                if D % p == 0: continue
                c2 = bool(cond2(p, r, e, f)); c3 = (r, e, f) in three
                checked += 1; agree += (c2 == c3); n2 += c2
                if c2:
                    assert pow(D % p, (p - 1) // 2, p) == 1 and not principal_pm_p(p, D)
                    for a, y, s in cond2(p, r, e, f): assert s == p - 2 * r
    for r, e, f in three:
        if p / 3 < r < p / 2 and isprime(r): assert cond2(p, r, e, f), (p, r, e, f)
    if time.time() - t0 > 75: break
print("2 prop (2)<=>(3): checked", checked, "agree", agree, "with (2) true", n2, "max p", p, f"{time.time()-t0:.1f}s")

# (3) §11 3361: rows, r composite, guard; 2521/68209/96769 prime-r payments
p = 3361
rows = typeII(p)
print("3 3361 rows", sorted(rows), "r:", [((p - (a + b) // f) // 2, factor((p - (a + b) // f) // 2)) for a, b, e, f in rows])
for p_, r, e, f in ((2521, 1249, 2, 7), (68209, 33937, 1, 1), (96769, 48259, 7, 2)):
    assert isprime(r) and p_ / 3 < r < p_ / 2 and cond2(p_, r, e, f)
# circularity map at second 3361 row
a, b, e, f, r = 5, 34, 5, 1, 1661
d, c = r * (2 * e * f * b - 1), 2 * e * (2 * e * f * a - 1)
B = 2 * e * r; D = B * (B * f * f + 1)
assert d * c == D and d - c * b * b == -3361 and (d, c) == (563079, 490)

# (4) §11 minimal Z for 23583 X^2 - 856 Y^2 = -3361 Z^2 by a Y-loop (|Y| <= Z sqrt(p(Q+1)/(4c)))
p, r = 3361, 1123; B = Q = 2 * r; D = B * (Q + 1); d = 23583; c = D // d
assert D == 2 * 3 * 7 * 107 * 1123 and d * c == D and pow(D, (p - 1) // 2, p) == 1 and not cond2(p, r, 1, 1)
pts = []
for Z in range(1, 90):
    ymax = isqrt(Z * Z * p * (Q + 1) // (4 * c)) + 1
    for Y in range(ymax + 1):
        num = 4 * c * Y * Y - p * Z * Z
        if num >= 0 and num % d == 0 and issq(num // d): pts.append((Z, isqrt(num // d), Y))
print("4 points with Z<=89:", pts)
# local solubility by brute force modulo q^2 for odd q | D and mod 32 at 2, and mod p^2
def local(q, mod):
    return any((d * X * X - 4 * c * Y * Y + p) % mod == 0 and ((2 * d * X) % q or (8 * c * Y) % q)
               for X in range(mod) for Y in range(mod))
print("  local mod q^2 (nonsingular) for q=3,7,107:", [local(q, q * q) for q in (3, 7, 107)],
      "q=1123 mod q:", local(1123, 1123), "mod 32:", any((d*X*X - 4*c*Y*Y + p) % 32 == 0 and X % 2 for X in range(32) for Y in range(32)),
      f"{time.time()-t0:.1f}s")
```
