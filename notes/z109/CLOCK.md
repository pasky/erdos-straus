# CLOCK — what the modulus and the small-divisor promise can enforce

## 0. Result

Result: For one code reading only n, all-minima success at infinite primes on unbounded ordinary small-factor tests in DORs (§3), or in IOpen on `q∣p+k` tests with `limsup_k g_k=1` (relative upper density in primes `q≡−1 (k)` along prime windows `k≡3 (4)`, §5), is already as strong as on the entire `1 mod 24` branch in the respective base; existence of such a code is equivalent to fixed-cutoff prime-tail ES provability in IE₁.            Label: PROVED (rel. first-order compactness; §§3,5: z105 `CLOSURE` §§19–25 incl. §22 ES bound and §24 flattening, z83 `IE1_DECIDER` §10 conservation, z79 `IE1_BASE` §4 and z80 `IE1_SPLIT` §7 Bézout; §2: finite normalization, Krull PIT, Serre R1, openness of smooth locus, Jacobson property and nonarchimedean inverse function theorem; §§4–5: char-zero resolution, smooth/étale charts, Zariski’s main theorem, Hensel, cyclotomic inertia, Chebotarev and Shepherdson; §1 separately: Dirichlet, z108 `ENERGY` §§2–5,7–9 incl. primitive frame and gap lemmas and z105 `CLOSURE` §§19–25)
Scope: A transfer of bad local minima, **not** their existence for arbitrary codes. No ES or IE₁ decision. No advice, no promise relative to a fixed arithmetic submodel, no assertion confined to ordinary inputs. Separately §1 defeats all the finite `ENERGY` §7 linkages even with canonical modulus.
Review: cross-model, Claude Opus 5.5. R1 ACCEPT §§1–3 at `8763514ce`, fixes verified at `f4870d350` (`956090824:data/z109/xreview/REVIEW_CLOCK_OPUS.md` §5, ordinary CRT/Pell replay `rev_clock_replay.py`; inherited z108 frame and gap proof not re-audited beyond changed steps). R2 passed §§4–5 at `b2ab70414` (`f9f932fbe:data/z109/xreview/REVIEW_CLOCK_OPUS2.md`, ordinary sanity replay `rev_clock2_replay.py`; also checked §2 and §3 quantifiers, not inherited logic inputs). Scope clarifications applied.
Triage: BARRIER-BROAD (proposed; §1 METHOD-CX)
STATUS delta: none

|Screen (`data/z58/screens`)|Application|
|---|---|
|F1 odd squares|No strict Type II extracted there. The small-factor exit uses `4X=n+3`, `d≡2 (3)`, `d∣X`: at an ordinary square `1 mod 24` an inert prime factor of such a `d` would have `−3` square, impossible. Nonstandard DORs need not satisfy this implication.|
|F2 C-even / numerator 8|No transfer of that exit to 8, no inference at 131, 241 or the twelve C-even zeros.|
|F3 composite zeros|Full positive solutions only; no `(★)` implication at any of the 285 composites.|
|F4 restricted primes|No nonvanishing claim on the 14 `(★)` or 38 restricted-line zeros; a failed reading at an infinite prime need not exclude any solutions.|

`FRONTIER` §4 preflight: 1–3,14–15 as above; 4,8–10,17 the divisor is an actual arithmetic promise, not inferred from signs; 5–7,16 no average, asymptotic or transfer of a thin-family result; 11–13,18–19 no signed or local-global recovery; §§1–2 require only DOR, §4 obtains `IOpen`, no model of `IE₁` with ES failure is asserted. Compare `notes/z84/IE1_ALGO.md` §4 (lattice tests), z108 `COMPLEX` §9 (a genus test is not a payment). All inputs below refer to main `022a2180d8b8184b7e13393b710ad13ca3dc8871`; proofs, not censuses. No external priority claim.

## 1. Two specializations, not one Pell orbit

