# REVIEW_CRUX_OPUSC — hostile cross-lab review of z133 CRUX at `5260b7709`

Reviewer: Claude Opus (author: Astra), independent. Object: `git show 5260b7709:notes/z133/CRUX.md`; delta
`git diff 52017bc0f..5260b7709` (only `notes/z133/CRUX.md`, +31/−7; no scripts or data in the delta). Focus as
requested: the new nonbase bound `N(p)≪p^(1/7+ε)` (resultants), the CRT limiting law and mean bound, the WINDSEMI
priority paragraph, the new §5 example sentence. No signed extension.

**Verdict: ACCEPT-WITH-FIXES (all fixes minor and editorial; no mathematical error found).** No proof of ES is
claimed and none is implied. The §0 scope ("supplies no unconditional solution at the prescribed prime"; "comparison
over primes, not a guarantee for the given p") is accurate.

**Triage: agree with NULL for STATUS, STATUS delta none.** The ordinary matching and collision recursion are
anticipated by WINDSEMI §§12–13 (checked, below); the new content is a count refinement and a distributional
statement on a correction term, with no existence consequence. At most one WAVES line.

## 1. What I checked, line by line

### 1.1 Recursion facts used by §4 (hand + machine)
* Index 2 closed form: from (6), `S₁=16λ, A₁=4λ(16λ+1)`, `S₂=(16λ+1)²=r²`, `A₂=4λr(r+1)=(r³−r)/4`, so
  `n=r³−r−1`. Matches the note and the 679249 states `(4,1),(68,16),(1224,289)`. ✓
* `n_i(T) | 16T·S_i(T)²−1` **as polynomials**: holds because (9) gives `16ef−1=M·D`, `D=4d−σ`, `d=A−4λS`, all
  polynomial in λ, so the identity holds at infinitely many λ hence identically. At i=2 explicitly
  `r⁵−r⁴−1=(r³−r−1)(r²−r+1)`. Machine: remainder 0 at i=2,4,6. ✓
* Completeness of §3 (not in the delta, but (11) and the law rest on it): brute force over **all** `A≤6000` of the
  auxiliary system `e,f<A, e,f|A², 4A−1 | 16ef−1` (f is forced as `(16e)⁻¹ mod n`) gives 11,215 triples
  `(A,e,f)`, **identical** to the set produced by (6)–(7) at even indices. ✓

### 1.2 Bound (11), `N(p)≪_ε p^(1/7+ε)`
* `i≥6`: `(16λ)^(i+1)≤n+1≤p` ⇒ `λ≤p^(1/7)/16`; ordered (a,b) with `ab≤X` number `≪X log X`; `≪log p` indices. ✓
* `i=2,4`: since `4e<4A=n+1`, `k=(p+4e)/n<p/n+1` and `nk<2p`, so `λ³k≪p` (λ⁵k at i=4), hence
  `min(a,b,k)≪p^(1/7)`. ✓ (min(a,b)≤√λ alone gives 1/6; adding k gives 1/7.)
* Fixed k: k fixes `x=(p+k)/4` of the **smaller** triple of (8) (the one with `E=e`); `x=Ak−e` and `e|A²` give
  `e|x²`, hence `S|x²`; S strictly increasing in λ at fixed i ⇒ `≤2τ(x²)τ(λ)`. ✓
* Fixed a: `n_i(λ) | p+4aS_i(λ)`; Bézout ⇒ `n_i(λ)|R`, `R=Res(n_i, p+4aS_i)`, `|R|≤p^{O(1)}` (a<p, i∈{2,4}). Nonzero:
  both leading coefficients (`16^(i+1)`, `4a·16^i`) are units mod p, so `R mod p = Res(n_i, 4aS_i) mod p`, and a
  common root t mod p would give `16tS(t)²=1` and `S(t)=0`. ✓ **Independent strengthening (machine):**
  `Res(n_i,S_i)=2^24, 2^80, 2^168` (i=2,4,6), so `R≡±(4a)^(i+1)·2^k≢0 mod p` for every odd p — a one-line
  alternative proof the note may cite. Then n is a divisor of R and n↦λ is injective. ✓
* Fixed b: `n|bp+4λS` follows from multiplying by b; second polynomial reduces to `4T·S_i(T)` mod p; `Res(n_i,T)=±1`
  (machine: 1 at i=2,4,6), consistent with "excludes T=0". ✓
* Example multiples at i=2 (hand): with `r³≡r+1 (n)` and `c=p+4a`: `cr≡−4a`, cube ⇒ `c²p≡−(4a)³`, i.e.
  `n | (4a)³+p(p+4a)²`. With `c=4bp+1`: `4bp+r+1−r²≡0`, ⇒ `cr≡−(c−1)`, cube ⇒ `n|(4bp)³+(4bp+1)²`. Both ✓.
* Implicit point worth one sentence (not an error): any row with `n|p+4e` automatically has `n<p/2` (k≡3 mod 4 forces
  k≥3, `n<(p+n)/3`), so N(p) is literally the sum over **all** rows of `1[n|p+4e]`; the limiting law silently uses
  this.

### 1.3 Limiting law (§4)
* Row mean: for units ω mod `L=lcm(840,n)` conditioned on `ω≡c (840)`, `P(ω≡−4e (n)) = φ(840)/φ(L) =
  φ(g)/φ(n)`, `g=gcd(n,840)`, iff `c≡−4e mod g`, else 0 (using `φ(lcm)φ(gcd)=φ(840)φ(n)`; `(4e,n)=1` since `e|A²`). ✓
* Finite truncations: joint law of finitely many indicators is a function of p mod a fixed modulus ⇒ PNT in APs. ✓
  "No independence assumption" is correct.
* Tail uniformity: rows `Y<n≤√P` by Brun–Titchmarsh mod `q=lcm(840,n)≤840√P` (`log(P/q)≫log P`), relative mass
  `≪1/φ(n)`, dyadic row count `≪T^(1/3)log T`, `n/φ(n)≪n^ε` ⇒ `≪Y^(−2/3+ε)`. Rows `n>√P` via (12):
  `≪P^(2/3)log P` integers against `≍P/log P` primes ⇒ `o(1)`. CRT tail is the same series. Markov on tails ⇒ TV
  convergence for an integer-valued variable, and mean convergence. ✓ (Label: PROVED rel. PNT-AP and BT — both
  standard.)
* Mean bound: `n` odd ⇒ `g|105`, `φ(g)≤48` ✓; `q/(q−1)≤q^(1/6)` for q≥5 (5: 1.25<1.308) ✓, `(3/2)/3^(1/6)=1.249<5/4` ✓;
  `n≥(1−1/4096)(16λ)^(i+1)` since `(16λ)^(i+1)≥4096` ✓; step ratio `16^(−5/3)` between consecutive even i and
  `ζ(s)≤ζ(5/2)≤1+1/(s−1)=5/3` ✓. Numerics: with ζ(5/2)=1.34149 the bound is 0.1065; with 5/3 it is 0.1644 <1/5. ✓
* Positivity: `a=1,b=3,i=2`: `S=2401=49², A=29400, n=117599=23·5113`, `gcd(n,840)=1` ⇒ compatible with every c. ✓

### 1.4 Independent numerical calibration (EVIDENCE)
* Truncated limiting means (all 10,005 nonbase rows with `n≤10¹³`, exact φ and compatibility):
  c=1: 4.3e-5, 121: 4.0e-5, 361: 4.0e-5; c=169, 289, 529: 1.19e-3. The split is the λ=1 row `n=4895=5·11·89`,
  compatible only with c≡4 mod 5 (`−4·289≡4`), i.e. 169,289,529 (679249≡529 ✓).
* Empirical over primes `p≤10⁹` in each class (deterministic `isprime` on the CRT progressions; prime count per class
  approximated by `li(10⁹)/192≈264,840`): hits 7, 6, 334, 314, 9, 323 for c=1,121,169,289,361,529; empirical means
  2.6e-5, 2.3e-5, 1.26e-3, 1.19e-3, 3.4e-5, 1.22e-3; `max N(p)=1`. Consistent with the law. The stated `(0,1/5)` is
  correct but ~170× loose.

### 1.5 Examples
* p=8521: both triples sum to 4/p exactly ✓; `k=275, 279`; the only `d|x²`, `d≤x`, `d≡−x (k)` are `[1]` and `[32]`
  ✓; factorizations ✓. The complementation remark `(kA−x)(kB−x)=E·E_B=(AB/F)²=x²` ✓, and `gcd(d,k)=1` makes the
  test symmetric under complementation ✓. "Worst case on a two-element list" (⌈2/2⌉=1) ✓.
* p=679249: `4895|680405=4895·139` ✓; triples `(169847, 831400776, 488619126648)`, `(169848, 831400776,
  27239922647)` sum to 4/p ✓; cofactors 719352, 40103 ✓; p≡529 (840) ✓.

### 1.6 Priority (WINDSEMI §§12–13)
* Read WINDSEMI §§11–13 at `5260b7709`. §13: ≤2 unordered Type II triples per inverse label `[q]`; CRUX (2) gives
  `nm≡1 (p)`, so a triple sharing pA with T₁ and pB with T₂ puts T,T₁,T₂ (distinct: two shared denominators fix a
  triple) in one label class — contradiction. So privacy and the matching **do** follow from WINDSEMI §13, as the note
  now says. ✓
* Dictionary claim (C=A, D=b, E=a, smaller divisor `aS=Ec²`, larger `=Da_W²=aS+na`): machine-checked on all 3,364
  rows with `a,b<30`, i≤6: S is an odd square c², `a_W²=(aS+na)/b` integral, `C=Da_Wc`, (16) holds, `(a_W,c)=1`.
  0 mismatches. ✓ So the §3 recursion is a reparametrisation of WINDSEMI (16); the priority wording is fair.
* Method precedent (not result precedent): the PNT-AP + tightness template for a limiting law over Mordell classes is
  already used in `BRAINSTORM/z45_critical_chaos.md` and z58 WITNESS (`data/z58/xreview/REVIEW_WITNESS.md`). No
  repository precedent found for the 1/7 bound or for a law of N(p) (git grep on "limiting law/distribution",
  "converges in law", `p^(1/7`).

## 2. Required fixes (minor, by location)
1. **§4 "Limiting law", mean formula:** state the compatibility condition explicitly: sum over nonbase rows with
   `c≡−4e mod gcd(n,840)`. Replace "uniform CRT unit digits conditioned on c" by "Haar measure on `Ẑ^×` (equivalently
   uniform units modulo any finite modulus) conditioned on `ω≡c mod 840`".
