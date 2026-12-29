# REVIEW_WRAP_OPUS — hostile cross-lab review of z127 WRAP at `14e48be49`

Reviewer: Claude Opus (Pi side agent z127-rwrap). The work under review is Astra-authored. Object:
`git show 14e48be49:notes/z127/WRAP.md`. The diff `446540a69..14e48be49` is that one note only: **no scripts or data were
committed**, and the only computation is the inline §5 control. I reviewed §0 and §§1–2 line by line, and §§3–5 for
their main deductions.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error. §1's identities hold identically, which is stronger than
the note states. Every §1 completion I built is an exact matrix-verified pair with the claimed diagonals. §2's chain
(sieve supply → (7) → DeVos–Goddyn–Mohar–Šámal → no proper stabiliser → paid subproduct → bookkeeping → multiplicity)
survived a hand check, inequality by inequality, and its bookkeeping was replayed at 167-digit primes. §§3–4 hold up on
reading. The §5 control replays exactly. The fixes are about form: the triage class, the label and the visibility of
GRH, one ambiguous "in particular", a citation gap and replayability.

**No CLAIMED proof.** The note proves nothing about ES at a typical prime or at a global minimum, and it says so.
Hypothesis (5) holds only on an extremely sparse set of p.

Triage: **NULL** (the WAVES line only, no STATUS change). At most one merged FRONTIER §6/§7 line next to the BYPASS
unbroken-pair entries, saying that the factor-rich unbroken odd pairs `R≥5` drop to three (rel. GRH). STATUS delta: none
(agreed).

## 1. What I replayed

I worked in the scratch directory `mktemp -d` → `/tmp/rwrap.UAR2wb`, using `uv run --offline --no-project python`,
`ulimit -v 1000000` and `timeout ≤90 s`. Everything was single-process, and the heaviest run took 19 s. The engine is
in the appendix.
* `word` is `A^{l1}B^{l2}…` with `A=[1,0;2,1]` and `B=[1,−2;0,1]`.
* `is_pair` checks `D F = ±(J G J) D` exactly.
* `K` is the negative continuant of the doubled powers.
* `build` is the append-and-reverse construction below BYPASS (12), with integrality and positivity asserted.

I validated the engine on the BYPASS §11 control `p=62253361`. The original `(3927,1,1,1,1,1,3964)` and its reverse
form a pair, as does the stated §11 three, with bottom-right `47119` and top-left `47563`.

| claim | replay | result |
|---|---|---|
| §1 converse: every `q|1+4R²p` with `q,Q≡2R+1 (4R)` gives the symmetric unbroken pair with exterior powers `((q−1)/(2R)+1)/2`, `((Q−1)/(2R)+1)/2` | random primes `p≡1 (4)`, `R∈{3,…,13}`, 2,826 oriented inputs (two seeds) | all are matrix-verified pairs, with q bottom-right. U and V are odd |
| §1 Rr=g+C, Cs=4Rg+1, integrality of x,y, the identities (4), the prefix values `K(L[:4])=U`, `K(M[:4])=V`, `K(L[1:4])=2g`, `K(M[1:4])=2Rg`, `UX−2gK(L)=2`, `VY−2RgK(M)=2R`, U,V odd | **generatively**: 200,000 random `(R,b,x,y)`, `R∈{3,5,7,9,11,13,15,21}`, `b<60`, `x,y<50`, with U,V defined from x,y | no failures. Moreover `g|RUV−1` always and `K(L)=K(M)=(RUV−1)/g≡C (4R)` in **every** case: the template is an identity in `(b,x,y)` (see F5) |
| §1 completion: positive appended powers, a pair of winding 3 (7+7 powers), diagonals `{q, Q+4R²gp}`, the same lift sign | 3,000 of these at primes `p≡1 (4)` found in the class `p≡−(4R²)⁻¹ (q)` with `Q≡C (4R)`; plus 21 hits found by divisor search on actual `N=1+4R²p` (`p∈[10⁸,10¹⁰]`, `b≤40`) | all matrix-verified. The lift sign is +1 in all 3,000 |
| §2 subproduct bookkeeping (S in one class mod 12 of order h, a subset T with `|T|≡0 (h)` and `∏T≡−(gq₀)⁻¹ (V)`, transfer, `q′≡7 (12)`, `3V|gq′+1`, `7V≡−1 (12g)`) | R=3, `b∈{4,8,12}` (the `b=(R+1)j` family), six primes p of 167 digits built by CRT so that 70 small primes divide `N=1+36p`, 288 (class, V) attempts with `|S|=11…22` | 204 attempts reached the target by exact DP over subset products. **All 204** give `q′≡7 (12)`, `(2)` firing, and a matrix-verified three with diagonals `{q′, Q′+36gp}`. The 84 misses are due to `|S|≪8√(hV)`, outside the theorem's regime |
| §5 small control | the inline script verbatim | `47119 12 0`, `47563 12 0`, as stated |
| §5 control, independent of the size bound `b≤10` | an exhaustive divisor test of `(gq+1)/3` for `CV≡−1 (12g)`, all `b<600` | no hit at either diagonal |

