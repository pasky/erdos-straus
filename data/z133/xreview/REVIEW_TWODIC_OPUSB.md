# REVIEW — z133 TWODIC (hostile, independent, Opus B)

**Pin:** `3417508f6` (`notes/z133/TWODIC.md`, 83 lines, first TWODIC commit; base `64dabdfcc`). The diff touches only the
note: no scripts and no data. The later `dd7d600b5` (class four) was **not** reviewed.
**Reviewer:** Claude Opus (cross-lab reviewer of Astra work), 2026-12-30. No GLN download (per brief), so the GLN line
pointers are not rechecked.
**Verdict: ACCEPT-WITH-FIXES.** The mathematics of §§1–3 checks out: the seed, the relative-interpolation Lemma, the
calibration, and the point-pushing realisation. Label PROVED rel. classical inputs holds for the construction itself.
The fixes are about **scope**. §0 does not define the criterion that the construction stresses, and it does not say
that the packet passes only because of (a) ℤ₂-non-integral valuations, which the construction cannot avoid, and
(b) the absence of local conditions at Q. Triage BARRIER-SCOPED is correct, with STATUS delta none.

## 1. Claims, line by line

### §1 seed: hand-checked and replayed ✓
* **g.** `g=2kh′−1` with h′ odd gives g≡7 (8) for k=4 and g≡15 (16) for k=8. So `(2/g)=1`, `(k/g)=1`, `(−1/g)=−1`, hence
  `(−p/k / g)=(−1/g)(p/g)=+1`. The condition `h′(p−k)≡1 (4)` fixes g mod 8k. `(p/g)=−1` is a condition on g mod p by
  reciprocity. CRT and Dirichlet then give g ✓.
* **Q.** `g−1=2·odd` gives `gcd(32,g−1)=2`, so the 32nd powers mod g are exactly the squares and `Q^32≡−p/k (g)` is
  solvable. Add Q≡3 (8) by Dirichlet ✓. Then `x=(ph+Q^E)/g` is an integer because `kh≡1 (g)`.
* **Identities.** `t₃=w−s=Q^E/(xy)` holds via `k/p−1/(ph)=g/(ph)`. Also `kxy/p=(g+1)x`, Q∤x and Q∤y ✓. The marks satisfy
  `0<r<s<w<1<R<S` ✓.
* **2-adic claims.** x is odd and `v₂(y)=1` ✓. `v₂(Q^32−1)=7` and `v₂(Q^32+1)=1` give `v₂(x+1)=1` and `v₂(x−1)=2` (the
  latter as `2+2≡4 mod 8`) ✓. All 21 pairwise differences have `v₂∈[−1,3]`, and the value 3 occurs only at `w` for k=8 ✓.
* **The zero test.** For a rational t, "either `v_q(t)=0` or `v_q(1−t)=v_q(t)`" is equivalent to `v_q(t)≤0`. So on rational
  data the test says exactly "numerator ±1". `t₁,t₂` have numerator 1 and `t₃` has numerator Q^32. So the seed fails only
  at Q, with `(v_Q(t₃),v_Q(1−t₃))=(32,0)` ✓. The marks R and S exist precisely so that `1−t_i ∈ {1−r, R−s, S−w}` are
  mark differences ✓.
* **Replay.** The script is in the appendix; uv/sympy, under 3 s, ≤2 GB ulimit. It covers
  (k,p) = (4,13), (4,409), (4,2521), (4,3361), (8,11), (8,131), (8,241). It finds g and Q and asserts every §1 claim:
  integrality, the marks' order, `v₂(x±1)`, `v₂(y)`, the difference range, the numerators, `v_Q(w−s)=32` and
  `v_Q(S−w)=0`. All assertions pass. Example: p=241, k=8 gives g=463, Q=8387 and a 123-digit x.
* **F2 premise replayed.** Brute force finds no three-term representation of `8/131` or `8/241` ✓. Controls: `4/131`,
  `4/241`, `4/409` and `4/4545` do have representations.