2. **§4 limiting law, first sentence:** add that `n|p+4e` already forces `n<p` (k≡3 mod 4, k≥3), so N(p) equals the
   full row sum with no `n<p` cut-off; the transfer uses this.
3. **§0 Label:** write "PROVED rel. Brun–Titchmarsh and PNT in fixed progressions" for the distributional part
   (currently "Distribution relative to …" without the label word).
4. **§0 Result / §4 mean:** keep `(0,1/5)` as the proved statement but add the calibrated values (EVIDENCE): ≈1.19·10⁻³
   on c=169,289,529 and ≈4·10⁻⁵ on c=1,121,361 (driven by the λ=1 row n=4895), so readers do not read 1/5 as typical.

Optional: cite `Res(n_i,S_i)=2^k` (i=2,4) as the cleanest nonvanishing argument; note that S is an odd square at even
indices (implicit in the WINDSEMI dictionary); cite z45/z58 as method precedent for the PNT-AP limiting law.

## 3. Stress points tried and survived
* Could different rows give the same move (double counting in N)? No: §3 descent is reversible; brute force bijective
  up to A=6000.
* Could the resultant vanish for special a,b or small p? No: its residue mod p is `±(4a)^(i+1)2^k`, with `a<p`.
* Could the tail estimate fail at n just below/above √P? BT needs `q<P`; `840√P<P` for large P; above √P the integer
  count (12) suffices with room `P^(−1/3)`.
