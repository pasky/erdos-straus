# Hostile cross-lab review C of `notes/z131/FREE.md` at `50dee0bee`

Reviewer: Claude Opus (side agent z131-rfreec). Author: Astra. What I read: `git show 50dee0bee:notes/z131/FREE.md` and
`git diff 99b41bc0e..50dee0bee`. The diff touches only `notes/z131/FREE.md`: the §0 Result sentence, the new §6 and the
Limit paragraph. There are no scripts or data in the diff. No earlier FREE review exists under `data/z131/xreview/` at
`50dee0bee`, so I also checked §1–§5 line by line, though in less depth than §6.

**Verdict: ACCEPT-WITH-FIXES.** The fixes are about presentation and scope. I found no mathematical error.
**Triage:** BARRIER-SCOPED (cofactor recycling / projective reuse of the dual form). **STATUS delta:** none. This is not
a CLAIMED proof, and nothing in it bears on ES directly.

## 1. §6, checked line by line

Throughout, x=(p+k)/4, x=Gdv, u=dh, C=Gd, and k | p+4Gu² (II) or k | 1+4Gu² (I).

* **t=4Cλ−1.** We have 4C | 4x and k=4x−p, so k≡−p mod 4C. Also tk=p+4Gd²h²≡p mod 4C, which gives p(t+1)≡0 and hence
  t≡−1 mod 4C, using (p,4C)=1 since C | x<p. ✔ The congruence is needed mod **4C**. §1 part 4 states it only mod 4c,
  so the pointer "same credit congruence as in §1" is slightly off (fix F2).
* **r is an integer.** 4Gλ²·tk = 4pGλ² + (4Cλ)²h², and this is ≡ 4pGλ²+h² mod t. ✔ The Type I analogue is pt+1=4Cλ,
  which gives t | 4Gλ²+h². ✔
* **(6).** Multiply out: 4Gλ²kt = (tr−h²)+(t+1)²h² = t(r+(t+2)h²). ✔ Then k<p gives (t+3)h²<(t−1)r, so h²<r, using t≥3. ✔
* **Determinants.** det B=nq−c²=4pg, det B′=4pGλ² (II) and 4Gλ² (I).
  * **Type I.** p∤G (G | x<p/2) and p∤g, so the p-adic valuations of the two determinants have opposite parity. This
    excludes Type I at **any** height, any h and any M. ✔ It is a square-class obstruction tied to the chosen Type I
    matrix convention (fix F3).
  * **Type II.** G/g=(δ det M/λ)². Since g is squarefree, G=gz², and y=δ|det M|=zλ ∈ ℤ_{>0}. Then δ≥1/|det M|≥1/(2J²).
    Also z | C=gz²d, so y | 4Cλ=t+1, hence (t,y)=1. ✔
* **Case b₀d₀≠0.** The (1,2) entry of MᵗBM is naua+c(ad₀+b₀u₀)+qb₀d₀. Its absolute value is at least q−(n+2c)J². We have
  q=P/n≥4p/(8XL)=p^{.95−o(1)}, so after scaling it is at least p^{.95−1/30−o(1)}≫c>h. ✔ The margin is huge: this case
  only needs h<p^{.9}, not h<c (remark R1).
* **Case b₀=0.** t=δna² and δ=y/|ad₀|, so t|d₀|=y|a|n. ✔ From (t,y)=1 we get t | an, hence (t,n)≥t/|a|≥t/J. ✔ Now
  t=4c·j−1 with j=(C/c)λ, because c | C. §1 part 4 gives (t,n)≤jp^ε for **all** j: the w | n clause of §5 covers
  unbounded j, which matters here because λ is unbounded. This contradicts (t,n)≥3cj/J once c/J≫p^ε. That holds, since
  c≥Y=p^{.05−o(1)} and J≤p^{1/60}. ✔
* **Case d₀=0.**
  * The entries are t=δQ(a,b₀), h=δ|u₀||na+cb₀| and r=δnu₀². With δ=y/|u₀b₀|, the reduced A/B₀ and w, m, e, D as
    defined: h=y|D|/e and r=yn|u₀|/|b₀|≤ymJ/e, using |b₀|≥B₀=we. ✔
  * (m,e)=1 and (A,e)=1, so (D,e)=1, and integrality of h gives e | y. ✔
  * h²<r gives D²<mJe/y≤mJ, and m≤n<8XL. ✔ D≠0 because h>0.
  * m | n | P and D≡ce mod m give m | D²+4pge². ✔ That number is nonzero and below p^{1+o(1)}, so it has p^{o(1)}
    divisors m.
  * For each (g,e,D,m), A lies in one class mod e with |A|≤J, so there are at most 2J/e+1 values of A. Each tuple fixes
    c=(D−mA)/e. ✔
  * Total: p^{o(1)}·√(XJ)·J·log J = X^{1/2}J^{3/2}p^{o(1)} = X·(J³/X)^{1/2}p^{o(1)} = Xp^{−3ε/2+o(1)}. ✔ This is
    o(X exp(−L^.60)). The count is uniform over levels, lifts and realizations, because m is reached through divisors of
    D²+4pge² and not through n.
* **The case split is complete.** b₀=d₀=0 would make M singular. Swapping the axes of B or B′, or flipping the sign of h,
  costs height 1, so those orientations are covered. Rational M are absorbed into δ. ✔
* **Sharp exponent.** 1/60 = (1/3)·0.05, i.e. J<X^{1/3}. It comes only from the crude d₀=0 count. The b₀=0 case would
  allow J up to p^{.05−ε} and the generic case up to about p^{.45}. So 1/60 is a **method threshold**, not a proven
  barrier. The note does not claim it is sharp, and its Limit paragraph lists larger transformations as open. ✔ The
  constraint t=δQ(a,b₀) is not used at all, so there may be slack there.

