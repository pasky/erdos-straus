# Hostile cross-lab review: z131 PRIMITIVE at `a6531d9fb` (Opus)

Object: `notes/z131/PRIMITIVE.md` at `a6531d9fb`, the only file the commit adds (63 lines). The commit has no scripts or data
(`git show --stat a6531d9fb`). Dependency read: `notes/z129/CHARGE.md` §§1, 3 at the same commit.
Reviewer: Claude Opus (author lab: GPT/Astra). Scratch replays ran in `mktemp -d`, under `ulimit -v 2 GB`, one process, each
under 60 s. They are not committed (see §4).

**Verdict: ACCEPT-WITH-FIXES.** The Lemma of §1 is correct, and so is the deterministic algebra of "Use". The required fixes
concern scope and wording. The note's Result line reads as if the covering happens at actual levels n. It does not: it
holds only in a random CRT-digit model, or equivalently outside an exceptional set of digit vectors. The note also does not
quantify how short "short" is. **Triage NULL is agreed; STATUS delta none is agreed.** No ES claim is made and none follows.
No CLAIMED proof, no major flaw.

## 1. The Lemma, checked line by line

All steps were re-derived by hand.

* **Discarding the primes of M.** `M≤T=e^Z` and the primes exceed `Z²⁰`, so at most `Z/(20 log Z)` of them divide M. That
  leaves at least `10⁴Z−o(Z) ≥ 2m` primes, with `m=⌈4000Z⌉`. ✓
* **The code.** Each Hamming ball of radius `<m/4` has size
  `Σ_{j<m/4} C(m,j) ≤ 3^{m/4} Σ C(m,j)3^{−j} = 3^{m/4}(4/3)^m`. ✓ The constant is
  `4000(log2−log(4/3)−log3/4) = 523.25 > 500` (recomputed). Hence greedy deletion gives `|𝒜| ≥ e^{523Z} ≥ T^{500}`. ✓
* **The measure of `E_a`.** Write `s=at mod a`. The good j are a set of residues mod a, and since `(M,a)=1` the map
  `j↦Mj+e` is a bijection mod a, so φ(a) of them are good. Each contributes λ/a, which gives `λφ(a)/a`. Then
  `φ(a)/a ≥ 1−m/Z²⁰ ≥ 1/2`. ✓ *Replayed exactly with rationals* (`lem.py`): 300 random `(a,M,e,J)` with a a product of
  1–3 primes from 5..23, M ∈ {1,2,3,4,6,8,9}, `λ ∈ [1/400,1/50]`. The measure equals `λφ(a)/a` in all cases.
* **The Möbius expansion.** For `d|a`, `(d,M)=1` makes `d|Mj+e` a single class `j_d mod d`. Summing over `j=j_d+dl`
  gives exactly the circle test `(a/d)t ∈ (J+j_d)/d mod 1`, of measure λ/d. ✓
* **The overlap bound.** Condition on `Bt mod 1=y ∈ Y`, where `|Y|=λ/f`. Then `t=(y+k)/B`, and `At` runs over a uniform
  grid of spacing `(A,B)/B`. An arc of length ℓ catches a fraction `ℓ ± (A,B)/B` of the grid. Integrating over y gives an
  error of at most `(λ/f)(A,B)/B = λ(A,B)/b ≤ λ(a,b)/b`. The note's factor 2 is slack. ✓
* **The covariance.** There are at most `4^m` pairs `(d,f)`. By the code distance, `b/(a,b)` contains at least m/4 primes
  each `>Z²⁰`, so `(a,b)/b ≤ Z^{−5m}`. ✓ *Replayed* on the same 300 pairs: the worst ratio of the true |cov| to the stated
  bound is 0.117, with no violations.
* **The second moment.**
  `P(N=0) ≤ 1/EN + |𝒜|²·2λ4^mZ^{−5m}/(|𝒜|λ/2)² ≤ 2T^{−490} + 8T^{10}e^{−m(5logZ−log4)} ≤ T^{−400}`. ✓ The aside that
  discarding nonprimitive j would only reach `O(m/Z²⁰)` is correct and well motivated.
