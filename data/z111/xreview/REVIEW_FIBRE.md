# z111 hostile cross-lab audit: FIBRE

Reviewer: Claude (Opus), lane RFIBRE, branch `side-agent/z111-rfibre`. Author: Astra (director pin).
Reviewed: `f5af19b6b56b1881d416acb2847787ea78e63aa8:notes/z111/FIBRE.md` (first pin), and **final author SHA `6e327479effd38df2fe55727957fc493409459a5`** (diff checked on paper; no further scripts at the director's request). The only diff since `0421c518d` is this note.

## Final verdict (6e327479e): ACCEPT

The diff `f5af19b6..6e327479` (3 lines, `notes/z111/FIBRE.md` only) closes all three minor items below, and adds no other mathematics:
* (a) The §0 scope now restricts the finite-menu test to `J+(h)=R` (§4). §4 adds the correct alternative: in characteristic 0, a collision requires either a root of f or `√(1+4ℓ²)` for some ordinary `ℓ|h`. If `J+(h)≠R`, then J lies in some `ℓR` with `ℓ|h`, and the retained-cofactor lemma applies.
* (b) The inputs now state that Bézout and (Sep) transfer from IE₁⁻ to U by z83 §10, as ∀E₁ row versions.
* (c) The scope defines regular as characteristic 0 with ℚ algebraically closed in F.

The main theorem and filter (1) are unchanged from the first pin and remain ACCEPT. Label: PROVED rel. FREY §§1–3 at `b4520216e` (promotion contingent on that pin's own review), z79 Bézout/(Sep), and z83 §10. Triage BARRIER-SCOPED; STATUS delta none. Reviewer remark R-1 below (possible vacuity) stays a limitation, not a defect; the note disclaims existence of J.

## Verdict on the first pin f5af19b6 (history)
Explicit added input, not re-audited: `b4520216e5f79cd004305206146b650d58518a49:notes/z111/FREY.md` §§1–3.
Not read: other reviews, suspended work, the author's scratch.

* **Main theorem: ACCEPT.** For fixed ordinary A/ℚ, signed U-model R, nonzero prime J with `F=Frac(R/J)` regular over ℚ, the map `A(K)→A(F)` is injective. The same holds for curves of positive genus with a rational point, via Abel–Jacobi. Label: PROVED rel. FREY §§1–2 (descent) and §3 (height inequality (2) only), z79 Bézout/(Sep), and z83 §10 conservation.
* **Filter (1) in U: ACCEPT.**
* **§0 finite-menu sentence: REVISE (minor, scope).** It says the weaker test applies to horizontal primes "with new algebraic constants". As proved, it applies only when `J+(h)=R`, which covers all maximal J with characteristic-0 residue field. A characteristic-0 prime `J⊆ℓR` with `ℓ|h` is not covered by f. The note's own §4 lemma shows that `√(1+4ℓ²)∈F` for such J. Fix: either add `X²−(1+4ℓ²)` for `ℓ|h` to the menu, or restrict the sentence to `J+(h)=R`.
* **Citation gap: REVISE (minor).** z79 §8 proves (Sep) for signed IE₁⁻ models, but §4 uses it in a U-model. This is not a mathematical gap: (Sep) with its bounded row certificates is ∀E₁, so z83 §10 conservation transfers it to U. The note should state this.
* **Triage BARRIER-SCOPED, STATUS delta none: agreed.** Promotion depends on FREY §§1–3 at `b4520216e` (or a successor) surviving its own review. No ES or IE₁ decision; nothing is CLAIMED.

## What I checked line by line

1. **Setup (§1).** R is Bézout and its units are ±1, so primitive coordinates are unique up to sign. Every polynomial in the ideal of the spread-out abelian scheme over `ℤ[1/h₀]` vanishes on the generic fibre, so `Q∈𝒜(R[1/h₀])`. When `h₀∉J`, reduction is a group homomorphism. For characteristic-0 F, `R_J⊇ℚ`, so this is just base change of `A/ℚ`. Kernel ⇔ `x_i∈J` for all `i>0`. Correct.
2. **Finite étale descent (§2).** `[2]` is étale over `R[1/h₀]` because `2|h₀`. `T_Q` is a finite étale `A[2]`-torsor. FREY §1 gives an ordinary algebra B over `ℤ[1/h₀]` with `T_Q≅B⊗R[1/h₀]`; the torsor structure is needed only in the 2-power variant, and FREY §2 supplies it. Hermite–Minkowski gives a finite list. A k-point of `T_Q⊗k` is a `ℤ[1/h₀]`-map `B→k`. Since B is normal it is a product of `O_E[1/h₀]`, so the map factors through one factor E. If E is nontrivial, the image of α is a root of its minimal polynomial in k, and the same holds for any subfield. Otherwise the factor gives a section over `ℤ[1/h₀]`, hence `V∈A(R[1/h₀])` with `2V=Q`. V reduces to the chosen k-point, which is the origin because `T_Q⊗k=A[2]_k∋0`. The argument is valid in both residue characteristics, and `q∤h` makes k a field (prime element ⇒ `(q)` maximal by Bézout).
3. **2-power variant.** The Galois image on a torsor lies in `A[2]⋊ρ(G)`, a 2-group. A proper stabilizer lies in an index-2 normal maximal subgroup, which gives a quadratic `ℚ(√d)⊆E` unramified outside `h₀∞`, with d squarefree and supported on `h₀` up to sign. The `X²−d` are distinct and separable. Correct.
4. **Polarized height comparison.** For symmetric L, `[2]^*L≅L⁴` over ℚ by the theorem of the cube and descent of the isomorphism. Projective normality makes `[2]` a tuple of quartic forms with no common zero on A. The Nullstellensatz identity `aX_j^e=Σg_{ij}f_i` holds on A. Primitivity gives `gcd(f_i(V))|a` (use `Σc_jx_j^e=1`), hence `a·H(V)^e ≤ c·H(V)^{e−4}·a·H(Q)`, i.e. `H(V)⁴≤C·H(Q)`. If `H(Q)>C`, then `H(V)<H(Q)`. This is FREY (2) with `q=2` and `T=0`. FREY's rank-zero theorem and Sha hypothesis are not used. Correct.
5. **Small-height exclusion.** Points with `H≤C+1` have ordinary coordinates, hence are ordinary rational points, finitely many. A prime element `q∤h` cannot divide a nonzero ordinary integer all of whose prime factors divide h. For m coprime to h this forces `m=1`, which is trivial. Correct.
6. **Prime step in IE₁.** IE₁ ⇔ IU₁ (with parameters, by the reversal `a−z` trick), and IU₁ ⇒ LE₁ by induction on `∀x≤y¬φ`, so least height is available. The search formula is bounded existential: fixed equations, an open nonzero test, quotient witnesses for `q|x_i`, and a Bézout row with FREY §3's polynomial bound. Primality of q and the root miss stay outside the formula as fixed hypotheses. Starting from the minimal Q, point 2 gives V with `2V=Q≠0`, V is nonzero, reduces to 0 at q, and is lower by point 4. Contradiction. Correct.
7. **Composite step (LE₁).** Take d maximal (least `m−d`). Every `m/d>1` has a least divisor `>1`, which is irreducible and hence prime (Bézout). If `q∤d`, use CRT. If `q|d`, f′(r) is a unit mod q because `Res(f,f′)=af+bf′` and `q∤disc f` (`disc f|h^∞`, `(m,h)=1`). Then `f(r+dt)≡d(s+tf′(r))` mod qd, using `q|d⇒d²≡0`, and `qd|m`. Correct.
8. **∀E₁ transfer.** The hypotheses of (1) are an open guard with input witnesses (primitive row, `x_i=mw_i`, `am+bh=1`). The output is `∃r<m ∃w, |w|≤c(1+m)^{deg f}: f(r)=mw`. Sign-splitting gives ∀E₁ form. IE₁ ⊢ (1) by completeness, so U ⊢ (1) by z83 §10. Correct; the note rightly makes no prime-divisor claim in U.
9. **Horizontal step, arbitrary nonprincipal J (§4).** `g=gcd∈J` by Bézout. Take `e∈J` with `e+rh=1`. (Sep) with `p=e`, `q=h` gives `g=mb` with `(m,h)=(b,e)=1`, so `b∉J` and `m∈J`; then (1) gives a root of f in F. Retained-cofactor lift for `P=ℓx²+x−ℓ`: maximize u. If `ℓ|v`, use CRT (when `ℓ∤u`, with `x≡0` mod ℓ) or Hensel (`P′≡1` mod ℓ) to reach `ℓu|g`, contradicting maximality. If `J⊆ℓR`, then `v∉J`, so `u∈J`, so `√(1+4ℓ²)∈F`, which is irrational. Every maximal ideal containing h is some `ℓR` with `ℓ|h`, since `R/ℓR=𝔽_ℓ`. Hence `J+(h)=R`. Valid for **nonprincipal and nonmaximal** J; it uses no factorization of g. Correct. The lemma actually gives `J⊄ℓR` for every ordinary ℓ, not only `ℓ|h`.
10. **Curves.** Abel–Jacobi with a rational base point is a closed immersion over ℚ for genus ≥1 and commutes with reduction over `R_J⊇ℚ`. Two distinct K-points with equal reduction give a nonzero kernel element. Correct.

## FREY scope check (§§1–3 as input)

FIBRE uses exactly three things from FREY:
* §1: the equivalence of finite étale categories over `R[1/h₀]`;
* §2: the torsor `[2]^{-1}(Q)` and the descent of its torsor structure;
* §3: the height inequality (2) and the Bézout-row bound.

It does **not** use FREY's Selmer injection or (1) (finite Sha), the rank-zero theorem, the z110 UNITS bounded-rule argument (replaced here by LE₁ in IE₁ plus conservation), modularity, or FLT. The note's claim "No modularity or ordinary FLT input" is accurate. Its inherited inputs are FREY §1's (z84 Gram LLL, z110 BRAUER §1, z79 §4 Bézout, regularity of K), plus classical inputs: Hermite–Minkowski, the theorem of the cube, normal generation and the Nullstellensatz.

## Limitations, and reviewer-originated remarks (not author claims; director to route if used)

* **Existence of a regular fibre is open, and the theorem may be vacuous.** The note explicitly makes no existence claim. Reviewer remark (R-1, unproved): suppose U proves the ∀E₁ statement "every odd m factors as `u₁u₂u₃` with `u₁|r₁²+1`, `u₂|r₂²−2`, `u₃|r₃²+2`". This is true in ℕ by multiplicativity of the Legendre symbol. Then no nonzero prime J of a U-model has regular F with `2∉J`. Whether U proves it is unknown to me. The same multiplicativity makes the 2-power-case filter vacuous at ordinary primes whenever −1, 2 and −2 all occur on the menu.
* The hypothesis actually used is weaker than regularity: F has no root of `f·∏_{ℓ|h}(X²−1−4ℓ²)` and contains ℚ.
* "Regular over ℚ" is not defined in the note. The intended meaning (characteristic 0, ℚ algebraically closed in F) should be stated.

## Independent replay (paper proof plus ordinary-ℤ sanity checks)

Scratch: `D/RFIBRE-scratch/replay.py`, ≈1 s, `ulimit -v 4000000`.
* `y²=x³−25x`, `P=(−4,6)`, menu `X²−d` with `d∈{−1,±2,±5,±10}`: for `nP`, `n≤6`, the denominator part prime to 10 always admits a root (5 tests, 0 failures).
* Lift lemma, `ℓ∈{2,3,5}`, `g<800`: a maximal u always leaves `ℓ∤g/u` (0 failures).

These checks exercise only the ordinary-ℤ shadow of the argument. They are not evidence about nonstandard models. Coverage is independent; no author script exists.