**Both routes ("both axes").** The b₀=0 route reduces to §1 part 4 and costs nothing new. The d₀=0 route is the only new
deletion. Both are correct.

## 2. §1–§5, spot-checked line by line

* **§2 lock.**
  * (3) follows from multiplying by v and 4x≡p mod k. ✔
  * The I/II dichotomy is fine: in II the positivity of v+dh² gives v≥m/2 or dh²≥m/2. ✔
  * In the large-v case, I is excluded by size and II is forced to equality. In the large-d case, multiplying by 4Gv²
    gives I: 4B²Gv²+A²h² (excluded by size) and II: 4BGv²−Ah² (forced to equality). ✔
  * Exponent table: m³ exceeds p^{2.40}, p^{2.40+4θ} and p^{2.60} in the three regimes, with strict margin 3ε. ✔
  * When the equalities are fed back, the leftover multipliers dh², 1 and h² are units. This holds because (x,k)=(x,p)=1,
    and h is coprime to k by the congruence and k<p. ✔
* **§3.**
  * Odd c kills both II equalities when h=1, and the first one always. ✔
  * d₀ | x via the valuation bound max(a+z, 2a−z−b₀) ≥ ⌈(3a−b₀)/2⌉ ≥ ⌈3a/2⌉−b₀ = v_ℓ(c²)−v_ℓ(16gs₀) when positive. ✔
  * (4): 4Nx=pN+P. ✔ Since p∤d₀, d₀ | N+4g. ✔
  * j≤p^{.05−ε+o(1)} needs s₀=p^{o(1)}, which holds after the X·exp(−2L^.6) deletion. ✔
* **§4.**
  * gU=Fc divides hx in all three equality shapes, using that g is squarefree. ✔
  * 4Fc | h(N+1): write hx=Fcα and R=Fcβ. Then 4Fc(Nα−hβ)=hp(N+1) and (p,4Fc)=1. This holds even when F is even;
    the note's one-line justification glosses over the factor 4 (minor, F5). ✔
  * (5): 16F²c²=16gR≡−4gp mod N. ✔
  * Count: p^θ·p^{.05−θ−ε}=Xp^{−ε}. ✔
* **§5.**
  * w | 1+64pgj². ✔ Each w fixes c in one class. ✔
  * The w | n clause extends to all j. ✔
  * Part 3: t=K/k≡−1 mod 4c, b′ | n, a≤p^{.05−ε+o(1)}, so w>jp^{ε−o(1)}. This contradicts the ε/2 version. ✔

## 3. Independent replay (small, one process, <1 GB, <90 s, scratch made with `mktemp -d`)

* **Exhaustive identity check of §6.** I took every prime p≡1 mod 4 with 547≤p<4000, every level k≡3 mod 4 below p, every
  factorization x=Gdv and every h≤5 with (v,h)=1. Each such lift satisfying the Type I or Type II congruence was tested
  for t≡−1 mod 4C (resp. pt+1≡0 mod 4C), integrality of r, the two equalities of (6), h²<r (II), and tr−h²=4Gλ² (I).
  The lifts tested were 35,831 Type I and 36,244 Type II. **0 failures.**
* **Identity check of the d₀=0 case.** 20,000 random instances (n, c, q, a, u₀, b₀, δ∈ℚ₊) checked h=y|D|/e,
  r=yn|u₀|/|b₀|, (m,e)=(D,e)=1 and m | D²−c²e². **0 failures.**

**Not checked:**
* COSINE §1 and its GRH/Hughes inputs. The whole note is relative to them.
* The CHARGE §3 two-divisor criterion behind "exclusion of an ES completion at that x".
* Uniformity constants in the divisor bound.
* Any instance of the actual COSINE supply. That is impossible at feasible p: the note is asymptotic and has no onset.
* Whether 1/60 can be improved.

## 4. Required fixes (by location)

* **F1 (§0 Result, last sentence): scope.** The sentence must not read as "no third strict transfer exists". Proposed
  wording: "For almost all c, no lift paying c with h<c has matrix B′=δMᵗBM for an integral nonsingular M of height
  ≤p^{1/60−ε} and δ∈ℚ₊ (§6). For the Type I reading this is a p-adic square-class obstruction at any height. For Type II
  it is vacuous unless G∈g·□." Also define "projective change" there, or replace it with "rational equivalence up to
  positive scaling".
* **F2 (§6, first paragraph).** "λ is a positive integer by the same credit congruence as in §1" should be stated mod
  4C: k≡−p mod 4C, hence t≡−1 mod 4C. §1 part 4 states it only mod 4c.
* **F3 (§6 Proof, Type I sentence).** Add that the exclusion is purely from the square class of the determinant under
  this matrix convention. Then point to the Limit paragraph (another Type I reading remains open).
* **F4 (§6 Proof, b₀d₀≠0).** Replace "by (1)" with the explicit bound q≥4p/n≥p^{.95−o(1)}, so
  δ(q−(n+2c)J²)≥p^{.95−1/30−o(1)}>c. Optionally note that h<c is used only here and that h<p^{.9} would suffice.
* **F5 (§4, minor).** Justify 4Fc | h(N+1) by writing hx=Fcα and R=Fcβ, so that the case where F is even is covered.
* **F6 (§0 Review line).** Update the line once the reviews land. Also state there that 1/60 is the threshold of the
  d₀=0 count, not a barrier.

The deletions are negligible and the scope otherwise matches the proofs. The F1–F4 screens are adequate.