### §2 Lemma (relative interpolation): independently re-derived ✓
* **Duality reduction.** Projecting the closed image of `H¹(G_{B∪A},T)` to the B-coordinates gives the annihilator of
  `{c ∈ H¹(G_{B∪A},D) : c|_a=0 ∀a∈A}`. This is the standard compact/discrete duality for projections. Such a c is
  unramified at A, and since `D^N=D` (with N the normal closure of the A-inertia), inflation–restriction puts it in
  `H¹(G_B,D)`. So the definition of L_A is right ✓.
* **Limits and A.** Passing to limits from the finite levels `T/2^n` is fine because the finite H¹ terms are
  Mittag-Leffler. A finite A exists because `H¹(G_B,D)` is cofinitely generated, hence Artinian ✓.
* **(1) and its closure.** The conjugate-Frobenius identity is
  `c(σFσ⁻¹)=(σFσ⁻¹−1)(σd−c(σ))` ✓. Chebotarev density in `{χ₂≡3 (8)}` ✓. Closedness ✓: c has finite image killed by
  `2^N`. The kernel of `f−1` on D⁻ is killed by `2^{B′}` because the scalars have valuation
  `v₂(χ^{j−1}−1)=b_{j−1}` for χ≡3 (8), by LTE. D₀ is divisible, so lifts can be chosen in `D[2^{N+B′}]`, which leaves
  finitely many clopen conditions.
* **At Q.** `H¹(G_Q,(ℚ₂/ℤ₂)(1−j))` is killed by `2^{b_j}`. The unramified part `M/(F−1)M` is 0. The inertia part is
  `(ℚ₂/ℤ₂)(−j)^{F=1}`, killed by `2^{v₂(Q^j−1)}=2^{b_j}`. After `2^{B″}` the class lives in `H¹(G_Q,D₀)`, i.e. it is a
  homomorphism φ. φ inherits (1), because coboundaries satisfy (1). F and the `Fτ` have χ₂=Q≡3 (8) as elements of `G_B`,
  so `φ(Fτ) ∈ D₀∩(Fτ−1)D`, which is killed by `2^{B′}`. These elements topologically generate G_Q ✓. Hence
  `2^{C_m}c|_{G_Q}=0` and the pairing vanishes ✓.
* **Calibration.** `C₂=b₁+b₂=1+3=4` ✓. The local lifting obstruction lies in `H²(G_Q,ℤ₂(2))^{15}`, which is dual to
  `(ℚ₂/ℤ₂)(−1)^{G_Q}` and killed by `2^{v₂(Q−1)}=2` ✓. The connecting map is additive, so `2κ(Q)` lifts. The projected
  valuation is `16·2=32=E` ✓. A cocycle that is identically zero on the fixed G₂ can be obtained by a global coboundary ✓.

### §3 point-pushing: checked ✓ (standard facts accepted as standard)
* **T.** T, the preimage of the w-axis in `Π/Γ₃Π`, is normal and abelian (e_w∧e_w=0). Conjugation by Π is trivial on
  `Γ₂/Γ₃=∧²H≅ℤ₂(2)^{15}`. So T, with the s-twisted action, is a lattice of the m=2 shape, whatever extension class it
  has ✓.
* **The twisted section.** `s′=c·s` is a section by the cocycle identity, and it equals s on G₂ ✓.
* **Factoring through Γ₃Π.** The outer action factors through `Π/Γ₃Π` on `F/Γ₄F` by the Andreadakis-type inclusion
  `[A_i,A_j]⊂A_{i+j}` and the fact that pure point-pushing is IA ✓. The pro-2 factorisation follows by the Frattini
  argument ✓.
* **Kummer readout.** The Kummer readout of the class-two conjugators is the standard Ihara-type dictionary. It is only
  sketched; it is acceptable because only "K(S−w) changes by ±z and the other moving differences do not" is used ✓.