* Does privacy/matching give anything at the prescribed p? No; the note says so (§5 last paragraph, Scope).

## 4. Coverage and what was NOT checked
Checked: all of the delta. Machine: §3 completeness (A≤6000), polynomial divisibility and resultants (i=2,4,6), the
WINDSEMI dictionary (a,b<30, i≤6), both §5 numerical examples, the 117599 row, the mean constant, truncated means
(n≤10¹³) and empirical counts (p≤10⁹, prime totals approximated by li). Hand: (11) branches, both i=2 multiples, row
mean formula, BT/PNT tail argument, Euler-factor and ζ bounds.
Not checked: §§1–2 proofs (outside the delta; privacy cross-checked via WINDSEMI §13 only); the (10)↔★ bijection
beyond the i=0 rows inside the brute-force set; the `R(p)` exponent 6801/21497 citation; the §2 orientation/selection
argument; §5 orientation checks at 241, 409, 2521, 3361; WINDSEMI §13's own proof (relied on its review #17).

## Appendix: replay (scratch `/tmp/crux_opusc.yP3Ucd`, `ulimit -v 3000000`, one process, ~1 s)
`uv run --offline --no-project --with sympy python -B replay.py`

```python
import sys, math
from fractions import Fraction as Fr
from sympy import symbols, resultant, expand, factorint, divisors, isprime, totient, Poly, div, li

T = symbols('T')

def rows(lam, imax):
    A, S, sig = 4*lam, 1, -1
    out = [(0, A, S)]
    for i in range(1, imax+1):
        S = S + 4*A + sig
        A = A + 4*lam*S
        sig = -sig
        if i % 2 == 0:
            out.append((i, A, S))
    return out

# 1. polynomial forms, divisibility n | 16 T S^2 - 1, resultants
print("== polynomials")
for i in (2, 4, 6):
    (ii, A, S), = [r for r in rows(T, i) if r[0] == i]
    n = expand(4*A - 1); S = expand(S)
    q, rem = div(Poly(16*T*S**2 - 1, T), Poly(n, T))
    print(i, "deg n", Poly(n, T).degree(), "lc n", Poly(n, T).LC(), "deg S", Poly(S, T).degree(), "lc S", Poly(S, T).LC(),
          "rem", rem.as_expr(), "Res(n,S)=", factorint(resultant(n, S, T)), "Res(n,T)=", resultant(n, T, T))
    if i == 2:
        r = 16*T + 1
        print("  n==r^3-r-1:", expand(n - (r**3 - r - 1)) == 0, "S==r^2:", expand(S - r**2) == 0)

# 2. brute-force doubles vs recursion
print("== brute force doubles A<=AMAX")
AMAX = 6000
brute = set()
for A in range(1, AMAX+1):
    n = 4*A - 1
    A2 = A*A
    for e in divisors(A2):
        if e >= A: break
        if math.gcd(e, n) != 1: continue
        f = pow(16*e, -1, n)
        if f < A and A2 % f == 0:
            brute.add((A, e, f))
rec = set()
for a in range(1, AMAX):
    for b in range(1, AMAX//(4*a) + 2):
        lam = a*b
        if 4*lam > AMAX: break
        for (i, A, S) in rows(lam, 12):
            if A > AMAX: break
            rec.add((A, a*S, b*S))
print("brute", len(brute), "rec", len(rec), "equal", brute == rec)

# 3. WINDSEMI (16) correspondence: D=b, E=a, C=A, E c^2 = aS (c odd), D a_W^2 = aS + n a
print("== WINDSEMI map")
bad = 0; cnt = 0
for a in range(1, 30):
    for b in range(1, 30):
        for (i, A, S) in rows(a*b, 6):
            n = 4*A - 1
            c = math.isqrt(S)
            ok = c*c == S and c % 2 == 1
            num = a*S + n*a
            ok = ok and num % b == 0 and math.isqrt(num//b)**2 == num//b
            if ok:
                aw = math.isqrt(num//b); D, E = b, a
                ok = (D*aw*c == A) and (D*aw*aw - 4*D*E*aw*c - E*c*c == -E) and math.gcd(aw, c) == 1 and E == D*aw*aw//(c*c + n) and (D*aw*aw) % (c*c+n) == 0
            cnt += 1; bad += (not ok)
print("rows", cnt, "mismatch", bad)

# 4. examples
print("== examples")
def chk(t, p):
    return sum(Fr(1, z) for z in t) == Fr(4, p)
p = 8521
for t in [(2199, 68168, 149901432), (2200, 68168, 4686550)]:
    print(t, chk(t, p))
for x in (2199, 2200):
    k = 4*x - p
    ds = [d for d in divisors(x*x) if d <= x and (d + x) % k == 0]
    print("x", x, "k", k, "d list", ds, factorint(x))
p = 679249
a = b = 1
(i, A, S) = rows(1, 2)[1]
n = 4*A - 1; e = a*S; f = b*S
print("A,S,n", A, S, n, (p + 4*e) % n == 0)
x = (p*A + e)//n; B = (A + p*f)//n
t1 = (x, p*A, p*(B + b*p)); t2 = (x + a, p*A, p*B)
print(t1, chk(t1, p), t2, chk(t2, p), "cofactors", B + b*p, B, "p mod 840", p % 840)
print("117599 row:", rows(3, 2)[1], 4*rows(3, 2)[1][1]-1, math.gcd(117599, 840), factorint(117599))

# 5. mean bound numeric and exact truncated means per class
z52 = sum(1/k**2.5 for k in range(1, 200000)) + 2/3*200000**-1.5
bound = 60*(1-1/4096)**(-5/6)*16**-2.5*z52**2/(1-16**(-5/3))
print("zeta(5/2)~", z52, "bound", bound, "with 5/3:", 60*(1-1/4096)**(-5/6)*16**-2.5*(25/9)/(1-16**(-5/3)))
classes = [1, 121, 169, 289, 361, 529]
NMAX = 10**13
rl = []
for a in range(1, 2000):
    for b in range(1, 2000):
        lam = a*b
        if (16*lam)**3 > 2*NMAX: break
        for (i, A, S) in rows(lam, 10)[1:]:
            n = 4*A - 1
            if n > NMAX: break
            rl.append((n, a*S, a, b, i))
print("rows with n<=1e13:", len(rl))
means = {c: 0.0 for c in classes}
for (n, e, a, b, i) in rl:
    g = math.gcd(n, 840)
    ph = int(totient(n))
    for c in classes:
        if (c + 4*e) % g == 0:
            means[c] += int(totient(g))/ph
print("truncated means", {c: round(v, 6) for c, v in means.items()})

# 6. empirical N(p) over primes p<=P in each class (rows with n<P), Miller-Rabin via sympy isprime
P = 10**9
hits = {c: 0 for c in classes}
multi = 0
from collections import Counter
perp = Counter()
for (n, e, a, b, i) in rl:
    if n >= P: continue
    r0 = (-4*e) % n
    L = n*840//math.gcd(n, 840)
    for c in classes:
        g = math.gcd(n, 840)
        if (c - r0) % g: continue
        # solve p = r0 mod n, p = c mod 840
        # brute CRT step
        p0 = r0
        while p0 % 840 != c: p0 += n
        for pp in range(p0, P+1, L):
            if isprime(pp):
                hits[c] += 1; perp[pp] += 1
npr = float(li(P) - li(2))/192
print("P", P, "approx primes per class", round(npr), "hits", hits, "emp means", {c: round(h/npr, 6) for c, h in hits.items()}, "max N(p)", max(perp.values()) if perp else 0)
```