**Theorem.** Take any fixed finite positive number of the linked runs of `notes/z108/ENERGY.md` §7, with the §2 terminal convention, using the canonical modulus `2bA+1` throughout. There is a DOR extension `R` of a signed true-arithmetic model `B`, at an infinite `B`-prime `n≡1 (840)` with `11∣X`, `X=(n+3)/4`, in which `nR` remains prime but there is a failed zero of the compiled energy. The fraction field has exactly the same description as in §9 there (purely transcendental over the product-of-curves function field). This works at **any** such `B,n` with the honest old initial choices there; existence follows by Dirichlet and compactness. At the single false `2^5` per run it works simultaneously for **any** choices in `B` allowed by §3:

```
   M odd,     A ≤ M ≤ 4A+1,     M ≤ c < 2M,      4c ≡ 5 mod M.
```

This means any fixed choices or the allowed existential ones with the other honest calls as in §9; not choices made as functions of the new Pell coordinates, or additional tests on the reply. In particular no restriction on `ord_M(2)` occurs. For general `b` the relation only gives `2b(c−1)≡(b−1)² mod M`; we do **not** infer coprimality there.

*Proof.* Write `H=c−1`, `D=c²−1`, `L=MH`. At `b=2`, `4H≡1 mod M`, so `M,H` are comaximal. Work on `x²−Dy²=1`. For the two residues `(r_x,r_y)` modulo `L` in `ENERGY` §9 prescribe by CRT

* modulo `H`, the honest fifth power `(c+√D)^5` in the two coordinates;
* modulo `M`, the point `(−1,0)`.

Thus `x≡1, y≡5 mod H` (with `5<H`), but `x+(2−c)y≡−1 mod M`. The returned number is `M−1>t` since `t⁴≤A−2`. Both choices are actual points over `B`, **separately**. A common point of the integral Pell orbit is neither sought nor used. This bypasses even the `2^H≡1 mod M` cases of `data/z108/xreview/REVIEW_ENERGY_R2_OPUS.md` §3. In that case **no nonnegative `B`-Pell point** carries the two residues: its index `r` would be `5 mod H`, giving evaluation `2^r≡32`, not `−1` since `M>33` here (`ENERGY` §3 by transfer). Thus the extension violates a universal statement true in `B` with these parameters (nonexistence of such a point with the indicated quotient witnesses). It is only a DOR extension, not an elementary extension.

Use exactly the `ENERGY` §§8–9 construction with these residues. To make clear which hypotheses need rechecking: the scales `Z_j` lie just above the power cut of the largest honest `A_j`, separated successively by all standard powers, all below `n` even after fixed powers. All `M,H,L,D` and reduced residues belong to the cut. Use `(x,y)=((Z_j+1/Z_j)/2,(Z_j−1/Z_j)/(2√D))`; generate over `B` by `(x−r_x)/L,(y−r_y)/L` at each link and the two independent primitive frames there, not by formal inverses of large heights. The order and frames meet `1<x<n, 0<y<n` and the actual height bracket independently of the shifts. Quotients for the stated congruences are in this ring by the shifts and the old CRT data.

For **nonconstant** expressions the §9 gap proof applies unchanged: the new shifts are integral scalars, the cut denominator bound and the simultaneous radical-conjugation/Laurent-inversion symmetry persist before substituting the frame scales. The positive-top-weight lemma for the two frames is exactly §8; generic bounded residues of the curve and frame parameters prevent cancellation after scaling. These steps do not specialize at an old Pell point. For **constant** expressions replace the last specialization in §9 by the following argument.

In the independent conic and frame charts specialize each frame pair at old rational points with primitive integral frames and rows as there. For each conic independently choose either of the two specified old points. In the first case the two shifted generators lie in `B[1/M]`, in the second in `B[1/H]`. The specializations are algebraic, not ordered; the negative point is allowed. Consequently every constant lies in `B[1/d]` for **each** product `d=∏_j d_j` with `d_j∈{M_j,H_j}`. Indeed specialization fixes the constant in the coefficient field and yields the indicated value. These localizations intersect in `B`: take a common standard exponent `e` clearing each such denominator to `d^e`; the `d^e` generate the unit ideal by multiplying Bézout identities for the pairs `M_j^e,H_j^e`. No coprimality **between** links is required. This completes discreteness.