* **Rigidity (my check).** The fake action is not the action of any rational marked line. The fixed differences pin
  `w=k/p`, r, s and R, because κ is injective on ℚ^× including sign. `K(S−s)=0` then forces S=s+1, and `K(S−w)` is off
  by z≠0 ✓.

**The Kummer packet genuinely lifts.** The abelian packet (seed classes with K(S−w) replaced by K(S−w)+z) is realised
by a class-2 section of Π, hence by an outer action on `F₇/Γ₄F₇`. That action agrees exactly with the geometric one on
G₂, and is locally conjugate to it at ∞ and at every place of B∖{Q}. I find no gap.

## 2. Hostile points (substance)

**H1. Non-integrality is forced; §0 should say so.** Every z produced must have a ℤ₂-non-integral exponent at some
a∈A.
* *Proof.* `H¹(G_{B∪A},ℤ₂(1)) = {±1}×∏ q^{ℤ₂}`. If all exponents were integers, z would be a rational number. Trivial at
  ∞ and at 2 would then force z=1 (`ℚ^×↪ℚ₂^×⊗ℤ₂`), contradicting `v_Q(z)=32`. The note states the corollary ("cannot be
  the Kummer class of a rational number") but not the consequence below.
* *Consequence.* The packet passes the zero test only because the test is ℤ₂-valued. Any criterion demanding **ℤ-valued
  inertia valuations** of the eight-mark difference classes at every prime rejects this construction outright; this
  needs only integrality, not positivity or local points. So the barrier says nothing about such criteria.

**H2. Local conditions at Q (the actual failure point).** The packet's local data at Q is provably non-geometric.
* *Points.* No ℚ_Q-point u fits: `K(u−s)=K(S−s)=0` forces `v_Q(u−s)=0`, and `v_Q(u−w)=32` then forces `v_Q(w−s)=0`,
  but `v_Q(w−s)=32`.
* *Cusp packets.* The cusp packet at w needs `K(u−s)=K(w−s)`, which has valuation 32, not 0 ✗. The cusp at ∞ needs all
  `K(u−z_j)` to be equal, so `K(u−w)=K(u−s)=0` ✗. Cusps 0, 1 and r would need `v_Q(K(u−w))=v_Q(z_c−w)=0`, not 32 ✗
  (for r: `kx−p≡p/g (Q)`; R is excluded generically). Only the cusp at s survives the valuation check.
* *Cusp at s, sampled.* It needs four Legendre-symbol coincidences at Q:
  `(S|Q)=(s|Q)`, `(s|Q)=(s−1|Q)`, `(1+1/y|Q)=(1/y|Q)` and `(1/y|Q)=(−1−r|Q)`. All seven replayed instances fail them.
  This is sampled, not proved, and Q could possibly be steered by Dirichlet.
* *Consequence.* The construction stresses only criteria whose local conditions are dyadic matching plus signs plus
  the formal zero test. It does not stress criteria with "point-or-cusp" local conditions at every prime. That is
  plausibly what a hypothesis named `ProPLawWithCuspsAtEveryPrime` imposes; I did not verify this. The note concedes
  "impossible on actual Q-adic numbers" in §1 but never says this in §0 Scope.

**H3. What is new.** The abelian (class-1, m=1, `C₁=0`) version is easy. Any `z∈ℤ_{B∪A}^×⊗ℤ₂` that is trivial at 2,
at ∞ and at B∖Q, with `e_Q=32`, does the job. The genuine content is the exact nonabelian dyadic matching at
`Π/Γ₃Π` (F class three), with the cup-product obstruction avoided rather than paid. The note says so ("The new step
is §2") ✓. The FRONTIER line should not overstate this as a barrier on "pro-2 criteria" in general.

**H4. F2 logic is sound.** At p=131 or 241 with k=8 (confirmed failures) the same packet exists. So no test consisting
of these low-class conditions implies even solvability, not just decodability ✓. For k=4 the result is only
"non-decoding", which is correctly not stated as anything about ES.

**H5. No hidden ES claim.** No pointwise, density or GLN-conditional claim about ES. The relation to GLN is labelled
Assessment ✓.

## 3. Required fixes (by location)

1. **§0 Result/Scope and Interface: the criterion is undefined.** "The proposed pro-2 criterion" and "the proposed
   `4p^8` cutoff" are not defined in the note, and I found no definition in the repository at the pin. Either state the
   exact list of tests (dyadic matching, real signs, `K(w)`, `K(1−w)`, `K(R−r)=K(S−s)=0`, the ℤ₂-valued zero test, and
   the ramification cutoff) or cite their source file and section.
2. **§0 Scope.** Add H1: some prime of A necessarily carries a non-integral ℤ₂ valuation of K(S−w). Criteria requiring
   ℤ-valued valuations of the difference classes are therefore not stressed.
3. **§0 Scope / "Why these screens".** Add H2: the packet is locally geometric (conjugate to the S-section) at 2, at ∞
   and on B∖{Q}. At Q it is not given by any ℚ_Q-point or by the cusp packets at w, ∞, 0, 1 or r. The result therefore
   says nothing about criteria with point-or-cusp local conditions at every prime.
4. **§0 Result and §3 heading: "class three" is ambiguous.** Say: a section modulo `Γ₃Π` (class two of the base) and an
   outer action on `F/Γ₄F` (class-three quotient of the fibre).

Optional:
* The symbol z is used for three things: the correction class, the third denominator and the marks z_j. G_Q (the local
  prime Q) clashes with ℚ.
* Interface jargon ("tied divisor", "launch", "winners", "outer-integral adeles") is unexplained.
* In §1, "unramified at every other old odd prime" undersells §2, which gives a zero local class.
* Ship the seed replay as a script.

## 4. Triage

BARRIER-SCOPED ✓, STATUS delta none ✓. The proposed FRONTIER §6 line (one line) should carry the scope of fixes 2–3,
for example:

> "Low-class pro-2 point-pushing (z133 TWODIC, PROVED rel. classical): dyadic matching + signs + ℤ₂-valued zero test
> are met through `F/Γ₄F` at non-rational packets, also at 8/131, 8/241. The packet needs non-integral valuations at an
> auxiliary prime and fails Q-adic local geometry."

## 5. Coverage

**Checked:**
* §1: by hand and by replay, seven instances.
* §2: Lemma, proof and calibration re-derived independently.
* §3: the T-structure, twisting, factorisation through `Γ₃Π`, the effect on the Kummer coordinates and rigidity.
* F2 premise: replayed.
* My own local analysis at Q (H2) and the integrality obstruction (H1).

**Not checked:**
* The GLN line pointers and what `IsGeometricWithCusps` / `ProPLawWithCuspsAtEveryPrime` actually require (no
  download).
* The fibre-injectivity paragraph beyond standard facts.
* The exact orientation and sign conventions of the conjugator ↔ Kummer dictionary.
* F1 / F3 / F4 beyond reading. F3's 4545 is replayed only as having a representation, not the construction at
  composite p.
* The comparisons with z75, z77 and z78.
* `dd7d600b5`.

## Appendix: replay script (`mktemp -d` scratch; summarised)

For each (k,p) the script:
1. searches h′ for a prime g=2kh′−1 with `(p/g)=−1`;
2. searches Q≡3 (8), Q∤ph, prime, with `Q^32≡−p/k (g)`;
3. builds x, y, r, s, w, R and S as Fractions;
4. asserts every §1 identity, ordering and 2-adic valuation, the difference range `[−1,3]`, the numerators of `t_i`,
   `v_Q(w−s)=32` and `v_Q(S−w)=0`;
5. prints the Legendre symbols at Q used in H2.

Output (g, Q): (4,13): 7, 3; (4,409): 7, 43; (4,2521): 199, 211; (4,3361): 103, 691; (8,131): 239, 691; (8,241): 463, 8387;
(8,11): 47, 211. All assertions pass.

Representation brute force (`x∈(n/m,3n/m]`, then the two-term search): `8/131` none, `8/241` none.