**Not replayed:** the asymptotic content of §2 (the sieve constant, the GRH sum and DGMS at scale, which cannot be
tested at feasible sizes); any part of §§3–4 numerically; §5's "≫H/(φ(D)log²H) labels"; upstream EISEN, BYPASS or TILT
geometry; priority.

## 2. Line-by-line findings

### §1 (all correct)
* `g≡−1 (R)` and `q≡1 (2R)`, so `R|gq+1`. Also `2g≡1 (C)`, using `−3R−1≡−R (2R+1)`, so C is a unit mod `4Rg`. ✓
* `Rr=4RCb−R=g+C` and `Cs=(2R+1)(16R²b−6R+1)=4Rg+1` ✓, checked by hand.
* The derivation `RU≡−C(gq+1)` (multiply `RU` by `CV≡−1` and use `RUV=gq+1`) gives `≡−g−C=−Rr`, so `4g|U+r`.
  Likewise `C(V+s)≡0` gives `4Rg|V+s`. ✓
* The tails: `K(R,b)=4Rb−1` and `K((R+1)/2,1)=C`. The X and Y formulas and the two-determinant identity hold, by hand
  and numerically. ✓
* The opposite diagonal is `(1+4R²p(gq+1))/q=Q+4R²gp`, and the wrap index is `j=R²g` in BYPASS §7's `XY=4R²+4jq`. ✓
* The widths `RV` and `R²U` are odd (F2 screen). ✓
* Necessity "for the template" holds, and it is in fact vacuous as a constraint (F5).

### §2 (correct; checked inequality by inequality)
* **Pigeonhole.** N is coprime to 2R, so the n primes fall into `2φ(4R)` (side, class) cells, and `s₀≤n/(2φ(4R))`
  because `n^δ≫(log n)^A`. ✓
* **Sizes.**
  * `H≤s₀²/10⁶h≤Y/10⁶`.
  * `H≥n^{1−o(1)}` in both branches of `s₀`.
  * `log Y≤H^{1/4−2η}`: in the `n^{1−δ}` branch this needs `(2+ε)(1−δ)(1−8η)>2`, given by the choice of δ and small η;
    the other branch is immediate.
  * `D=4Rg≪R⁴(log n)^A≤(log H)^{5A}`. ✓
* **Supply (6).**
  * `g≡4b+2≡2 (R+1)` at `b=(R+1)j`, so no odd prime of D divides `C+1=2(R+1)`. Hence the class `V≡−C⁻¹ (D)` is never
    `1` mod an odd prime of D. This is exactly why b is restricted; for general b a fixed small odd index-ℓ subgroup
    would be forced.
  * Linear sieve: the sieving range is `H^θ`, `θ=1/4−η`, and the level is `H^{1/2−η}`, so `s=(1/2−η)/(1/4−η)>2` and
    `f(s)>0`.
  * BV: the moduli `Dd≤H^{1/2−η}(log H)^{5A}` are within BV's range and distinct for distinct d.
  * The densities are `1/(ℓ−1)` off `2D` and `0` on D; the Mertens product is `≫1/log H`. ✓
* **(7).**
  * The diagonal sum is `O(s₀H)`.
  * For `a≠a′` odd primes, `V↦(aa′/V)` is a nonprincipal character of conductor dividing `4aa′≤4Y²`. Under GRH the prime
    sum is `O(√H log²(HY))`.
  * Hence at most `4H/s₀+O(√H log²(HY))≤O(H^{1/2})+O(H^{1−4η})` primes fail the first test. This is `o(H/(φ(D)log²H))`
    since `s₀≫√H`.
  * `T_i`: each nonzero difference is `≤Y^i` and has `≤i log Y/log H` prime factors in the dyad. The failure counts are
    `≪hH·log Y/(log H·H^{1/4−3η/2})≤H^{1−η/2}`, which is negligible. ✓