* **The number of components.** It is `Σ_{a∈𝒜} φ(a) ≤ |𝒜|·D ≤ 2^m D ≤ D²`. ✓
* **The fixed-x miss.** Grid points of spacing `1/r_i` in a union of C arcs of total measure μ number at most
  `μr_i + C`. The miss probability is therefore at most `(μr_i+C)/(r_i−1) ≈ T^{−400} + D²e^{−Z(logZ)³}`, which is below
  `T^{−200}` since `log D ≤ (10⁴Z+1)(20logZ+log2) ≤ 2.2·10⁵ Z logZ`. ✓
* **The grid and the union bound.** The x-mesh is `λ/(10D)` and a perturbation moves `a(x+U_i)` by at most λ/20. Every I
  of length `≥T^{−8}=T²λ` contains some `(hλ,(h+1)λ)` with margin λ. ✓ The total is
  `O(Dλ^{−2})·T^{−200K} = exp(O(Z logZ) − 2·10⁷ Z logZ) ≤ T^{−300}`. ✓ Changing x by an integer changes j by a multiple of
  a, which preserves `(Mj+e,a)`. ✓

**Lemma: PROVED, agreed.** It is uniform in x on the good event, which is what makes the dependence of x on n harmless in
"Use". It uses only the K single switches. It needs neither distinct r_i nor any relation between D and the r_i.

## 2. "Use", checked line by line

* **The switch formula (2).** With `z'≡−z_i (r_i)` and `z'≡z (n/r_i)` we get `z'−z = (n/r_i)·[−2z_i(n/r_i)^{−1}]_{r_i}`.
  Multiplying by `M^{−1}/n` gives (2). It is a unit fraction, since z_i, 2 and M are units mod r_i. In the model, with
  `n/r_i mod r_i` uniform on units, U_i is exactly uniform on the nonzero fractions. ✓
* **The congruences.** `c ≡ Ma·M^{−1}z^{(i)} ≡ az^{(i)} (n)`, so `c² ≡ −4pga² (n)`. Also `c≡−en≡v (M)`, and
  `c ≡ −(Mj+e)n (a)`, so `(c,a)=1` because `(n,a)=1`; that holds since `a|D|F` and `n≡−1` mod every prime of F. ✓
* **The interval.** `c = Mn(a(x+U_i)−j−e/M)`, so `c∈I₀` iff `a(x+U_i)−j ∈ e/M+I₀/(Mn)`. ✓ This interval lies in `[0,2]`
  because `b<n`; the note does not say so. The union over e costs M ≤ T. ✓
* **The lift.** Write `4Gu² = 4(Gd)dc² = 4F dc² ≡ dc² ≡ −4pga²d = −4pF ≡ −p (n)`. This gives integrality of k and of V,
  and `p+k = 4F(p+dc²)/n`, so `x_k=FV`. ✓ Since `p≡1 (8)` and `n≡3 (4)`, we get `k≡3 (4)`. ✓ If a prime divides both c and
  V, it divides p, which is impossible for `c<p`. ✓
* **The lock data.** `R = Gu² = g(adc)²`, so `U=adc` and
  `(U, x/g) = (adc, a²dV) = ad·(c,aV) = ad`, using `(c,a)=(c,V)=1`. Hence `W=c`. The displayed lift has
  `d_lift=(dc,dV)=d`, credit `ga²d=F` and debt c. ✓
* **CHARGE (2).** In fact `R ≤ F²c² ≤ p^{.15+o(1)}`; the note's `p^{.2}` is conservative. Both left sides are at most
  `p^{.7}`, against `k ≥ p^{.95−o(1)}`. `W=c>1` since `I₀⊂(1,b)`. ✓
* **The conclusion.** "c is the unrestricted minimum, and the displayed (not reduced) lift pays b" is correct. By CHARGE
  §3 every minimizer has credit divisible by `gad = F/a`, and the reduced minimizer `G=g, u=adc` has credit exactly
  `gad`. That need not be divisible by b. The note's "not necessarily reduced" is therefore essential, and correct.

**Independent brute-force replay** (`use.py`, sympy). 12 random toy instances with p prime in the Mordell classes,
`p∈(10²¹,10²²)`, `g∈{1,2,3,5,6,7,10}`, `a∈{3,5,7,11,15}`, `d∈{1..4}`, `F=ga²d` and `s≤3`. In each, c was taken as a root
of `c²≡−4pga² (n)` with `1<c<b` and `(c,a)=1` (any such c, not one supplied by the Lemma). Everything was enumerated: both
types T∈{1,p}, every G|x, every d'|x/G and every h≤c.

