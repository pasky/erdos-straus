## §0

Result: At a fixed prime, a change of two-pole ratio at positive power contact forces the quotient of two balanced factors of the second binomial, throughout **every bounded multiplicative gap**; if both orders tend to 1 profinitely, every ratio change requires gaps with `s/j→∞`.  Label: CONDITIONAL on rational truncated Vojta (V) below; examples elementary (one uses Dirichlet).
Scope: Rigidity, and hence a weaker sufficient recurrence condition for E(h,p), not existence at a prescribed prime. Only the first phase is needed for the factor theorem. No optimal defect exponent claimed.
Review: none
Triage: BARRIER-SCOPED
STATUS delta: none

# RETURN — two independent scales and a mixed logarithmic derivative

## 1. Statements

Use `notes/z108/GEOM.md` §§1–2,8. Fix `h=4 or 8`, prime `p≥5`, write `P_j=p^j`, and let `E(h,p)` mean a decomposition of `h/p` into three positive integer unit fractions. Rows are positive `u_i∈ℤ[1/p]`, `t_i=1/u_i`, `Σ t_i=h`, valuations `v_p(t_i)∈{0,j}` taking both values, with the shares of valuation j summing to valuation exactly j. Require two specified shares `t₁,t₂≥η>0` and `max u_i≤P_j^{1+o(1)}`. A two-pole row at large j necessarily has

    v=t₁/t₂=A/B,  (A,B)=1,  v≍1,  hAB | N₁=1+k₁p^j,
    k₁ | A+B,  p∤k₁AB(A+B),   u₃=N₁/h,   log k₁=o(j).          (1)

Indeed the sole integer u has `p^j | hu−1`, so gives the third share; see GEOM (3) for the factorization and its converse. At order `s>j` write `w=A'/B'`, `N₂=1+k₂p^s` similarly. Write `ht` for absolute logarithmic height, so `ht(v)=log max(A,B)`.

**Factor theorem.** Suppose `j→∞`, `j→1` in `ℤ̂`, `s/j` bounded, and the two-pole ratios satisfy `|v−w|≪p^{−δj}` for some fixed `δ>0`. No second phase is assumed. Along this sequence, for all sufficiently late pairs with `v≠w`:

* For a **bounded** positive integer D there are distinct coprime equal-degree polynomials `F,G∈ℤ[X]` with constant terms 1 such that

      FG | 1+k₂p^s X^D,                 w/v = F(1)/G(1).          (2)

  Conversely (2) with bounded D implies power contact for such rows. Thus some bounded odd prime `q|s` has `k₂` a qth power. In particular there are **no** late changes if `s→1` profinitely, or even if s eventually avoids each fixed odd prime divisor.
* `AB | gcd(N₁,N₂²)`. In particular `ht(v)=o(j)` off the **exact resonances**

      s=bj,     k₂=k₁^b,     b≥3 odd.                             (3)

  At resonance, on a subsequence with `ht(v)→∞`, (2) can be taken with `b|D` and `FG` prime to `1+k₁p^j X^{D/b}` in `ℚ[X]`.

The main point is the irrational limit of `s/j`, where the two exponential variables cannot be put on a single curve by paying a negligible coefficient height. §§3–4 give the two-axis argument. The bounded D assertion is qualitative, with no numerical bound from (V). It is not a classification of which balanced factors fit an ES row. In particular the `k₂|A'+B'` test still matters. For fixed additive delay compare the sharper defect bounds of `notes/z109/PAIR.md` (independent argument).

**Return theorem.** In the nonlacunary criterion of GEOM §8 replace `j_{n+1}/j_n→1` by just `limsup j_{n+1}/j_n<∞`. This is still equivalent to E(h,p). More precisely, for *any* increasing sequence tending to 1 profinitely with successive share distances `≪p^{−δj_n}`, among successive two-pole pairs that change ratio, `j_{n+1}/j_n→∞` if there are infinitely many such changes.

Indeed an infinite subsequence of one-pole rows already gives E by the bounded integer reciprocal argument of GEOM §8. Otherwise successive ratios are power-close by `t₁,t₂≥η`. Any bounded-ratio subsequence of changes contradicts (2). In the bounded-gap criterion this forces a constant tail ratio. Then `k₁|A+B` is bounded, and `p^{j_n}≡p mod hAB` eventually, so (1) specializes. Conversely every E solution lifts along a sequence with `j_{n+1}/j_n→1` by GEOM §§2,8. In particular at `8/131,8/241` no chain with even bounded multiplicative gaps exists under (V). The conclusion on changes concerns **individual pairs**, not only chains, and excludes any fixed multiplicative enlargement of the block scales as a way to glue distinct ratios.

