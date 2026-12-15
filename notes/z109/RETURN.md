## §0

Result: Power-close two-pole ratio changes across bounded multiplicative gaps require balanced factors of the second binomial (impossible if both phases tend to 1); separately, the height ceiling can be deleted at fixed algebraic or moving small edge targets.  Label: CONDITIONAL on rational truncated Vojta (V) below; §9 Laurent obstruction elementary given (7), which needs (V); §10 square gap elementary without phase or height ceiling; examples elementary (one uses Dirichlet).
Scope: Rigidity, and hence weaker sufficient conditions for E(h,p), not existence at a prescribed prime. Only the first phase is needed for the factor theorem. §10 removes the height ceiling for fixed delay and nonlacunary returns at precision `p^{−j+o(j)}`, not for general positive rates.
Review: cross-model hostile, Claude Opus ACCEPT R1 (§§0–7 at `02301bb80`, `ba322727f:data/z109/xreview/REVIEW_RETURN_OPUS.md`), conditional on (V); §6 arithmetic and §5 odd-power checks replayed, no audit of (V) or its Lean specialization. R2 (§§8–10 at `74cf600dc`) ACCEPT at the stated scopes, `b81c28834:data/z109/xreview/REVIEW_RETURN_OPUS2.md`; clarifications applied.
Triage: BARRIER-SCOPED
STATUS delta: none

# RETURN — two independent scales and a mixed logarithmic derivative

## 1. R1: factor and return theorems

Use `notes/z108/GEOM.md` §§1–2,8. Fix `h=4 or 8`, prime `p≥5`, write `P_j=p^j`, and let `E(h,p)` mean a decomposition of `h/p` into three positive integer unit fractions. Rows are positive `u_i∈ℤ[1/p]`, `t_i=1/u_i`, `Σ t_i=h`, valuations `v_p(t_i)∈{0,j}` taking both values, with the shares of valuation j summing to valuation exactly j. Require two specified shares `t₁,t₂≥η>0` and `max u_i≤P_j^{1+o(1)}`. A two-pole row at large j necessarily has

    v=t₁/t₂=A/B,  (A,B)=1,  v≍1,  hAB | N₁=1+k₁p^j,
    k₁ | A+B,  p∤k₁AB(A+B),   u₃=N₁/h,   log k₁=o(j).          (1)

Indeed the sole integer u has `p^j | hu−1`, so gives the third share; see GEOM (3) for the factorization and its converse. At order `s>j` require the same sector with s replacing j, `t₁,t₂≥η` and `max u_i≤P_s^{1+o(1)}`. For a second two-pole row write `w=A'/B'`, `N₂=1+k₂p^s` as in (1), so `log k₂=o(s)`. Write `ht` for absolute logarithmic height, so `ht(v)=log max(A,B)`.

**Factor theorem (conditional on (V)).** Suppose `j→∞`, `j→1` in `ℤ̂`, `s/j` bounded, and the two-pole ratios satisfy `|v−w|≪p^{−δj}` for some fixed `δ>0`. No second phase is assumed. Along this sequence, for all sufficiently late pairs with `v≠w`:

* For a **bounded** positive integer D there are distinct coprime equal-degree polynomials `F,G∈ℤ[X]` with constant terms 1 such that

      FG | 1+k₂p^s X^D,                 w/v = F(1)/G(1).          (2)

  Conversely (2) with bounded D implies power contact for such rows. Thus some bounded odd prime `q|s` has `k₂` a qth power. In particular there are **no** late changes if `s→1` profinitely, or even if s eventually avoids each fixed odd prime divisor.
* `AB | gcd(N₁,N₂²)`. In particular `ht(v)=o(j)` off the **exact resonances**

      s=bj,     k₂=k₁^b,     b≥3 odd.                             (3)

  At resonance, on a subsequence with `ht(v)→∞`, (2) can be taken with `b|D` and `FG` prime to `1+k₁p^j X^{D/b}` in `ℚ[X]`.

The main point is the irrational limit of `s/j`, where the two exponential variables cannot be put on a single curve by paying a negligible coefficient height. §§3–4 give the two-axis argument. The bounded D assertion is qualitative, with no numerical bound from (V). It is not a classification of which balanced factors fit an ES row. In particular the `k₂|A'+B'` test still matters. For fixed additive delay compare `899619655:notes/z109/PAIR.md` §§1–5 (independent argument, not reviewed here or used in the proof).

**Return theorem (conditional on (V)).** In the nonlacunary criterion of GEOM §8 replace `j_{n+1}/j_n→1` by just `limsup j_{n+1}/j_n<∞`. This is still equivalent to E(h,p). More precisely, for *any* increasing sequence tending to 1 profinitely with successive share distances `≪p^{−δj_n}`, among successive two-pole pairs that change ratio, `j_{n+1}/j_n→∞` if there are infinitely many such changes.