* **DGMS.** Thm 1.5, as I checked in the arXiv text (math/0612045), says `|Σ(A)|≥|stab|+|A∖stab|²/64`. Including the
  empty sum is harmless: `Σ(A∪{0})`, and `0∈P`.
  * Then `|E∖P|≤8√(2hH)≤8√2·s₀/1000≈0.011s₀<s₀/50`. ✓
  * Fibre argument: a full fibre over 1 forces `(1,1)∈P`, hence `P=G`. So `P₀` is proper and lies in a subgroup of
    prime index `t|V−1`. Here `t=2` or `t≥H^θ` by the roughness of `V−1`. ✓
  * `t=2`: at least about `0.98s₀` members of S share a Legendre symbol, so `|Σ(a/V)|≥0.96s₀>s₀/2`. ✓
  * `t≥H^θ`: the `≥0.4s₀²` distinct products `aa′` lie in one coset `u²K` with `≤2H/t` residues. Cauchy gives
    `T₂≥0.04s₀⁴t/H−s₀²/2`, which exceeds `(s₀⁴/H)H^{1/4−3η/2}` since `t≥H^{1/4−η}` and `s₀⁴/H≍hs₀²`. ✓
* **Bookkeeping.**
  * `|T|≡0 (h)` gives `∏T≡1 (4R)`, so `q′≡C (4R)`. Only `q′|N` and `q′≡C (4R)` are needed for §1, and `Q′≡C` is
    automatic since `C²≡1 (4R)`.
  * V is far larger than g, so `g` and `q₀` are units mod V. The V-moving step and the "skip" alternative are both
    sound; the moved primes are good V's, outside S and `≤2H≤Y`.
  * At most `s₀+φ(4R)` distinct prime allocations change. ✓ (replayed, §1 table)
* **Multiplicity.** Groups by (direction, residue) number at most `2φ(4R)`. The near-central binomial loss is
  `≤m^{φ(4R)}(m+1)`, a total of `exp(O(R²log n))=2^{o(n)}` with `R≤(log n)^A`. Distinct exponent vectors give distinct
  diagonals. The fibre count is `∑_{i≤s₀+φ}2^i C(n,i)=2^{O(n^{1−δ}log n)}`. ✓
* **Example.** `log N≤2log p` gives at most `(log p)^{2/3+ε}/2` prime factors above `Y=exp(4(log p)^{1/3−ε})`. Also
  `(1/3−ε)(2+ε)<2/3+ε`, and `(log log p)^A≤(log n)^{A+1}`. ✓

### §3 (correct on reading)
* **Disjointness.** `g<√Z<ℓ` fixes g from `q mod ℓ`, and `k≤K₀<4Rg` fixes k from `Ckℓ≡−1 (4Rg)`. So, conditionally,
  W is a sum of independent Bernoullis over ℓ. ✓
* **(9).** The lower bound comes from `∑1/g` in one class mod `4RCk`, which is `≪Z^{.05}`. The upper bound uses
  `g/φ(g)=∑μ²(d)/φ(d)`.
* **The BV discrepancy.** It is absorbed via Cauchy–Schwarz with `∑w²/φ≪t⁵` and `E≪1/φ`. Pairs with large lcm contribute
  `≤K₀²Z^{−.05}`.
* **Harmonic-mass inequality.** `∑_{k≤K}1/k≤∏(1−1/ℓ)^{−1}∑_{k≤K,(k,P)=1}1/k` ✓. In version 1,
  `∑_{ℓ|q,ℓ>log H}1/ℓ≤ω(q)/log H=o(1)`.
* **Moments.** `E(W−μ)^{2j}≤(C₀jM₀)^j`, and Markov at `j=c₁M₀` gives `exp(−cM₀)`.
* **CRT-to-integers rounding.** The moduli and the coefficient sums are `exp(O(tM₀))=exp(O(α³log H))`, which is
  `≤H^{1/2}` for small α. This holds in both versions, since `tM₀≍t³/log t≍α³log H` in version 1.
* **Distinct g.** `μ_g≪K₀/φ(4Rg)≤e^{−.03t}` (Brun–Titchmarsh at modulus `≤Z^{.1}`). The pair-collection bound
  `(∑μ_g²)^{j′}` is sound, using distinct large primes and nonnegativity. ✓

