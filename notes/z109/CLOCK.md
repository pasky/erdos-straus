# CLOCK — what the modulus and the small-divisor promise can enforce

## 0. Result

Result: For one code reading only n, all-minima success over DORs at infinite primes on any unbounded set of the standard small-factor progressions is already as strong as on the entire `1 mod 24` branch; existence of such a code is equivalent to fixed-cutoff prime-tail ES provability in IE₁.            Label: PROVED (rel. §§2–3 inputs; §1 separately rel. z108 `ENERGY` §§2–5,7–9 incl. primitive frame and gap lemmas and z105 `CLOSURE` §§19–25)
Scope: A transfer of bad local minima, **not** their existence for arbitrary codes. No ES or IE₁ decision. No advice, no promise relative to a fixed arithmetic submodel, no assertion confined to ordinary inputs. Separately §1 defeats all the finite `ENERGY` §7 linkages even with canonical modulus.
Review: none
Triage: BARRIER-BROAD (proposed; §1 METHOD-CX)
STATUS delta: none

|Screen (`data/z58/screens`)|Application|
|---|---|
|F1 odd squares|No strict Type II extracted there. The small-factor exit uses `4X=n+3`, `d≡2 (3)`, `d∣X`: at an ordinary square `1 mod 24` an inert prime factor of such a `d` would have `−3` square, impossible. Nonstandard DORs need not satisfy this implication.|
|F2 C-even / numerator 8|No transfer of that exit to 8, no inference at 131, 241 or the twelve C-even zeros.|
|F3 composite zeros|Full positive solutions only; no `(★)` implication at any of the 285 composites.|
|F4 restricted primes|No nonvanishing claim on the 14 `(★)` or 38 restricted-line zeros; a failed reading at an infinite prime need not exclude any solutions.|

`FRONTIER` §4 preflight: 1–3,14–15 as above; 4,8–10,17 the divisor is an actual arithmetic promise, not inferred from signs; 5–7,16 no average, asymptotic or transfer of a thin-family result; 11–13,18–19 no signed or local-global recovery, no model of induction asserted for the extension. Compare `notes/z84/IE1_ALGO.md` §4 (lattice tests), z108 `COMPLEX` §9 (a genus test is not a payment). All inputs below refer to main `022a2180d8b8184b7e13393b710ad13ca3dc8871`; proofs, not censuses. No external priority claim.

## 1. Two specializations, not one Pell orbit

**Theorem.** Take any fixed finite positive number of the linked runs of `notes/z108/ENERGY.md` §7, with the §2 terminal convention, using the canonical modulus `2bA+1` throughout. There is a DOR extension `R` of a signed true-arithmetic model `B`, at an infinite `B`-prime `n≡1 (840)` with `11∣X`, `X=(n+3)/4`, in which `nR` remains prime but there is a failed zero of the compiled energy. The fraction field has exactly the same description as in §9 there (purely transcendental over the product-of-curves function field). This works at **any** such `B,n` with the honest old initial choices there; existence follows by Dirichlet and compactness. At the single false `2^5` per run it works simultaneously for **any** choices in `B` allowed by §3:

```
   M odd,     A ≤ M ≤ 4A+1,     M ≤ c < 2M,      4c ≡ 5 mod M.
```

This means any fixed choices or the allowed existential ones with the other honest calls as in §9; not choices made as functions of the new Pell coordinates, or additional tests on the reply. In particular no restriction on `ord_M(2)` occurs. For general `b` the relation only gives `2b(c−1)≡(b−1)² mod M`; we do **not** infer coprimality there.

*Proof.* Write `H=c−1`, `D=c²−1`, `L=MH`. At `b=2`, `4H≡1 mod M`, so `M,H` are comaximal. Work on `x²−Dy²=1`. For the two residues `(r_x,r_y)` modulo `L` in `ENERGY` §9 prescribe by CRT

* modulo `H`, the honest fifth power `(c+√D)^5` in the two coordinates;
* modulo `M`, the point `(−1,0)`.

Thus `x≡1, y≡5 mod H` (with `5<H`), but `x+(2−c)y≡−1 mod M`. The returned number is `M−1>t` since `t⁴≤A−2`. Both choices are actual points over `B`, **separately**. A common point of the integral Pell orbit is neither sought nor used. This bypasses even the `2^H≡1 mod M` cases of `data/z108/xreview/REVIEW_ENERGY_R2_OPUS.md` §3.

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

The same equivalence holds with “there is some unbounded `Λ`” in 1. There is no assertion about interchanging the existential numeral with the proof predicate, or about a cutoff-free proof.

*Proof.* `1⇒2` is the theorem. For `2⇒3`, otherwise, for arbitrarily large ordinary lower bounds there are models of `IE₁` with an irreducible above that bound failing ES. By compactness take one such model with an infinite failing irreducible `p`. In its signed ring `p` is prime by Bézout (z80 `IE1_SPLIT` §7, z83 `IE1_DECIDER` §10). It is `1 mod 24`: division and the identities in z108 `ENERGY` §4 suffice. Indeed `p` is prime to 6, `3 mod 4` gives the usual split after `(p+1)/4`, and at `1 mod 4`, even `X` or `X≡2 (3)` pays by the displayed triple with `q` replaced by `2` or `X`. The remaining odd `X≡1 (3)` gives the claim. `IE₁` supplies a local minimum of `E(p)` by the z105 §24 theorem, contradicting 2. No induction in the new ring of §2 is required.

For `3⇒1`, the fixed-cutoff statement is `∀E₁` after bounding both factor slots by `n`, sorting and bounding the ES slots by `2(n+1)^4`, and using dummy answers outside the guard. Use z83 `IE1_DECIDER` §10 for conservation and z105 `CLOSURE` §§19–25 for compilation. This gives one code every minimum of which in every DOR reads out the required disjunction with witnesses. Keep the three ES slots as designated readings; on any prime above the cutoff the factor branch is impossible. This proves 1 even simultaneously for all `q`. ∎

**Distinctions.** An ordinary-prime progression here is indexed by an ordinary `q`; the tested input `p` is **not** required to be ordinary. Each fixed `q` alone, and any fixed finite list, is easy by divisions with certified remainders and the explicit triple. If instead `q` and `X/q` are supplied to a program, the triple itself works uniformly (supply or certify `(q+1)/3`); proving such an implication in `U` does not give the one-input code in 1. Nor does `∀q ∃E_q` give `∃E ∀q`. The comparison applies to a naked growing divisor promise over arbitrary DORs whenever it includes every fixed `q∈Λ` at infinite inputs. It does **not** apply to a test restricted to ordinary arithmetic, a specified old `B` containing `p`, or `U`-models only. In particular it does not contradict the restricted positive result of z108 `ENERGY` §7. It is not a proof of either alternative for the existence of the desired energy.