Output:
```
== polynomials
2 deg n 3 lc n 4096 deg S 2 lc S 256 rem 0 Res(n,S)= {2: 24} Res(n,T)= 1
  n==r^3-r-1: True S==r^2: True
4 deg n 5 lc n 1048576 deg S 4 lc S 65536 rem 0 Res(n,S)= {2: 80} Res(n,T)= 1
6 deg n 7 lc n 268435456 deg S 6 lc S 16777216 rem 0 Res(n,S)= {2: 168} Res(n,T)= 1
== brute force doubles A<=AMAX
brute 11215 rec 11215 equal True
== WINDSEMI map
rows 3364 mismatch 0
== examples
(2199, 68168, 149901432) True
(2200, 68168, 4686550) True
x 2199 k 275 d list [1] {3: 1, 733: 1}
x 2200 k 279 d list [32] {2: 3, 5: 2, 11: 1}
A,S,n 1224 289 4895 True
(169847, 831400776, 488619126648) True (169848, 831400776, 27239922647) True cofactors 719352 40103 p mod 840 529
117599 row: (2, 29400, 2401) 117599 1 {23: 1, 5113: 1}
zeta(5/2)~ 1.3414872572508894 bound 0.1065145070147867 with 5/3: 0.1644118656643891
rows with n<=1e13: 10005
truncated means {1: 4.3e-05, 121: 4e-05, 169: 0.001193, 289: 0.00119, 361: 4e-05, 529: 0.00119}
P 1000000000 approx primes per class 264840 hits {1: 7, 121: 6, 169: 334, 289: 314, 361: 9, 529: 323} emp means {1: 2.6e-05, 121: 2.3e-05, 169: 0.001261, 289: 0.001186, 361: 3.4e-05, 529: 0.00122} max N(p) 1
```