### §4 (correct on reading)
* For each q there are `O_R(X/q)` primes p, since `q≤O_R(X)`. Dyadic summation absorbs the `log X`.
* **Rankin.** A divisor in `[X^{1/4},X^{1/4}(log X)²]` exists by multiplying the occurrences one at a time.
  `∑h^{−3/4}≤exp(O(√log X))`, which gives `X^{15/16+o(1)}`. ✓
* **The zero-sum transfer.** It leaves `<φ(4R)` small occurrences, so `φ(q′)/q′≫_R1` and `q′≥X^{1/4}`. ✓

### §5
* `E(6,4)=K(y,(R+1)/2)=2(R+1)y−1` ✓.
* The Type I identity: `d₁d₂=(pS)²`, `p≡4S (k)`, `d₁≡16S²L≡−4S²≡−pS`, `d₂≡S²·(−4)≡−pS`. The algebra
  `k/(pS)=1/x+1/y` holds. ✓
* The size bounds `U>3g`, `V>2Rg`, `q>6R²g` and `b≤10` at R=3 are verified by hand. The control is exact (§1 table).

## 3. Required fixes (by location)

* **F1 (§0 Triage).** "NULL for uniform selection; positive scoped descent and lower tail" is not an AGENTS §3 class.
  Write `Triage: NULL`. Optionally propose one FRONTIER line (§6/§7, merged with the BYPASS unbroken-pair line):
  "factor-rich (5) unbroken symmetric odd pairs R≥5 drop to three (rel. GRH); a.a. lower tail §§3–4; selection at a
  minimum open."
* **F2 (§0 Result and Label).** GRH is invisible in the Result sentence. Insert "(§2 rel. Dirichlet GRH, Lean-checked
  but unrefereed per LIT_SCOUT §2; §§3–4 unconditional)" into Result. Clarify that GRH is used **only** for the
  index-two/Legendre test in (7). Optional, not checked: in the branch `s₀=√Y` (`Y≍H`), Heath-Brown's quadratic large
  sieve may make (7) unconditional. Say this or leave it out, but do not imply it.
* **F3 (§2, "In particular at the unrestricted odd minimum R≥5 such a pair is impossible").** Read in isolation, this
  overstates. Write instead: "Hence, for prime `p≡1 (4)` with (5), no global odd minimum of winding `R≥5` is a symmetric
  unbroken pair."
* **F4 (§0 Label and §5).** §5 cites TILT §1 (`E(6,4)`) and STATUS's ★ notation, but TILT is missing from the Label.
  Either add "§5 rel. TILT §1" or mark §5 as Assessment apart from its EVIDENCE control.
* **F5 (§1, "The test is also necessary for the following displayed template").** The template is an identity: for
  **every** positive `(b,x,y)` the lists (3) have `K(L)=K(M)=(RUV−1)/g≡C (4R)` (`RUV≡Rrs≡Cs≡1 (g)`). State this. (2) is
  then exactly "q lies in this three-parameter family". This clarifies both the necessity remark and the §3 incidence
  model.
* **F6 (replayability).** No script was committed. Commit a ≤50-line checker of (4) and the completion, e.g. adapting
  the appendix, or say "hand-proved identities, no replay artifact". The inline §5 control is fine as is.

Minor, optional:
* In §2, "the number failing the first test is ≪ H/s₀+H^(1−4η)": the second term is really `√H·log²(HY)`. Show the one
  step `log²(HY)≤4H^{1/2−4η}`.
* State `p` prime large in (5).

## 4. Debate: is the headline worth having?

The positive content is real but narrow, and the note's own scoping is honest.
1. Hypothesis (5) means `≥(log Y)^{2+ε}` distinct prime factors below Y. A typical N has only `≍log log Y` of them, so
   the set of p meeting (5) is extremely sparse. Nothing says a global minimum has such an N. §2 is therefore a
   conditional descent at atypical inputs, not a step toward ES at all p.
2. §§3–4 are almost-all statements for a fixed R about one specific shape. ES is already known to hold for almost all p
   with far better exceptional sets, so these add nothing to ES counts. The note says so.
