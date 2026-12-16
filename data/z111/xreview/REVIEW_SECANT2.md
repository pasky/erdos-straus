# REVIEW_SECANT2: independent hostile audit of z111 SECANT

Reviewer: Claude (Opus), cross-lab to the Astra author. Single audit, paper only.
Reviewed author pins: `eae52ad69497e9a39a80efb100ee5ae6c3accdcb` (`notes/z111/SECANT.md`, 125 lines, full audit) and **final** `1d88adbce98d017108baedf3ed4e76fbe5bb98f4` (7-line clarification, full diff since eae52ad69 audited; §Final revision below).
Explicit added inputs, checked for **use and scope only** (not re-audited): `CHAB.md` §§1–3 at `a13ad8822fb5305e77537680db23fb71020cde0b`; `FREY.md` §§1–3 at `b4520216e5f79cd004305206146b650d58518a49`; z83 `IE1_DECIDER.md` §§4,10 (Wilmers LE₁ with parameters; `U ⊆ IE₁⁻ ⊆ IE₁`, same `∀E₁` consequences).
Not read: JETS, numeric scripts, other reviews, suspended work.

## Verdict

**ACCEPT** (final pin `1d88adbce98d017108baedf3ed4e76fbe5bb98f4`; also held for `eae52ad6`) as `PROVED rel.` the stated ordinary inputs plus CHAB §§1–3 / FREY §§2–3, internal, with optional editorial points E1–E6 below. No must-fix issue found. No ES or IE₁ consequence; scope line in §0 is accurate. Not a CLAIMED ES result.

## What was checked directly (re-derived, not plausibility)

**§1 set-up.** `d(h)≤r`: every vector `t(Q)/h mod p` with `T(Q)=hV` is a mod-p direction of a nonzero point of depth ≥s, hence (CHAB §3 claim at precision k=1, which covers all nonzero Q with `Q_p∈A_j`, not just `Q_p=0`) lies in the reduction of the saturated lattice `W∩ℤ_p^g`, an r-dimensional 𝔽_p-space. Jet additivity: `m*t − G_{≤n+1}(t⊗1,1⊗t) ∈ J^{n+2}` in the local ring at `(0̄,0̄)` because `O/J^{N}≅ℤ_(p)[x,y]/(x,y)^N` (smooth section); evaluation lands in `h^{n+2}V`. `F([p]D)≡pF(D) mod T(D)^{n+2}` and `F(−Q)≡−F(Q)` follow. `F(Q)∈T(Q)V^g` (no constant term), so normalized columns are in `V^g`.

**§1.1.** Pigeonhole: p multiples of a nonzero relation vector into `(4g)^m<p` boxes (m≤g, p>(4g)^g) gives a nonzero relation with `|c_i|<p/(4g)`. Heights: `[c]*L≅L^{c²}` and `m*L⊗d*L≅L²⊠L²` for symmetric normally generated L give the two bounds; the Segre-row primitivity argument for `H(U+Z)` is correct (needs the (2,2) forms without common zero on A×A, which holds since they represent a morphism). Tree of depth `L=⌈log₂m⌉`: exponent `2^L Σc_i² < 2m·m(p/4g)² ≤ p²/8`. With FREY §3 (2) (T=0, q=p): `H(D) ≤ (CC′)^{1/p²}B^{1/8} ≤ B` above an ordinary threshold. Correct.

**§1.2 step 1.** If `a_i∈phV`, CHAB (2) root D (j≥2) has `T(Q_i)=pT(D)` via CHAB (3) (needs `b/p∈pV`, i.e. j≥2: ok). `b∈hV`, `F(Q_i)/a_i − F(D)/(bu) ∈ b^{n+1}/p·V ⊆ h^nV` since `b∈pV`. Height strictly drops (Q_i nonzero of depth ≥s is above all ordinary thresholds). Minimizer has `a_i∉phV`, so `a_i/h∈V∖pV=V^×` (V local with maximal ideal pV). Correct.