The §9 prime proof also uses no common specialization. All `0<L_j<n` are already units modulo `n` in `B`. After inverting their product the shifted conic generators give precisely the unshifted conic algebras. Reduction modulo `n` therefore gives the same geometrically integral product over the characteristic-zero field `B/nB` as in §9, including the independent frame subalgebras. The fraction field is unchanged by the shifts as well.

Take the left cutoff test `1^4` and all remaining certificates at `m=i=1,z=0` honestly in `B` (including brackets and root lock). The exceptional right test is now `M−1>t`, so every run has the failed endpoint. `ENERGY` §2 makes these endpoints a failed zero, not merely an invalid execution trace. The input already has a positive triple in `B` by `11∣X`. ∎

Sanity replay (CRT identities only, not a check of the DOR argument):

```
ulimit -v 900000; timeout 60 uv run --offline --no-project python -B - <<'PY'
for M in range(9,80000,2):
 c=M+5*pow(4,-1,M)%M; H=c-1; D=c*c-1
 x,y=1,0
 for _ in range(5): x,y=c*x+D*y,x+c*y
 a=x+H*((-1-x)*4%M); b=y+H*(-y*4%M)
 assert (a%H,b%H,(a+(2-c)*b)%M,(a*a-D*b*b)%(M*H))==(1,5,M-1,1)
print('ok')
PY
```

## 2. A cofinite ordinary-prime insertion lemma

Work in signed discretely ordered rings (`DOR`: ordered commutative rings with 1 least positive). “Prime” for a positive element means its principal ideal is a nonzero proper prime ideal; no field quotient assumed. “Infinite” means above each ordinary integer. This section is independent of §1 and uses no induction axiom of the ring.

**Lemma.** Let `p=24h+1` be an infinite prime of a DOR `R`. Mark any **finite** tuple `z` of its elements. Put `X=(p+3)/4=6h+1`. There is a finite exceptional set of ordinary primes, depending on the marked data, with this property. For **any** assignment of ordinary positive exponents `e(q)` outside that set there is a DOR `A⊆Frac R` (induced order) containing `p,h,z` such that:

1. `pA` is prime;
2. for **every** ordinary prime `q` outside the exceptional set, simultaneously, `q^{e(q)}∣X` in `A` and `A/qA` is a finite field (degree over `𝔽_q` bounded independently of `q` and the exponents).

In particular the entire open diagram of the marked tuple is unchanged. The new ring need **not** contain `R`; it retains all integer-polynomial equations and comparisons on the tuple, not all old divisibilities, which would generally make this false. We can make `qA` maximal, but not demand that its residue field be exactly `𝔽_q` in this proof.

*Proof.* Take `S=ℤ[p,h,z]⊆R`, `K=Frac S`. The element `X` is a nonunit of `S_ℚ=S⊗ℚ`: otherwise `Xa=b` for `a∈S`, `b` a nonzero ordinary integer, impossible since `X` is infinite and `|a|≥1`. This is the use of the ordering at the geometric step.

**A single number-field centre.** Let `V` be the normalization of `Spec S_ℚ`, an integral affine variety of finite type over `ℚ` with field `K`. By lying over, `X` still has a zero there. A minimal prime over `X` has height one by the principal ideal theorem. At that prime `V` is regular by normality, hence smooth over `ℚ` (perfect field). The smooth locus is open, so the part of `X=0` in it contains a closed point `a`, with residue a number field `L`. We do not need the **divisor** to be smooth or reduced, or `a` to be rational. These uses are the standard finiteness of normalization for affine varieties over a field, regularity in codimension one, and the closed-point theorem for varieties.

**Valuations.** Exclude `2,3`, the finitely many ordinary primes ramifying in `L`, and the primes under denominators of the values at `a` of the finite generators of `S`. For each remaining `q` take a place `v` of `L` above `q` and view `a` as an `L_v`-point. In a sufficiently small `q`-adic neighborhood all the generators are integral, and `X` is in `q^{e(q)} O_v` since it vanishes at `a`. There is an embedding `K↪L_v` by evaluation **near** this point, not at `a` itself:

* At the smooth point choose `r=dim V` functions defined over `ℚ` giving étale coordinates on a neighborhood (choose a basis of differentials among affine generators; the residue extension is separable). The nonarchimedean inverse function theorem, equivalently the local analytic inverse for an étale map over a finite extension of `ℚ_q`, gives an open coordinate box in `L_v^r` lifting within the indicated neighborhood.
* Choose the coordinates successively algebraically independent over `ℚ` there, possible by countability of each intervening algebraic closure inside `L_v` and uncountability of every ball. The kernel of evaluation on the affine algebra is zero: a nonzero prime in a finite-type domain over a field would drop transcendence degree below `r`. This gives the embedding.

Thus on `K` there is an integer-valued valuation `w_q` with `w_q(q)=1` by unramifiedness, `w_q(S)≥0`, `w_q(X)≥e(q)`, and `w_q(p)=0` since `p=4X−3`. It is zero at other ordinary primes. Its residue field embeds in that of `L_v` of degree at most `[L:ℚ]`. Choose these embeddings independently for each `q`; the ordering is still the original ordering of `K`. This is not a simultaneous approximation assertion for a single point over a number field.

**Preserve the input prime.** The naive restriction to `S` need not keep `p` prime. Instead take `T=S[1/p]∩R`. If `a∈T∩pR` then `a/p∈S[1/p]∩R`, so `T∩pR=pT` and this ideal is prime. All the `w_q` are nonnegative on `T` because `w_q(p)=0`. Let `P` denote the set of nonexcluded ordinary primes, and set

```
              D=T[1/q : q∈P],       A=D ∩ ⋂_{q∈P} O_{w_q}   in K.
```

All marked elements are retained. The ideal `pD` is proper prime: no product of ordinary primes can belong to `pT` by size. Since every `w_q(p)=0`, `pD∩A=pA`, proving 1. This is a contraction **after** the saturation step.

The order on `A` is discrete. A bounded element (bounded in absolute value by some ordinary integer) has an ordinary positive multiple supported on `P` lying in `T`, necessarily an ordinary integer since `T⊆R`. It is therefore rational, with reduced denominator supported on `P`; nonnegativity at the `w_q` makes the denominator one. Finally `X/q^{e(q)}∈A` for each `q∈P`. Reduction via `w_q` on `A` has kernel `qA`: any element of positive valuation can be divided by `q` in `D` and remains nonnegative at all the valuations, using integrality of `w_q` and `w_q(q)=1`. The image is a unital subring of a finite field, hence a field. This proves 2. ∎

**Why the residue caveat matters.** For example if the marked data include `z²+3=Xu`, then after insertion `−3` has a square root modulo every inserted `q`, even `q≡2 (3)`. For those odd `q` this forces a residue extension, not a contradiction. Nor is the inserted `q` necessarily a divisor of `X` in any preassigned arithmetic submodel. The lemma does not promise that `A` satisfies division, Bézout or `U`.

## 3. Finite or all, and the IE₁ quantifiers

Use the single-input box codes of `notes/z105/CLOSURE.md` §§24–25: fixed ordinary dimension, nonnegative box bounds and coefficients given by integer polynomials in `n` (coefficients may be signed), state degree ≤5, one designated triple of readings affine within the selected block. Use the actual coordinate-unit neighbors; success means a positive ES triple with the standard polynomial bounds there. No input other than `n` is supplied. The transfer below works for **any** fixed open check on the whole finite tuple: bounds, allowed-unit-neighbor implications, selector and failure of the three readings are just such a check. No asserted bad state has to be the output of an executed walk.

**Finite-or-all theorem.** For a fixed code `E` let `G(E)` consist of the ordinary primes `q>3`, `q≡2 (3)` such that

> In every DOR, at every infinite prime `p=24h+1` with `q∣X=6h+1`, **every** local minimum of `E(p)` succeeds.

Then either `G(E)` is finite or `E` succeeds at every local minimum at **all** infinite primes `1 mod 24` in every DOR (so `G(E)` is the entire set). The implication still holds if each test requires also `q` to be prime in that ring, even with finite field quotient, and `q^{e(q)}∣X` for any prescribed ordinary exponents. Indeed, given a violating prime and minimum for the unrestricted branch, mark that minimum in §2. It remains a violating minimum in `A` with the **same prime input**, now failing the tests simultaneously at all but finitely many `q`. There is no need to test whether a prime divisor can be found from `p` by a circuit. For an inserted inert `q`, the triple `(X,u p X/q,u p X)` with `u=(q+1)/3` actually works in `A`; failure concerns the **designated readings** only.