Indeed an infinite subsequence of one-pole rows already gives E by the bounded integer reciprocal argument of GEOM §8. Otherwise successive ratios are power-close by `t₁,t₂≥η`. Any bounded-ratio subsequence of changes contradicts (2). In the bounded-gap criterion this forces a constant tail ratio. Then `k₁|A+B` is bounded, and `p^{j_n}≡p mod hAB` eventually, so (1) specializes. Conversely every E solution lifts along a sequence with `j_{n+1}/j_n→1` by GEOM §§2,8. In particular at `8/131,8/241` no chain with even bounded multiplicative gaps exists under (V). The conclusion on changes concerns **individual pairs**, not only chains, and excludes any fixed multiplicative enlargement of the block scales as a way to glue distinct ratios.

## 2. Small bases and one-axis covers

**Dependencies.** (V) is exactly GEOM §3 (4): on smooth projective geometrically integral varieties over ℚ with reduced SNC boundary D₀ and big H', outside a proper closed subset, for each rational `ε>0`,

    h_{K+D₀} ≤ N^{(1)}(D₀) + ε h_{H'} + O(1).

It is a hypothesis, not a deduction here from a formal verification or from Hu's upper bound. Use the standard height machine, resolution of varieties, maps and pairs in characteristic zero, generic smoothness, Stein factorization, Riemann–Roch on curves, and elementary function-field calculus in characteristic zero.

Pass to subsequences throughout the proof. Set `H=j log p`; call rational entries small when of height `o(H)`. Keep a finite tuple of small parameters and take a minimal irreducible locus of the tuples, axes and ratio supporting an infinite subsequence. Thus every proper closed subset contains only finitely many of the chosen terms. Dense rational points imply geometric integrality. Write W for a smooth projective resolution and B for a smooth projective model of the parameter image. Take K to be the relative algebraic closure of the parameter field in `L=ℚ(W)`, replacing B by its Stein base with function field K. Values of elements of K on the subsequence are rational and small by the polynomial root height bound. All maps and rational functions used at any one step are fixed; work on their common dense opens and resolve maps again as needed. Heights on W for ample bundles are `O(H)` by the rational inverse on an open (all original coordinates have this height), and `≫H` when W records an axis of that height. These rules also apply to projections onto subfields generated by the indicated coordinates.

Here and below, inequalities of divisors verified on **horizontal** primes (over the generic point of B) suffice for height inequalities up to `o(H)`. Indeed any vertical deficit is dominated by the pullback of a fixed effective divisor on B, by taking hypersurfaces containing its finitely many proper images with sufficient multiplicity. Such base heights are `o(H)`. Effective divisors give lower bounds away from their support. If an effective divisor of height `o(H)` supports all the poles of a function up to bounded multiples and vertical terms, the function has height `o(H)` by the two sections 1 and the function, even if the associated map has base points.

**One-axis rule.** Suppose a projection has function field M finite over `K(x)`, with K algebraically closed in M and x an axis `p^n`, `n≍j`. Then

    M=K(T),          x=αT^d,     α∈K*,      d≥1.                  (K)

In fact take reduced inverse image of `x=0,∞` as boundary and allow any additional boundary of truncated count `O(1)` used below. On a smooth model resolving the boundary the generic fibre over B has genus g and r geometric punctures with `2g−2+r≤0`. Otherwise the log canonical bundle has positive degree on the generic curve. For an ample bundle A a high fixed multiple of this log canonical bundle minus A has a section on that curve by Riemann–Roch. Extend as a rational section and clear vertical poles, obtaining a log canonical height `≫H` on the sequence, contrary to (V) since the count for the axis costs only p. This is the relative argument of GEOM §4. Now x has both a zero and a pole, so `g=0,r=2`, those points are unique and K-rational, and (K) follows. In particular **any** permitted additional boundary supplies no other horizontal point. At specialization `ht(T)=(n log p)/d+o(H)`, `ord_p T=n/d+o(j)`.

## 3. Separating the ratio from the axes

First pass to `s/j→λ∈[1,∞)`. Use these two alternatives:

* `λ=b/a` in lowest terms. Use the single axis `x=p^⌊j/a⌋`, with marks `N₁=1+c₁x^a`, `N₂=1+c₂x^b`, absorbing the discrepancies from `j,s` into the coefficients `c_i`. Both are small positive rationals, possibly nonintegral.
* λ irrational. Use `x=p^j`, `y=p^s`, with marks `N₁=1+k₁x`, `N₂=1+k₂y`.

The axes are algebraically independent over **any** such small base, even after adjoining further small rational coordinates. In the two-axis case a nontrivial polynomial identity would have terms of distinct limiting exponents `i+λl` in H, and a nonzero coefficient at specialization has real absolute value `exp(o(H))`. The unique highest term cannot cancel. The one-axis proof is the same. In particular no algebraic independence hypothesis about fixed real numbers is used.

Put `R=w/v`. Take the coefficients as small parameters and the axes and R as remaining coordinates on W. The only divisibility input for now is

    |ord_ℓ R| ≤ ord_ℓ z,          z=N₁N₂.                         (5)

We also use the same argument for one axis `x=p^s`, one mark `N₂=1+k₂ x`, `z=z₀N₂` with a positive small integer `z₀` among the parameters. In either version z is integral at the selected points. Use as D₀ the reduced inverse image of the axis boundaries and the **strict transforms** of `R=0,∞` on the blowup of `ℙ¹_z×ℙ¹_R` at `(0,0),(0,∞)`, resolving the boundary. The count is `O(1)`: away from fixed bad primes, including p, (5) puts a point with R reducing to zero in the chart `z/R` integral, missing the strict transform, and likewise at infinity. Properness and spreading out justify pullback through resolution, as in GEOM §9.

**Claim.** R is algebraic over the axes and K. If not, wedge the `dlog` of the axes with `dlog R` and a rational top form from B to obtain a nonzero canonical form Ω. Also resolve the map to the blowup at `(x=∞,R=1)` and call its pulled-back exceptional divisor E. Horizontally,

    div Ω + D₀ ≥ E.

A logarithmic wedge has at worst a simple pole. For an R zero or pole outside D₀ all axes are units and some mark `1+c x_i^m` vanishes. Replace `dlog x_i` in the wedge by `(1+c x_i^m)/(mc x_i^m) · dlog(1+c x_i^m)`; base differentials wedge to zero. This removes the pole. Over `(∞,1)` use `dlog R=((R−1)/R)dlog(R−1)` and the included x boundary. But `h_E≫H` by the real contact, using `1/x,R−1` as generators, contradicting (V). This proves the claim.

For **one axis**, (K) now applies with the full D₀. Every zero or pole of R on the generic curve except `T=0,∞` is over a mark: otherwise it meets the strict-transform boundary, impossible by the rule. Hence R is a scalar times a power of T times signed powers of irreducible factors of the marked polynomials in T. This description persists after specialization, allowing further factorization (use polynomial divisibilities after shrinking B).

## 4. Irrational slope: the mixed derivative

Here `L/K(x,y)` is finite. With a rational top differential from B wedged into `dlog x ∧ dlog y`, call the resulting canonical form Ω and set `J=div Ω+D₀`. Horizontally J is effective, since all axis zeros and poles are in D₀. After vertical correction it has height `o(H)` by (V), using arbitrary ε on our dense sequence. Extend the K-derivations `δ_x=x∂_x, δ_y=y∂_y` uniquely to L; they commute. Put

    g=δ_x R/R,     l=δ_y R/R,     M=δ_y g=δ_x l.

**The poles of M are supported horizontally on J.** Check a horizontal prime where J has order zero, working over K.

* On D₀ the wedge is a generator of relative log top forms at the generic point of that prime. The two log differentials are therefore a basis of log one-forms there. The dual fields preserve the local ring and the ideal of the prime, so `δ_x R/R` and its `δ_y` derivative are regular, whatever the order of R.
* Off D₀ the axes are units and the differentials form an ordinary basis. Both fields preserve the local ring. If R has a zero or pole, some mark vanishes. The two marks cannot vanish together: then x and y would both be algebraic constants on the prime, so modulo a uniformizer π both `dx,dy` would lie in the conormal line spanned by `dπ`, contradicting the basis property. The vanishing mark is a uniformizer (its differential is nonzero modulo the prime), and R is a power of it times a unit. The possible singular part of `δ_x R/R` is an integer multiple of `δ_x N_i/N_i`; its transverse derivative is **identically zero**. This uses the K-derivations, not differentiation of a changing numerical coefficient.

Thus `ht(M)=o(H)` by §2. If M were transcendental over K, then `trdeg_K L=2` would give a relation between x and y over `K(M)`, contrary to the small-base independence. So `M∈K`. Taking trace down to `K(x,y)` gives

    δ_y Tr(g)=[L:K(x,y)] M.

Trace commutes with the derivation by separability. The constant Laurent coefficient at `y=0` of `δ_y` of a rational function is zero. Hence `M=0` **in the function field**. It follows that g is algebraic over `K(x)` and l over `K(y)`: for instance if g were transcendental over `K(x)`, the nonzero `δ_y` would vanish on a subfield over which L is finite.

Apply (K) separately to the projections `K(x,g)` and `K(y,l)` with just their axis boundaries, obtaining

    x=αT^d,       y=βS^e,       g∈K(T),     l∈K(S).

The two coordinates are independent over K. Let `m=[L:K(T,S)]`, `n=Norm_{L/K(T,S)} R`. Its logarithmic derivatives are `m g,m l`, so `R^m/n∈K*`: both derivatives vanish on the quotient and the common constant field is K (separability and the transcendence basis x,y). Moreover n is a product of a function of T and a function of S. Indeed `δ_x=(T/d)∂_T` on this field, and a mixed irreducible factor of n in `K[T,S]` would give a pole of `δ_x n/n` not pulled back from T.

**Support after the covers.** Resolve the maps to T and S, retaining the reduced inverse-image boundary of §3. Apply (V) afresh to J on this model. Suppose a factor of n on the T-line has a zero or pole at a closed point away from `0,∞` and `1+k₁αT^d=0`. Every horizontal component of the pullback of this point is supported on J. Indeed x there specializes to a finite nonzero constant over the algebraic closure of K. If y has zero or pole, the residue of `dlog x∧dlog y` vanishes there, so J has positive order. If y is a unit, J can have order zero only off D₀ with the two differentials a basis. In that case y is nonconstant on the divisor (otherwise both differentials are conormal), hence S is nonconstant, neither mark vanishes, and `R^m` has nonzero order from the T factor alone. This contradicts the strict-transform condition off D₀. The pullback would therefore have height `o(H)`, whereas on the generic fibre it is linearly equivalent to its positive degree times the pullback of `T=∞`; the height is that degree times `ht(T)+o(H)≫H`. This excludes the factor. The same argument applies to S. In particular no assumption that the original finite cover was unramified has been used.

We have obtained the same factor description as for one axis, now for `R^m`, with monomials in T and S allowed, and all other factors from `1+k₁αT^d,1+k₂βS^e` respectively.

## 5. Arithmetic extraction

After specialization and replacing each curve variable by its **value times X**, the marks take the form

    U_i(X)=1+K_i X^{D_i},           K_i=k_i p^{j_i},    (j₁,j₂)=(j,s),

with fixed positive degrees on our subsequence. Normalize their factors to constant term 1. They are integral by Gauss's lemma. Scalar prefactors from the function-field factorization are small: normalization at zero is done before the substitution, over K. Each factor value at 1 divides `N_i` and is a p-unit. Since `ord_p R=0`, the monomial powers of the curve variables must be zero: use (K) at p for one axis and the irrationality of λ for the two axes. In particular, with `m=1` in the one-axis case,

    R^m = γ · ∏ F_i(1)^{b_i},       ht(γ)=o(H),                    (6)

where `F_i` run over the distinct irreducible factors of the marks and the signed exponents are bounded. For two axes the factors refer to the respective separate lines. The first mark is irreducible over ℚ since `j≡1 mod D₁` eventually: its roots have p-valuation `−j/D₁` of reduced denominator `D₁`.

**Separation of the two marks.** Off (3), `log gcd(N₁,N₂)=o(H)`. To see it, for any fixed coprime positive a,b the gcd divides

    (K₁^b − (−1)^{b−a} K₂^a) / p^{min(bj,as)}.

For rational λ take `λ=b/a`; the numerator vanishes only if `bj=as`, `k₁^b=k₂^a` and a,b odd, hence eventually `a=1` by `a|j` and the phase, giving (3). For irrational λ choose fixed a,b with `|b−aλ|` arbitrarily small and nonzero. The log bound divided by H is at most `|b−aλ|+o(1)`, proving the assertion.

Off resonance write c for the exponent of the first mark in (6). Then

    ht(v^m N₁^c) ≤ 2 ht(γ) + O(log gcd(N₁,N₂)) = o(H).

Indeed at a prime the absolute order on the left is both `O(ord N₁)` and, using (6), at most `|ord γ|+O(ord N₂)` since `R=w/v`. Sum the minimum with logarithmic weights. As `v≍1`, necessarily `c=0`, `ht(v)=o(H)`. We may now **restart §3 with just the second axis** `p^s`, `z₀=AB`, mark `N₂` and small parameters `z₀,k₂`. This removes any norm exponent: we have (6) for `m=1` with **only** the second mark. In the resonant case we already have this conclusion directly from the one-axis proof: `D₂=bD₁` and `U₁|U₂`.

**Balanced factors.** Write `D=D₂`. Every irreducible factor F of `1+K₂ X^D` normalized at zero has

    F(1)=K₂^{deg F/D} (1+O_D(K₂^{−1/D})).

All roots lie on the circle of radius `K₂^{−1/D}` and none is positive real. Thus the signed total degree in (6) must be zero; then γ is exponentially close to 1, hence is 1 by rational spacing. The values of any two distinct factors at 1 have bounded gcd: it divides their resultant, whose square divides the discriminant `±D^D K₂^{D−1}`, and the values are prime to `K₂`.

Every signed exponent is now `0,1` or `−1`. For a factor F of the second mark with exponent of magnitude ≥2, write `n=ord F(1)`, `n'=ord(N₂/F(1))` at a prime. Then `2n≤|ord R|+O(n')≤n+|ord v|+O(n')`, so

    n ≤ min(n,|ord v|) + O(min(n,n')).

Summing with log weights, the last term costs `O(1)` by the resultant bound. The first costs `o(H)` by the gcd bound with `N₁`, unless F is the shared `U₁` at resonance. This contradicts `log F(1)≫H` outside that case.

For the shared `U₁`, suppose its exponent is positive. Then `ord w−ord v ≥ n−O(n')` and `|ord w|≤n+n'`, so `(ord v)^+≤min(n,O(n'))`. This gives bounded numerator of v by the bounded gcd, hence `ht(v)=O(1)` by `v≍1`. For negative exponent invert both ratios. In either case bounded v again makes the first term in the displayed estimate `O(1)`, ruling out magnitude ≥2. This proves (2), including the extra coprimality at resonance when `ht(v)→∞`. Conversely the real factor estimate gives `w/v=1+O_D(K₂^{−1/D})`. Also `v=wG(1)/F(1)` and `A'B'|N₂` give `AB|N₂²`, as claimed.

For clarity, bounded D along the original sequence follows by contradiction: choose changes whose minimum possible D tends to infinity (∞ if impossible), then the argument gives fixed D on a further subsequence. The same extraction applies to the strengthened resonant statement.

**Odd-power test (special case of Capelli's binomial irreducibility criterion over ℚ).** If `1+K X^D` with odd positive integer K is reducible over ℚ, some odd prime `q|D` has K a qth power. Here is a short check. Reverse the polynomial and write `D=2^t d` with d odd. If no such q exists, every rational irreducible factor has degree divisible by d, since the absolute value of its monic constant term is `K^{deg/D}`. Also `X^{2^t}+K` is irreducible: the quadratic start is clear. For nonsquare K each successive square root doubles the degree since the preceding root has nonsquare norm K. For `K=a²` odd, `ia` is not square in `ℚ(i)` (would require `a=2r²` with rational r), and nonsquareness persists up the quadratic tower by taking norms to `ℚ(i)` (the norm of a higher root down to that field is `−ia`, also nonsquare). The case `t=0` is trivial. Applying this to the dth power of a root shows its degree is divisible by `2^t`, proving irreducibility. Here `K₂` is odd since `h|1+K₂`; the test gives `q|s` and `k₂` a qth power because `p∤k₂`.

## 6. Changes are real with only one phase

Let `f(Z)=Φ₁₈(Z)=Z⁶−Z³+1`, `g(Z)=Φ₆(Z)Φ₁₀(Z)=(Z²−Z+1)(Z⁴−Z³+Z²−Z+1)`. Then `(1+Z)f(Z)g(Z)|1+Z^45` in ℤ[Z] and `f/g=1+2/Z+O(1/Z²)` at infinity.

* Take `h=4`, `p≥7`, `p≡3 mod 4`, odd j tending to 1 profinitely, and `s=45r>j` with r odd, `s/j` bounded. Set `k₁=k₂=1`, `v=1`, `w=f(p^r)/g(p^r)`. The separate factor `1+p^r` pays 4. Reducing the ratio only decreases the product by a square factor; the unreduced entries are both 1 mod p, so p divides neither entry nor their sum. Thus (1) holds at both orders, and the actual rows have `u₃=(1+p^{j_i})/4`, the first two u bounded. One can take `r=j` (resonance), `s=j+44` eventually, or `s/j` tending to any irrational `λ>1`. The ratio defect has order `p^{−s/45}`. No use of `p=3` is needed.
* Even in the hard class `p≡1 mod 840` there are genuinely numerator-4 examples. Set `L=3^45` and choose a positive B prime to 210 with `B≡−f(3)/g(3) mod L` (this is `−1 mod 3`). Take primes `p>B+1` with `p≡1 mod lcm(840,L)`, `3p≡−1 mod 4B`. These reduced classes are compatible modulo 4 and Dirichlet supplies infinitely many p. Use `k₁=3`, `k₂=L`, `v=1/B`, `w=f(Z)/(B g(Z))`, `Z=3p^r`, `s=45r`, requiring `j,r≡1 mod ord_{4B}(p)`. Then `4B|1+3p^j,1+Z`, while `L|f(Z)+B g(Z)` by `Z≡3 mod L`. Both entries are prime to 3, so reduction preserves this last divisibility. The sums are nonzero mod p by `p>B+1`. This gives (1) twice at height `O(P_{j_i})`, with `r=j` or `s/j→λ>1` irrational by rounding r in its progression. Here `8∤1+3p^j`. This construction **plants** a soluble first ratio, not a supply at a prescribed prime.

## 7. Screens and decision

| `data/z58/screens` | Check |
|---|---|
| F1 odd squares | Prime base only; the first phase excludes even depths eventually. No Type I/II construction at a square. |
| F2 numerator 8 | Rigidity applies also to h=8, with failure controls 131 and 241 as in GEOM §7. The second example uses a modulus passing 4 but not 8. No claim for the 12 even-(★) zeros. |
| F3 composite zeros | All 285 composite zeros and 4545 are outside the single p-place setting. |
| F4 prime zeros | No designated fibre, (★) or `gstar` restriction; GEOM §7 tests ordinary lifts on both panels. No assertion that these restricted counts are positive. |

Proof and examples above are symbolic; no numerical or external verification input. For the inherited finite controls only: `ulimit -v 900000; timeout 30 uv run --offline --no-project python scripts/z108_geom.py` (coverage in GEOM §7). No averaging over p supplies the missing chain. At a prescribed prime and both phases, even switching between scales with a fixed large quotient cannot circumvent the need for an eventually constant ratio. This does not exclude isolated contacts or the sparse blocks of GEOM §11, and neither constructs a global bounded-gap chain nor bounds the growth beyond divergence at a change.

## 8. R2: the Laurent height ceiling at a marked edge is redundant

**Height-free contact theorem** (conditional on (V)). Keep the two-pole sector, `j→∞`, `j→1` profinitely, and write `P=p^j`, `H=log P`. Drop `max u_i≤P^{1+o(1)}` altogether. Allow `t₁,t₂≥P^{-o(1)}`. Suppose that for some fixed δ>0,

    |F(v)| ≤ P^{−δ},     v=t₁/t₂,                                (7a)

where F is a **moving nonzero rational polynomial** of bounded degree with all coefficients of height `o(H)`. Then `ht(v)=o(H)`, `k₁=P^{o(1)}` and `F(v)=0` eventually.

Thus GEOM §1 A and B have the same conclusions **without the height ceiling**: in A take `F(v)=bv−a`, in B the minimal polynomial of the fixed algebraic target ratio (decrease δ slightly). The specialization to p still uses A's specific phase versus target size, not merely small coefficient height. The one-pole argument of GEOM §2 already uses no ceiling. A further example used below is power approximation of `AB/(A+B)²` to a moving small rational z: take `F(v)=v−z(v+1)²`.

Indeed (1) holds without `log k₁=o(j)` and with the weaker ratio bound `v,v^{-1}≤P^{o(1)}`: the integer coordinate cannot be first or second. From `k₁≤A+B≤P^{o(1)}√(AB)` and `AB≤(1+k₁P)/h` we get `k₁≤P^{1+o(1)}`. Thus the original variety heights in GEOM §3 are still `≍H`, `u₃≤P^{2+o(1)}`, `t₃≪1/P`.

Here are details of the moving blowup, to cover multiple roots and parameters not dense in the full coefficient space. Use §2 on the coefficients and the points on the surface X of GEOM §3 (`K_X+D_X∼0`, with D_X the three edges). The parameter model B is a point if the coefficients are fixed. If needed, factor F over `ℚ(B)`, discarding constants and the root 0. These discarded values have absolute size `exp(o(H))`, so on a subsequence some nonconstant irreducible factor f still gives (7a), with a possibly smaller exponent. Its homogenization `f_h` has no root at either vertex of the third edge and is separable over the generic point of B.

Suppose the points are dense in `B×X`. On the third edge `D₃≅ℙ¹` take the zero scheme of `f_h` over B, clearing coefficient poles as sections of a fixed line bundle on B. Blow up this ideal on `B×X` and resolve with the reduced inverse image of the three edges as boundary; let E be the pulled-back exceptional divisor of the ideal. On the generic fibre the centre is a reduced finite subscheme of the smooth part of the boundary. Hence log canonical divisor ≥ E up to linear equivalence and vertical correction, by the codimension-two blowup formula of GEOM §3 (further resolutions preserve the inequality by pullback of log forms). The truncated count costs `O(1)` by integrality of the u's as there. But `h_E≫H`: on the affine share chart the ideal has generators `t₃,f_h(t₁,t₂)`, the latter in a base line bundle. Their real norms are `≤P^{−min(1,δ)+o(1)}` for the retained exponent, since `t₂≤h`, base coefficients and clearing factors cost `exp(o(H))`, and the real share segment is compact. Equivalently use finitely many base trivializations; evaluation of any fixed nonzero rational base transition on the sequence has absolute value `exp(o(H))`. The local height of the ideal therefore gives the stated gain, and E is effective. This contradicts (V).

Thus the minimal locus has relative dimension one over B (dimension zero gives point heights `o(H)` by root heights). As in GEOM §4, pass to the Stein base; `2g−2+r≤0` on the generic fibre by the argument of §2 here. The opposite vertex `(0,0,h)` is in its image by the same p-adic height test: a defining equation nonzero there over the base would give a nonzero small rational value of p-adic size `≤P^{−1+o(1)}`. There is also **some** open third-edge point in the geometric generic image. Indeed in the affine share chart, if all image points at `t₃=0` had `t₁t₂=0`, the Nullstellensatz would put a fixed power of `t₁t₂` in the ideal of that closed image plus `(t₃)`. Evaluating on the sequence gives `P^{-o(1)}≤P^{-1+o(1)}`, impossible (all fixed base coefficients have height `o(H)`). Use here the proper image over the base, shrinking it to spread the generic identities. The two boundary points are therefore unique over their respective images and rational over the base, since one maps to the vertex and the other to an open edge. No rational ordering of the two algebraic roots of the symmetric target was assumed.

We can now use GEOM §4 (6) **up to but not including** its use of the height ceiling. On the rational generic curve choose T zero at the open edge, infinite at the vertex. After specialization, with coefficients in ℚ of height `o(H)`,

    u_m=f_m(T) (m=1,2),   deg f₁=deg f₂=d≥1,
    u₃=w(T)=1/h+Σ_{l=d}^r c_l T^{−l},     c_d c_r≠0.             (7)

The degrees and lowest inverse exponent follow from exact p-adic orders `−j,−j,j` of `u₁,u₂,hu₃−1`. At the actual rational parameter `T_i`, `log |T_i|_p=H/d+o(H)`, the sum of absolute log norms at finite places other than p is `o(H)` by integrality of `f₁,w` and polynomial root bounds, and `log |T_i|_∞=−H/d+o(H)` by the product formula. The old proof used `r≤d` here. Instead the next lemma **forces** `r=d`.

## 9. Gauss norm obstruction to a longer Laurent tail

For each late specialization let `Y_i=p^{(j−1)/d}` (integral by the phase), `τ=T_iY_i`, so `ht(τ)=o(H)` by the place estimates. In ℚ[Y] set

    X_m(Y)=pY^d f_m(τ/Y),   Z(Y)=w(τ/Y),
    hZ=1+cY^d K(Y),   K(0)=1,   deg K=r−d=b.

In this section K is a polynomial. All coefficients are small. At `Y=Y_i`, `X_m=P u_m` and `X₁+X₂` are p-units by the sector. Hence `X_m(0)` and `X₁(0)+X₂(0)` are p-units too: higher terms have p-orders tending to infinity. Likewise `ord_p c=1` since `ord_p(hZ(Y_i)−1)=j` and `K(Y_i)` is a p-unit. Each X has degree d, because the two f's are nonzero at zero, and **positive** leading coefficient by positivity at `Y_i` and the small heights. The same positivity holds for the leading coefficient of Z.

Put `U=X₁/X₁(0), V=X₂/X₂(0)`, `λ=X₁(0)/(X₁(0)+X₂(0)), μ=1−λ`. Both weights are p-units. The reciprocal identity on the whole curve gives `hc K X₁X₂=p(X₁+X₂)(1+cY^dK)`. Dividing by the identity of constant terms,

    K U V=(λU+μV)(1+cY^dK).

Factor `U=M A, V=M B`, M the gcd with constant term 1. Then `K|λA+μB` since K is coprime to `1+cY^dK`; write `λA+μB=D K`. Since `D` is prime to `AB`, `M=D E` and

    A B E=1+cY^dK,            λA+μB=D K.                        (8)

All five polynomials have constant term 1. Write `a=deg A=deg B≤d`; then `b≤a` and `deg E=d+b−2a`.

Use the multiplicative p-adic Gauss norm (maximum coefficient norm). Every norm is at least 1, and

    ‖K‖ ≤ max(‖A‖,‖B‖) ≤ ‖A‖‖B‖‖E‖ = max(1,p^{−1}‖K‖).

Thus all five polynomials are p-integral. Reduction of (8) gives `A=B=E=1` and then `D=K=1` modulo p. The coefficient of `Y^d` in ABE has order **exactly one**, so one of A,B,E must have degree at least d: otherwise producing this term needs two nonconstant coefficients. If `b>0`, `deg E≤d−a<d`, forcing `a=d`, hence `b=d` and `E=D=1`. But now

    (A−cμY^d)(B−cλY^d)=1+c²λμY^{2d}.                          (9)

Both factors have degree d. Here `λμ>0`: in this case U=A and V=B, their leading coefficients have positive product by `AB=hZ`, and the two X's have positive leading coefficients. Therefore `X₁(0)X₂(0)>0`. The coefficient `C=c²λμ` has `ord_p C=2`. The right side of (9) is irreducible over ℚ (Capelli’s binomial criterion; positivity matters, see replay 4 in `REVIEW_RETURN_OPUS2.md`) by the same argument as the odd-power test in §5 applied to `Y^{2d}+C`: the odd part of `2d` divides each factor degree by the p-valuation; the power-of-two part does too by successive square roots. If C is a rational square, `i√C` is not square in `ℚ(i)` since `√C=2r²` would contradict its odd p-order at our odd prime. This is impossible.

Thus `b=0`. The polynomial `1+cY^d` is irreducible by `ord_p c=1`. In (8), coprime A and B of equal degree must both be constant. Consequently `v=X₂(0)/X₁(0)` has height `o(H)` and `k₁≤A_row+B_row=P^{o(1)}` in the original row notation. Rational spacing (or the elementary Liouville inequality at the fixed algebraic target) proves the stated equalities. This completes the height-free theorem. The p-adic integrality of polynomial coefficients was **derived**, not inferred from integrality at one value.

## 10. Height-free natural-scale recurrence and near doubling

**Elementary square gap.** For a moving positive rational target `a/b` of height `o(H)` the implication

    |A/B−a/b|≤P^{−δ},   δ>1/2 fixed    ⇒    A/B=a/b eventually

needs **neither phase nor height ceiling nor (V)**. Here `A,B` are as in §8, and a,b are coprime. This also removes the height ceiling in the elementary version of GEOM §1 A (the phase is still needed for specialization).

Indeed put `Q=A+B`, `k=k₁`, `d=Q/k`, `e=(1+kP)/(hAB)`, `L=h e d`. Thus

    L AB=P Q+d,           (L A−P)(L B−P)=P²+Ld.

If `Δ=bA−aB≠0`, then `1≤|Δ|≤Q P^{−δ+o(1)}`. Since `AB=Q² P^{-o(1)}`, `L≤P^{1+o(1)}/Q`, `k≥Q²P^{−1−o(1)}` and `Ld≤P^{1+o(1)}/k`. With `U=LA−P, V=LB−P` use `bU−aV=LΔ−(b−a)P` to obtain

    [(a+b)(bU+aV)]² − [(a+b)²P−(b−a)LΔ]²
      = 4ab[(LΔ)²+(a+b)²Ld].                                  (10)

Since `|Δ|≥1` forces `Q≥P^{δ−o(1)}`, we have `k≥P^{2δ−1−o(1)}` and `Ld≤P^{2−2δ+o(1)}`. The right side is positive and `≤P^{2−2δ+o(1)}`. But the second bracket on the left has magnitude `≥P/2`, so a positive difference of integer squares here is `≫P`, impossible.

**Natural precision.** Suppose `j<s`, `s/j→1`, **only the first order j** tends to 1 profinitely, and `t₁,t₂≥η` in both two-pole rows. Without any height ceiling,

    ‖t(j)−t(s)‖∞ ≤ P^{−1+o(1)}   ⇒   k₁,k₂=P^{o(1)} and v=w eventually.

This is conditional on (V). Thus in both original criteria of GEOM §8 the height ceiling can be deleted at this precision. One-pole first rows suffice directly; with only a one-pole second row, its bounded integer reciprocal forces a fixed rational open-edge target on a subsequence by GEOM §8, so (10) suffices on the first row. The forward lifts have the required precision. This is a different trade from §1, which permits all fixed positive rates and bounded multiplicative gaps but requires a ceiling.

Write `Q=p^{s−j}=P^{o(1)}`, `t=t(j)`, `t'=t(s)`. The integer shifts `a=QP/t₁'−QP/t₁`, `b=QP/t₂'−QP/t₂` are p-units because `P/t_i, QP/t_i'` are, and `|a|,|b|≤P^{o(1)}`. Exactly

    a t₁t₁' + b t₂t₂' = QP(t₃'−t₃) = h/k₂ − Qh/k₁ + O(P^{−1+o(1)}).

Pass to a subsequence where both `log k_i/H` have limits (they are bounded by §8). Discard any terms with positive limit on the right, which are power-small; the remaining sum c is a small rational, possibly zero. Since `t₁+t₂=h+O(1/P)`, v now solves (7a) for

    F(T)=h²(aT²+b)−c(T+1)².

Indeed replacing the primed shares by unprimed costs `P^{−1+o(1)}` and the ratios are bounded. This polynomial is nonzero by the linear coefficient if `c≠0`, and by `a≠0` otherwise. The theorem of §8 forces `ht(v)=o(H)`. Now apply (10) to the second row with rational target v, since `s/j→1` and `|w−v|≤P^{−1+o(1)}`. Hence `w=v`; (1) gives both k's subpower. In fact `AB|Q k₂−k₁≠0`, so `A+B≪_η Q` since `k_i≤A+B` and `AB≍(A+B)²` (here Q is again `p^{s−j}`). For fixed delay this gives bounded parameters and specialization at p by the first phase. The argument works on a further subsequence of every subsequence.

**Near doubling.** A consequence relevant to the dyadic mechanism of `notes/z109/INVERT.md` (R1 `a5e62a4c6`): if two two-pole rows with `t₁,t₂≥η` at `j,s` have **equal** ratio `v=A/B`, `s=2j+o(j)` and `j→1` profinitely, then `ht(v)=o(j)` and both k's are subpower, **without any height ceiling**. No second phase is necessary. For if `Q=A+B≥P^ε` along a subsequence, put `c₁=p^{max(2j−s,0)}, c₂=p^{max(s−2j,0)}`. Reducing the two marks modulo AB gives a positive integer

    L=(c₁k₁²+c₂k₂)/(AB) ≤ P^{o(1)},   since k_i≤Q, AB≍Q².

With `d₀=Q/k₁` one has `AB/Q²=c₁/(L d₀²)+O(P^{−ε+o(1)})`. The left side is bounded below so `d₀=P^{o(1)}`. This is precisely the small moving symmetric target of §8, a contradiction. This does **not** justify applying §1 to two high-k rows on the basis of contact alone: equality here is an input.

**Screen and decision.** The F1–4 scope of §7 persists. In particular removing the ceiling does not admit a fixed algebraic open-edge construction at the failures `8/131,8/241`, and for h=4 a proposed four-term construction that merges into such three-share contacts would already have to yield the small-ratio regime. A real Laurent family cannot buy a longer tail even though the naive size estimate permits `r=2d`. This is a restriction on a possible existence argument, not a way to make the approximants. No forcing step at a prescribed prime was found.