3. What is new and sound is the mechanism. A **large auxiliary prime** V of rough `V−1` turns the subset-product problem
   from the tiny group mod 4R (where BYPASS §§9–10 obstructions live) into a large cyclic group. There, DGMS and
   pair-collision counting leave only the index-two (character) obstruction, which GRH kills.

   This also shows exactly where a pointwise attack at a minimum must fail. It needs `≫√V` usable prime factors in
   one class, and no supply of factors is known. §5 states this.

No falsifier screen fails:
* F1: no inputs exist at odd squares.
* F2: the widths are odd and no numerator eight is claimed.
* F3: the descent goes to three, not to one.
* F4: no restriction to ★ or symmetric-one is claimed.

## Appendix: replay code (scratch `/tmp/rwrap.UAR2wb`)

The §1 converse divisor-search script (`s1.py`) is omitted. It enumerates `q|N` and, for each q and b, all divisors V of
`(gq+1)/R`, then applies the same checks.

```python
# eng.py
import random, math
def mul(X,Y):
    return [[X[0][0]*Y[0][0]+X[0][1]*Y[1][0], X[0][0]*Y[0][1]+X[0][1]*Y[1][1]],
            [X[1][0]*Y[0][0]+X[1][1]*Y[1][0], X[1][0]*Y[0][1]+X[1][1]*Y[1][1]]]
def Apow(m): return [[1,0],[2*m,1]]
def Bpow(m): return [[1,-2*m],[0,1]]
def word(lst):
    W=[[1,0],[0,1]]
    for i,m in enumerate(lst):
        assert m>=1
        W=mul(W, Apow(m) if i%2==0 else Bpow(m))
    return W
J=[[0,1],[1,0]]
def is_pair(F,G,p):
    D=[[p,0],[0,1]]
    lhs=mul(D,word(F)); rhs=mul(mul(mul(J,word(G)),J),D)
    if lhs==rhs: return 1
    if lhs==[[-x for x in r] for r in rhs]: return -1
    return 0
def K(lst):  # negative continuant of doubled powers
    a,b=1,0
    for m in lst: a,b=2*m*a-b,a
    return a
def build(L,M,p):
    q=K(L); assert K(M)==q
    X=K(L[1:]); Y=K(M[1:]); Xp=K(L[:-1]); Yp=K(M[:-1])
    assert (p*Y+Xp)%(2*q)==0 and (p*X+Yp)%(2*q)==0
    a=(p*Y+Xp)//(2*q); c=(p*X+Yp)//(2*q); assert a>0 and c>0
    return list(L)+[a], (list(M)+[c])[::-1], X, Y
# isprime: deterministic-base Miller–Rabin; factor: trial division to 1000 + Pollard rho

# s1b.py — generative §1 check
for it in range(200000):
    R=random.choice([3,5,7,9,11,13,15,21]); C=2*R+1
    b=random.randrange(1,60); g=4*R*C*b-3*R-1
    d=4*R*R*b-(3*R-1)//2; r=4*C*b-1; s=4*d-1
    x=random.randrange(1,50); y=random.randrange(1,50)
    U=4*g*x-r; V=4*R*g*y-s
    L=[x,R,b,C,R*R*y-(R-1)//2,1]; M=[y,(R+1)//2,1,d,x,R]
    assert K(L[1:])==2*R*V and K(M[1:])==2*R*R*U
    assert U*K(L[1:])-2*g*K(L)==2 and V*K(M[1:])-2*R*g*K(M)==2*R
    assert K(L[:4])==U and K(M[:4])==V and K(L[1:4])==2*g and K(M[1:4])==2*R*g
    q=(R*U*V-1)//g; assert (R*U*V-1)%g==0 and K(L)==K(M)==q and q%(4*R)==C
    # for the first 3000: prime p=1 (4) in class -(4R^2)^{-1} mod q with Q=C (4R);
    # build(L,M,p) -> is_pair==1, len 7+7, diagonals {q, Q+4R^2 g p}

# s2b.py — §2 bookkeeping, R=3, b=4j (j=1..3)
# p: CRT so that 70 random primes in [5,700) divide N=1+36p, p=1 (4), p prime (167 digits)
# q = one listed prime =7 (12); S = Q-side listed primes of one class c mod 12, h=ord(c)
# V: first 4 primes in V=-7^{-1} (12g), V∤q, V∉S; DP over subsets of S on (|T| mod h, prod mod V)
# target -(gq)^{-1} mod V; q'=q*prod(T); check q'=7 (12), 3V | gq'+1; build lists; is_pair; diagonals
```