**§1.2 step 2.** `Δ=∏a_i·det(normalized)∉h^{m+n}V`. For a small relation, `t(S)≡Σc_jt(Q_j) mod h²`, `h²∈phV`, so `T(S)⊆phV`, `S=[p]D`, `T(D)⊆hV` (exact ideal comparison). Multilinearity: `pΔ_new = Σ_j c_j det(col i←F(Q_j)) + err`, all `j≠i` terms vanish (repeated column), err ∈ `h^{n+2}·h^{m−1}`; so (2) holds even mod `h^{m+n+1}`. `S=0` is excluded by (2) itself. Since `c_i` is a p-unit and V is a valuation ring, `Δ_newV=(Δ/p)V`. The divisor-search transfer: M (complement of the largest p-prime-free divisor of `|h₁|^{m+n}`) has no divisor >1 prime to p, so `MV=h^{m+n}V`; `gcd(M,N)V=MV+ΔV=ΔV` as `ΔV⊋MV`; p is prime in R (division by the numeral p), so `p|b`; two positive divisors of M generating the same V-ideal are equal (coprime cofactors must be p-units dividing M). Hence `b′=b/p<b`. The conclusion "minimizer columns `t(Q_i)/h` independent mod p" forces `T(Q_i)=hV` and `d(h)≥m`. Correct.