For the basic condition in the display, “at every infinite prime” is equivalent, by compactness for each `q`, to “at every prime above some ordinary cutoff `N_q`” in every DOR. Indeed primality of the element is first-order here and failure is a finite tuple test. With the whole finite-or-all conclusion the cutoff can be made uniform and the factor condition removed on this branch, by the same compactness argument. No estimate for it follows. We do not use compactness on the extra, external requirement of finite field quotient.

**Corollary (exact provability comparison).** Fix **any** unbounded set `Λ` of ordinary primes `q>3`, `q≡2 (3)`. The following are equivalent:

1. There exists **one** code `E` as above such that `Λ⊆G(E)`.
2. There exists **one** such code succeeding in all DORs at all minima at infinite primes `1 mod 24` without any factor guard.
3. For **some ordinary numeral** `N`, `IE₁` proves: at every `n>N`, `n≥2`, either `n` has a proper nontrivial factorization or `ES(n)` holds. Equivalently `U` or `IE₁⁻` proves that sentence for some such numeral.

The same equivalence holds with “there is some unbounded `Λ`” in 1. `IE₁⊢ES` implies 3; no converse is asserted, nor any interchange of the existential numeral with the proof predicate. The equivalence `2⇔3` adapts the pointed criterion of z105 `CLOSURE` §§22,25 (there with `1 mod 840` and cutoff escapes). The new implication is `1⇒2` via §2.

*Proof.* `1⇒2` is the theorem. For `2⇒3`, otherwise, for arbitrarily large ordinary lower bounds there are models of `IE₁` with an irreducible above that bound failing ES. By compactness take one such model with an infinite failing irreducible `p`. In its signed ring `p` is prime by Bézout (z80 `IE1_SPLIT` §7, z83 `IE1_DECIDER` §10). It is `1 mod 24`: division and the identities in z108 `ENERGY` §4 suffice. Indeed `p` is prime to 6, `3 mod 4` gives the usual split after `(p+1)/4`, and at `1 mod 4`, even `X` or `X≡2 (3)` pays by the displayed triple with `q` replaced by `2` or `X`. The remaining odd `X≡1 (3)` gives the claim. By z105 `CLOSURE` §24, (L5) holds in every `U`-model, and `U⊆IE₁`. Hence this model supplies a local minimum of `E(p)`, contradicting 2. No induction in the new ring of §2 is required.

For `3⇒1`, the fixed-cutoff statement is `∀E₁` after bounding both factor slots by `n`, sorting and bounding the ES slots by `2(n+1)^4`, and using dummy answers outside the guard. Use z83 `IE1_DECIDER` §10 for conservation and z105 `CLOSURE` §§19–25 for compilation. This gives one code every minimum of which in every DOR reads out the required disjunction with witnesses. Keep the three ES slots as designated readings; on any prime above the cutoff the factor branch is impossible. This proves 1 even simultaneously for all `q`. ∎

**Distinctions.** An ordinary-prime progression here is indexed by an ordinary `q`; the tested input `p` is **not** required to be ordinary. Each fixed `q` alone, and any fixed finite list, is easy by divisions with certified remainders and the explicit triple. If instead `q` and `X/q` are supplied to a program, the triple itself works uniformly (supply or certify `(q+1)/3`); proving such an implication in `U` does not give the one-input code in 1. Nor does `∀q ∃E_q` give `∃E ∀q`. The comparison applies to a naked growing divisor promise over arbitrary DORs whenever it includes every fixed `q∈Λ` at infinite inputs. It does **not** apply to a test restricted to ordinary arithmetic, a specified old `B` containing `p`, or `U`-models only. In particular it does not contradict the restricted positive result of z108 `ENERGY` §7. It is not a proof of either alternative for the existence of the desired energy.

## 4. R2: keep division by ordinary integers, even open induction