## 2. Small bases and one-axis covers

**Dependencies.** (V) is exactly GEOM §3 (4): on smooth projective geometrically integral varieties over ℚ with reduced SNC boundary D₀ and big H', outside a proper closed subset, for each rational `ε>0`,

    h_{K+D₀} ≤ N^{(1)}(D₀) + ε h_{H'} + O(1).

It is a hypothesis, not a deduction here from a formal verification or from Hu's upper bound. Use the standard height machine, resolution of varieties, maps and pairs in characteristic zero, generic smoothness, Stein factorization, Riemann–Roch on curves, and elementary function-field calculus in characteristic zero.

Pass to subsequences throughout the proof. Set `H=j log p`; call rational entries small when of height `o(H)`. Keep a finite tuple of small parameters and take a minimal irreducible locus of the tuples, axes and ratio supporting an infinite subsequence. Thus every proper closed subset contains only finitely many of the chosen terms. Dense rational points imply geometric integrality. Write W for a smooth projective resolution and B for a smooth projective model of the parameter image. Take K to be the relative algebraic closure of the parameter field in `L=ℚ(W)`, replacing B by its Stein base with function field K. Values of elements of K on the subsequence are rational and small by the polynomial root height bound. All maps and rational functions used at any one step are fixed; work on their common dense opens and resolve maps again as needed. Heights on W for ample bundles are `O(H)` by the rational inverse on an open (all original coordinates have this height), and `≫H` when W records an axis of that height. These rules also apply to projections onto subfields generated by the indicated coordinates.

Here and below, inequalities of divisors verified on **horizontal** primes (over the generic point of B) suffice for height inequalities up to `o(H)`. Indeed any vertical deficit is dominated by the pullback of a fixed effective divisor on B, by taking hypersurfaces containing its finitely many proper images with sufficient multiplicity. Such base heights are `o(H)`. Effective divisors give lower bounds away from their support. If an effective divisor of height `o(H)` supports all the poles of a function up to bounded multiples and vertical terms, the function has height `o(H)` by the two sections 1 and the function, even if the associated map has base points.

**One-axis rule.** Suppose a projection has function field M finite over `K(x)`, with K algebraically closed in M and x an axis `p^n`, `n≍j`. Then

    M=K(T),          x=αT^d,     α∈K*,      d≥1.                  (4)

In fact take reduced inverse image of `x=0,∞` as boundary and allow any additional boundary of truncated count `O(1)` used below. On a smooth model resolving the boundary the generic fibre over B has genus g and r geometric punctures with `2g−2+r≤0`. Otherwise the log canonical bundle has positive degree on the generic curve. For an ample bundle A a high fixed multiple of this log canonical bundle minus A has a section on that curve by Riemann–Roch. Extend as a rational section and clear vertical poles, obtaining a log canonical height `≫H` on the sequence, contrary to (V) since the count for the axis costs only p. This is the relative argument of GEOM §4. Now x has both a zero and a pole, so `g=0,r=2`, those points are unique and K-rational, and (4) follows. In particular **any** permitted additional boundary supplies no other horizontal point. At specialization `ht(T)=(n log p)/d+o(H)`, `ord_p T=n/d+o(j)`.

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

For **one axis**, (4) now applies with the full D₀. Every zero or pole of R on the generic curve except `T=0,∞` is over a mark: otherwise it meets the strict-transform boundary, impossible by the rule. Hence R is a scalar times a power of T times signed powers of irreducible factors of the marked polynomials in T. This description persists after specialization, allowing further factorization (use polynomial divisibilities after shrinking B).

## 4. Irrational slope: the mixed derivative

Here `L/K(x,y)` is finite. With a rational top differential from B wedged into `dlog x ∧ dlog y`, call the resulting canonical form Ω and set `J=div Ω+D₀`. Horizontally J is effective, since all axis zeros and poles are in D₀. After vertical correction it has height `o(H)` by (V), using arbitrary ε on our dense sequence. Extend the K-derivations `δ_x=x∂_x, δ_y=y∂_y` uniquely to L; they commute. Put

    g=δ_x R/R,     l=δ_y R/R,     M=δ_y g=δ_x l.

**The poles of M are supported horizontally on J.** Check a horizontal prime where J has order zero, working over K.

* On D₀ the wedge is a generator of relative log top forms at the generic point of that prime. The two log differentials are therefore a basis of log one-forms there. The dual fields preserve the local ring and the ideal of the prime, so `δ_x R/R` and its `δ_y` derivative are regular, whatever the order of R.
* Off D₀ the axes are units and the differentials form an ordinary basis. Both fields preserve the local ring. If R has a zero or pole, some mark vanishes. The two marks cannot vanish together since the differentials are a basis. The vanishing mark is a uniformizer (its differential is nonzero modulo the prime), and R is a power of it times a unit. The possible singular part of `δ_x R/R` is an integer multiple of `δ_x N_i/N_i`; its transverse derivative is **identically zero**. This uses the K-derivations, not differentiation of a changing numerical coefficient.

Thus `ht(M)=o(H)` by §2. If M were transcendental over K, then `trdeg_K L=2` would give a relation between x and y over `K(M)`, contrary to the small-base independence. So `M∈K`. Taking trace down to `K(x,y)` gives

    δ_y Tr(g)=[L:K(x,y)] M.

Trace commutes with the derivation by separability. The constant Laurent coefficient at `y=0` of `δ_y` of a rational function is zero. Hence `M=0` **in the function field**. It follows that g is algebraic over `K(x)` and l over `K(y)`: for instance if g were transcendental over `K(x)`, the nonzero `δ_y` would vanish on a subfield over which L is finite.

Apply (4) separately to the projections `K(x,g)` and `K(y,l)` with just their axis boundaries, obtaining

    x=αT^d,       y=βS^e,       g∈K(T),     l∈K(S).

The two coordinates are independent over K. Let `m=[L:K(T,S)]`, `n=Norm_{L/K(T,S)} R`. Its logarithmic derivatives are `m g,m l`, so `R^m/n∈K*`: both derivatives vanish on the quotient and the common constant field is K (separability and the transcendence basis x,y). Moreover n is a product of a function of T and a function of S. Indeed `δ_x=(T/d)∂_T` on this field, and a mixed irreducible factor of n in `K[T,S]` would give a pole of `δ_x n/n` not pulled back from T.

**Support after the covers.** Resolve the maps to T and S, retaining the reduced inverse-image boundary of §3. Apply (V) afresh to J on this model. Suppose a factor of n on the T-line has a zero or pole at a closed point away from `0,∞` and `1+k₁αT^d=0`. Every horizontal component of the pullback of this point is supported on J. Indeed x there specializes to a finite nonzero constant over the algebraic closure of K. If y has zero or pole, the residue of `dlog x∧dlog y` vanishes there, so J has positive order. If y is a unit, J can have order zero only off D₀ with the two differentials a basis. In that case y is nonconstant on the divisor (otherwise both differentials are conormal), hence S is nonconstant, neither mark vanishes, and `R^m` has nonzero order from the T factor alone. This contradicts the strict-transform condition off D₀. The pullback would therefore have height `o(H)`, whereas on the generic fibre it is linearly equivalent to its positive degree times the pullback of `T=∞`; the height is that degree times `ht(T)+o(H)≫H`. This excludes the factor. The same argument applies to S. In particular no assumption that the original finite cover was unramified has been used.

We have obtained the same factor description as for one axis, now for `R^m`, with monomials in T and S allowed, and all other factors from `1+k₁αT^d,1+k₂βS^e` respectively.

## 5. Arithmetic extraction

After specialization and replacing each curve variable by its **value times X**, the marks take the form

    U_i(X)=1+K_i X^{D_i},           K_i=k_i p^{j_i},    (j₁,j₂)=(j,s),

with fixed positive degrees on our subsequence. Normalize their factors to constant term 1. They are integral by Gauss's lemma. Scalar prefactors from the function-field factorization are small: normalization at zero is done before the substitution, over K. Each factor value at 1 divides `N_i` and is a p-unit. Since `ord_p R=0`, the monomial powers of the curve variables must be zero: use (4) at p for one axis and the irrationality of λ for the two axes. In particular, with `m=1` in the one-axis case,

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

**Odd-power test.** If `1+K X^D` with odd positive integer K is reducible over ℚ, some odd prime `q|D` has K a qth power. Here is a short check. Reverse the polynomial and write `D=2^t d` with d odd. If no such q exists, every rational irreducible factor has degree divisible by d, since the absolute value of its monic constant term is `K^{deg/D}`. Also `X^{2^t}+K` is irreducible: the quadratic start is clear. For nonsquare K each successive square root doubles the degree since the preceding root has nonsquare norm K. For `K=a²` odd, `ia` is not square in `ℚ(i)` (would require `a=2r²` with rational r), and nonsquareness persists up the quadratic tower by taking norms to `ℚ(i)` (the norm of a higher root down to that field is `−ia`, also nonsquare). The case `t=0` is trivial. Applying this to the dth power of a root shows its degree is divisible by `2^t`, proving irreducibility. Here `K₂` is odd since `h|1+K₂`; the test gives `q|s` and `k₂` a qth power because `p∤k₂`.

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