**Transfer.** The proved sentence is `∀(h,B,rows, open violation certificate)[¬open ∨ ∃ bounded independent tuple]`, i.e. `∀E₁`; the argument runs in arbitrary IE₁ models, which are U-models, so CHAB (2) and the height facts are available there; then IE₁ ⊢ it and z83 §10 conservation gives U ⊢ it. Neither `d(h)` nor M is transferred, as the note says; `d(h)` is applied externally in the same U-model. Membership/non-membership in `yV`, pivots, minors-nonzero-mod-p all have bounded certificates polynomial in B (Δ has denominator a power of the p-unit `x₀`'s times ordinary p-units). Same pattern as CHAB §3. Correct.

**§2.** Finiteness of `X(ℚ_p)∩Ω`: `log(Ω)⊆W` (Cartan near 0, then `p^k`-scaling); a functional killing W gives a locally analytic function vanishing on the closed set, an accumulation point forces `ω_W≡0` on a disk, contradiction with `ι*` injective on differentials. Standard and correct. Pair pivots h lie in I. Ramsey: needs only `d(h_pair)≤d(b)` for all pairs, which monochromaticity gives. λ via cofactors on d invertible rows + one extra row (exists since d≤r<g); coefficients are d×d minors of the `v_k`, so `λ∈V^g`; extra-row coefficient is a unit of O, so λ̄≠0. For each pair, (1) with m=d+1, columns `F(Y_k)/a_k=(b/a_k)v_k` (units) and `F(Z)/h` gives exactly `λ(F(Z)/h)∈h^nV`, hence (3). `e` need not be a p-unit anywhere: in O all nonzero rationals are units (and p>2g+1 anyway). Correct.

**§3.** u étale at x̄ (common reduction mod `m_O`, unique because `V/I↪ℤ_p`); diagonal ideal = `(u⊗1−1⊗u)` = pullback of the zero-section ideal under `(P,P′)↦ι(P)−ι(P′)` (ι a monomorphism; Nakayama/unit derivative), so `hO=(u_i−u_j)O`. Jet of `λF(ι(P)−ι(P_i))` equals `f_i` mod `(u−u_i)^{n+1}` in the local ring; evaluation gives (4). Change of centre: `(k−1)`-st u-derivative of the Taylor remainder of `ω/du` lies in `(u−u_i)^{n+1−k}`; so degree-k coefficients about `u_j` differ by `(u_i−u_j)^{n+1−k}`. Induction (5): order-(l−1) DD of `δ_k(U−u_c)^k` is `δ_k h_{k−l+1}(offsets)∈a^{n+1−k}a^{k−l+1}=a^{n+2−l}`; subtract and divide by the endpoint generator of aO. Final: order-l DD of `f_i` about centre `u_i` is `c_{il}+Σ_{k>l}c_{ik}h_{k−l}(offsets)`, so `c_{il}∈m_O` for l=1..2g−1 (n=2g, exponent `n+1−l≥2`), so `ω̄` vanishes to order ≥2g−1 at x̄ > deg K_X=2g−2. Correct. Bound: `|X(K)| ≤ |X(ℚ_p)∩Ω|·(R_{r+1}(2g)−1)`, ordinary and uniform in the model.

## Input use and scope

* CHAB §1: L injective, Ω, W (dim r), the Z_(p) embedding with `[p]` given by degree-p² forms. §2: `Q_p∈Ω` for K-points and the p-th-root principle (2) (used with j=2, s>j). §3: the direction claim at precision 1 for nonzero points of `Ω∩A_j` (it is stated and proved there for all such points, incl. `Q_p≠0`), and CHAB (3). All used within their stated scope.
* FREY: §2 Kummer injection only through CHAB §2; §3 only the Nullstellensatz height inequality (2) with T=0, q=p — **not** the rank-zero rigidity theorem or modularity. FREY §1 only as the input to §2. Within scope.
* z83 §10: conservation used on a genuine `∀E₁` sentence; the IE₁ argument uses only facts true in all U-models. Within scope.
* Hypotheses in §0 match what is used: L injective with `dim W=r<g`; good p with CHAB §1 embedding; p>(4g)^g (for the pigeonhole; implies p>2g+1). Finite p-primary Sha + independent logs suffice (CHAB §1).
* Why not ES: fixed curve, fixed ordinary p, conditional on a Leopoldt-type hypothesis per curve; nothing about Egyptian fractions or IE₁⊢ES. §0 says so. F1–F4 table accurate.

## Editorial points (optional, none blocks ACCEPT)

* **E1.** §0 "a good prime p>(4g)^g as below": say explicitly that p must also satisfy CHAB §1 (abelian scheme and symmetric normally generated embedding over ℤ_(p), smooth parameters at the origin).
* **E2.** In (3) write the identity `det[(b/a_k)v_k | F(Z)/h] = ∏(b/a_k)·λ(F(Z)/h)` and note λ∈V^g; the reader currently has to reconstruct it.
* **E3.** §2 finiteness: one line that `log(Ω)⊆W` (closed subgroup, p-power scaling) would complete the "constant along Ω" claim.
* **E4.** `d(h)≥1` whenever h is a pivot of some point, so `d=0` never occurs in §2 and r colours suffice; harmless.
* **E5.** (2) holds modulo `h^{m+n+1}`; the weaker stated version suffices.
* **E6.** Triage BARRIER-SCOPED for a positive relative theorem follows CHAB's convention; director's call. STATUS delta "none; merge with constant abelian descent" is consistent with scope.

## Final revision 1d88adbc (diff since eae52ad69, one file, 7+/7−)

No statement, hypothesis or label change. Each changed sentence checked:
* §0: p now explicitly a prime of good reduction with abelian model, symmetric normally generated embedding and parameters as in CHAB §1. Closes E1.
* §1.2 step 1: "pivots generate hV since `hV/phV≅𝔽_p` and pV is maximal". Correct (V local, `V/pV=𝔽_p`).
* §2 finiteness: on a small ball `log(Ω∩ball)` is a closed subgroup of the Lie lattice, hence a ℤ_p-module whose ℚ_p-span is the tangent space W. Local containment near an accumulation point x* suffices (apply to `ι(P)−ι(x*)∈Ω`). Closes E3.
* §2: `d≥1` via the difference point itself replaces the `d=0` clause. Closes E4.
* (3): ordered pairs; deep pivots replaced by b (unit ratios); explicit `det[v₁,…,v_d,F(Z)/h]=λF(Z)/h`, `λ∈V^g`. Matches my derivation. Closes E2.
* §3 diagonal: ideal equalities `I_Δ=(u⊗1−1⊗u)=(t∘δ)` hold as ideal sheaves on a ℚ-open of `X×X` containing the image of `(x̄,x̄)` (ι monomorphism; u étale) and survive base change to O. Correct; no Noetherian input needed.
* §3 jets: section ideal `(u−u_i)` because the fibre of the étale coordinate is étale over O and the section is open in it; `u−u_i≠0` is a nonzerodivisor in the local ring (smooth over the normal domain O, so the local ring is a domain). Successive subtraction/division with u-derivation coefficients is correct.

E5 and E6 remain optional/director's call.

## Coverage and limitations

Independent paper re-derivation of every displayed step in §§1–3 by a different lab than the author. No computation (none in the note). CHAB/FREY/z83 treated as reviewed inputs and checked only for matching statements and scope. JETS not read (the note claims independence from its theorem; confirmed — no step cites it). Not externally refereed; no priority check. No Lean.