Now a **ℤ-ring** means a DOR admitting quotient and remainder by every positive ordinary integer. Equivalently `R/ℓR=𝔽_ℓ` for every ordinary prime `ℓ` (iterate divisions). §2 can lose this property. Here is a different transfer, using the prime guard **positively** in the geometry.

**Theorem.** Let `p=24h+1` be an infinite prime of a ℤ-ring `R`, and mark any finite tuple `z` in `R`. For every sufficiently large ordinary prime `k≡3 (4)` there is a set `C_k` of ordinary primes `q>3`, `q≡−1 (k)`, of relative natural density at least `c>0` within that progression. The threshold and `c` can depend on the marked input, **not** on `k`. For any assignment of **distinct** primes `q` to windows `k` with `q∈C_k` (one window per assigned prime, possibly many primes per window), there is a countable model of `IOpen` in signed presentation containing the marked `p,h,z` with their full open diagram, `p` still prime, and

```
                  q^j ∣ p+k    for every ordinary j≥1
```

at every assigned pair. In particular one may take all `q∈C_k` for a single k; alternatively one may assign infinitely many distinct q per window simultaneously. The `k≡3 (4)` restriction is for the payments in §5. There is no assertion that the resulting model extends `R`. The proof uses resolution only in characteristic zero. It does not need a simultaneous prime-values conjecture.

### 4.1. A local parameter at zero

Take `S=ℤ[p,h,z]` as in §2. We need specializations of `S_ℚ` near `p=0` unramified in the `p` direction. It is not enough to normalize and find some smooth point as in §2: the function `p` itself might vanish to high order there.

Localize `R` at the prime `pR`, obtaining `B` with maximal ideal `pB`. Put `J=⋂_{j≥1} p^j B` (ordinary j). Every element outside `J` is a unit times a unique power of `p`, by taking the last divisibility and using locality. Thus `J` is prime, and `B/J` is a DVR with uniformizer `p` (the same descriptions persist for nonzero images; a nonzero ideal is generated by a member of least order). Ordinary nonzero integers are units in `B` by size. Take the image `S₀` of `S_ℚ` in this DVR, and `V₀=Spec S₀`. The map need not be injective. On `Frac S₀` the restricted valuation has group `ℤ`, since `p` has value one. Write `W` for its valuation ring. This step requires neither Bézout nor finite generation of `R`.

Take a proper birational resolution `V→V₀` with `V` smooth integral over `ℚ` (Hironaka). The generic point lifts, so `Spec W→V₀` lifts by properness. At the centre of its closed point, `p` vanishes but cannot lie in the square of the maximal ideal: that would give valuation ≥2. Consequently `dp` is nonzero in the cotangent space of `V/ℚ` there. Here one uses the injection of the local maximal ideal modulo its square into the fibre of differentials on a smooth variety over a perfect field (equivalently the conormal exact sequence and the dimensions at a possibly nonclosed point). Thus the morphism `p:V→𝔸¹` is smooth there (smoothness criterion, EGA IV 17.11.1, cited via the R2 review). As in §2 take a **closed** point `a` over `p=0` in that open locus; let `L` be its number field.

### 4.2. Varying the gap without paying a density loss

Near `a` take étale coordinates `(p,t₂,…,t_r)` over `ℚ`, `r=dim V`, by completing `dp` to a basis. Over `L` cut by `t_i=t_i(a)` for `i≥2` on this chart. This gives a finite-type curve `Y/L` étale over the `p`-line with an `L`-point at 0. We only need an affine neighborhood of that point. The degrees over `L` of points over any `L`-value of `p` are bounded by a fixed `d`: the morphism is quasi-finite and separated, hence factors as an open immersion into a finite morphism by Zariski's main theorem; bound the size of a fibre algebra by the number of module generators over `L[p]`.

For every sufficiently large ordinary prime `k`, take a place `v∣k` of `L`, unramified. The chart at the given point is étale also integrally outside a fixed finite set: in an affine presentation at the point take a standard étale/Jacobian presentation, clearing denominators of the equations, the point, and the inverses of all nonvanishing chart and Jacobian tests. Thus over `O_v`, changing the target `p=0` to `p=−k` admits a lift near the point by Hensel's lemma (same target modulo the maximal ideal). This yields an algebraic point over `p=−k`, with residue field `L⊆L_k⊆L_v` and `[L_k:L]≤d` by the finite fibre bound. In particular there is a place of `L_k` unramified over `k`. The composite through `V₀` now gives