* In **12/12** cases the exact minimum debt equals c. This holds even though CHARGE (2) held in only 1 of the 12; (2) is
  sufficient, not necessary.
* The minimizers found were exactly `G=g` (credit gad, with F∤credit in 12/12) and `G=ga²` (credit F).
* **Negative control** (`neg.py`): 6 cases with `(c,a)>1`. In all 6 the minimum debt is strictly below c (for example
  20→4, 1155→165). The primitivity requirement is therefore genuinely needed for "debt = c ∈ I₀".

## 3. Critique and required fixes

**R1 (required, §0 Result and Label; "Use").** The Result line, "...covers short intervals...", reads as a deterministic
statement about levels n. The Lemma is probabilistic. In "Use", the only link to an actual n is "a complete CRT model with
independent uniform unit digits", and that model is never defined. No actual n is shown to have good shifts. Restate it
in the following form, which makes it a provable counting statement:

> For fixed `p, g, M, (r_i), z_i`, the digit vectors `(n/r_i mod r_i)_i ∈ ∏(ℤ/r_i)^×` for which (1) fails for some
> `x, I, e` have proportion `≤ M T^{−300} ≤ T^{−299}`. Every n with r_i ∥ n whose digit vector avoids this set, and which
> satisfies the other hypotheses, has the conclusion of "Use".

Label the deterministic implication PROVED (rel. CHARGE §3). Say explicitly that the equidistribution of actual digits
(n varying under the constraints `n=4bs−1`, `D²|bs`, `−4pg` a square mod n) is **not** addressed.

**R2 (required, "Use" hypotheses).** "Use" never restates the Lemma's hypotheses on the r_i: `K≥10⁵ log Z`,
`r_i≥exp(Z(logZ)³)`, Z large, `M≤T`. It also never restates that D is the Lemma's D. Add them. Consequently,
`n ≥ ∏r_i ≥ T^{10⁵(log Z)⁴}`.

**R3 (required, scope of "short").** Quantify. `|I₀| ≥ MnT^{−8}` with `I₀⊂(1,b)` forces `sM ≲ T⁸/4`. Since
`Z ≲ log n/(10⁵(log Z)⁴)`, the admissible I₀ have relative length `≈4sM·T^{−8} = n^{−O(1/(log log n)⁴)}`, that is,
absolute length `n^{1−o(1)}`. That is a fine-location statement at relative precision `e^{−8Z}`. It is not a short interval
in the power-saving sense. Say so in §0 Scope.

**R4 (minor, F1 screen).** The screen mentions "the required negative unit bit in its intended use", which appears
nowhere in the note. "Use" produces only a lock, a lower bound on the debt at one x, so nothing is falsifiable at an odd
square. Reword it accordingly.

**R5 (minor, wording).**
* "If F,c≤p^{.05+o(1)}": c<b≤F, so the condition on F alone suffices.
* State the credit of every minimizer, which is a multiple of `gad=F/a`, F being attained by the displayed lift. This
  makes clear why the displayed lift, not the reduced one, is the payer.
* Notation clashes with CHARGE: T (exp Z vs T∈{1,p}), D (the prime product vs `(U,x/g)`), d.
* State `b<n` for `I⊂[0,2]`.

## 4. Coverage

**Checked:**
* The whole of §1, line by line, including every constant.
* "Use", line by line, including the identities, the gcds, the interval translation, CHARGE §3 (2) and the minimizer
  structure.
* Exact rational replays of the E_a measure and the covariance bound: 300 trials.
* Brute-force exact minimum debt over all lifts of both types: 12 primitive cases, plus 6 nonprimitive controls.

Scripts (`lem.py`, `use.py`, `neg.py`) were scratch only and are reconstructible from the descriptions above.

**Not checked:**
* Any asymptotic-scale instance. The Lemma's constants (`T^{500}`, `r_i ≥ e^{Z(logZ)³}`) admit no toy.
* Whether any actual n meets the hypotheses, or whether its digits equidistribute (the gap behind R1).
* The intended downstream descent use (out of scope by instruction).
* CHARGE §3 beyond its re-derivation as used here (it is separately reviewed; the brute force above independently confirms
  its conclusion on the toys).
* Priority or novelty.

**Triage: NULL (method/spacing input). STATUS delta: none.**