```
              ψ_k : S_ℚ[1/p] → L_k,        p ↦ −k.
```

The sign at this specialization is unrelated to the order in `R`.

**Chebotarev step.** In a finite Galois closure `M/ℚ` containing `L_k,ζ_k`, take `G=Gal(M/ℚ)`, `H=Gal(M/L_k)` and cyclotomic projection `χ:G→(ℤ/k)^×`. At a place above the chosen unramified place, inertia fixes `L_k` pointwise (it lies locally in the maximal unramified extension). It maps onto `(ℤ/k)^×` because `ℚ_k(ζ_k)` is totally ramified of degree `k−1`. Thus `χ(H)` is the full group. Take the conjugacy closure of

```
                    H ∩ χ⁻¹(−1).
```

This union is inside `χ⁻¹(−1)` and has size at least `|H|/(k−1)`. By Chebotarev its unramified primes have relative natural density at least `1/[L_k:ℚ]≥1/(d [L:ℚ])` among primes `q≡−1 (k)`. At such `q` choose a place at which Frobenius lies in `H`. The decomposition group then fixes `L_k`, giving an embedding `L_k→ℚ_q`. Remove `q≤3` and the finite set under denominators of the `ψ_k`-images of the generators of `S`. This gives the asserted `C_k` (only the density lower bound is uniform in k, not a Chebotarev error estimate) and for each assigned prime a homomorphism

```
          φ_q : S_ℚ[1/p] → ℚ_q,     φ_q(S)⊆ℤ_q,    φ_q(p)=−k∈ℤ_q^×.
```

The map is **not** an embedding. Its kernel is useful here: it kills `p+k` exactly.

### 4.3. Reassigning residues

Let `P` be the set of assigned primes. Form

```
       T=S_ℚ[1/p]∩R,   D=T[1/q:q∈P],   A={a∈D : φ_q(a)∈ℤ_q for all q∈P}.
```

Unlike §2, `T` is saturated in `R` also for division by ordinary integers, so it is a ℤ-ring: subtract the ordinary residue in `R` and divide. `T∩pR=pT` and `pD` remains prime by the same saturation and size argument as in §2. The maps are defined on `D`; `pD∩A=pA` since the images of `p` are units. All marked elements lie in `A`. The finite elements of `D` are rationals with denominators supported on `P`; the local integrality tests reduce them in `A` to ordinary integers. For `q∈P` reduction by `φ_q` gives `A/qA=𝔽_q` since every element mapping to `qℤ_q` can be divided by q in `D` while retaining all tests. For `ℓ∉P` an ordinary prime, `D/ℓD=𝔽_ℓ` by localization from `T`, and `ℓD∩A=ℓA` since `ℓ` is a unit at the assigned places. Thus `A` is a countable ℤ-ring. Finally `(p+k)/q^j∈D` passes every assigned test: at `q` its numerator maps to zero, elsewhere the denominator is a unit. The order and all open comparisons are those of `Frac S`.

### 4.4. Completing floors without changing the prime

For clarity, the following is the standard free-floor argument (`LOGIC_BEZOUT.md` stage F, there crediting Berarducci–Otero/Wilkie), with no UFD or normality requirement. At a countable ℤ-ring stage `C` starting with `A`, let `C_ℚ=C⊗ℚ`. Its bounded elements are rationals, and each element is within finite distance of `C` by ordinary division. For `α` in the real closure of `Frac C`, if already within finite distance of `C_ℚ` it therefore has a floor in `C` (a finite difference has an ordinary integer floor). Otherwise adjoin `b=α+τ` for bounded `τ` of fresh transcendental residue over the natural archimedean residue field of that countable real closure. This is possible in an ordered extension by realizing the cut of a real transcendental over the old countable residue field. Then `b` is transcendental over `Frac C`. Use the stage

```
                        C' = C + b C_ℚ[b].
```

No positive-degree polynomial in `b` with coefficients in `C_ℚ` is bounded: if bounded, all its Taylor coefficients in `τ` are bounded by the fresh-residue test (scale by the largest coefficient and reduce). For degree `i>0` its leading coefficient `a_i` is then nonzero rational, and `i a_i α+a_{i−1}` bounded contradicts the choice of `α`. Thus `C'` is discrete. It is a ℤ-ring by ordinary division on the constant term. The prime `p` persists: `p C_ℚ[b]` is prime by localization and contracts to `pC'`, by checking the constant coefficient via `p C_ℚ∩C=pC` and dividing all other coefficients in `C_ℚ`. The new `b` is within bounded distance of `α`.

Dovetail these requests over successive countable stages. Every real-closure target over the union occurs over some stage (take compatible ordered real closures), so the union satisfies `IOpen` by Shepherdson's criterion. Primality persists by contraction; all the specified divisibilities and open tests persist too. This proves the theorem. ∎

## 5. R2: the exact test over IOpen

For a fixed code `E` as in §3 and each ordinary prime `k≡3 (4)` let `G_k(E)` consist of the ordinary primes `q>3`, `q≡−1 (k)`, for which

> In every `IOpen` model, at every infinite prime `p≡1 (24)` with `q∣p+k`, every local minimum of `E(p)` succeeds.

These are true payments: `X_k=(p+k)/4`, `u=(q+1)/k`, and `(X_k,u p X_k/q,u p X_k)` works since `q∣X_k` by oddness of `q`. They are not a sign or genus substitute. No assertion of existence of the minimum in an arbitrary `IOpen` model is needed. Write `g_k` for the relative **upper** natural density of `G_k(E)` within the progression of primes `−1 mod k`.

**Dichotomy.** Either `E` succeeds at all minima at **every** infinite prime `1 mod 24` in **all ℤ-rings**, or there exists `c>0` such that `g_k≤1−c` for all sufficiently large prime `k≡3 (4)`. Indeed any counterexample in a ℤ-ring transfers by §4 to a counterexample in `IOpen` at every `q∈C_k` for all large k. All `IOpen` models are ℤ-rings; conversely, unrestricted validity on this branch in `IOpen` implies validity in all ℤ-rings by transferring a violating tuple via §§4.3–4.4 with `P=∅` (no geometry needed). Thus for this very code `limsup_{k→∞} g_k=1` along these k is equivalent to unrestricted success on this branch over ℤ-rings, or over `IOpen`. In particular demanding success even on sets of relative density one of these `q` for each of an unbounded set of k suffices. One may require all ordinary powers in the divisibility guard, by §4. This density is in the **test moduli**, not in the inputs `p`.

By the two implications in §3 (use `IE₁⊇IOpen` for `2⇒3`, DOR validity from compilation for `3⇒1`), existence of one `E` with that limsup property is again equivalent to **some ordinary fixed-cutoff prime-tail proof in `IE₁`**. This changes neither the supplied-witness nor the fixed-submodel distinctions of §3.

**Why change the window?** Already the open condition `X=z²+3` can accompany an infinite prime `p=4X−3=4z²+9≡1 (24)` in a ℤ-ring and rules out **every** inserted inert `q>3` at `k=3` there. For instance order `ℚ[z]` at positive infinity; take its subring of polynomials integral at the evaluations `z=2` in `ℚ₂,ℚ₃` and `z=0` in every other `ℚ_ℓ`. This is a ℤ-ring: bounded constants integral everywhere are integers and each residue evaluation modulo `ℓ` has kernel `ℓ` times the ring by division. The displayed `p` is a unit at every evaluation, so the prime ideal it generates in `ℚ[z]` (irreducible quadratic) contracts to its principal ideal in the subring. Also `(p−1)/24` belongs by those evaluations. The free floors keep this diagram in `IOpen`. This example limits transfer of an arbitrary marked tuple, not the set of possible successful codes. F1–F4 of §0 still apply: no standard strict solution on a square, no numerator-eight or restricted-line implication. A code passing the density test **would** give prime-tail ES; no such code is established here.
