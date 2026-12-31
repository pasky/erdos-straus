# Review: z136 THROAT §§6–8 (Theorem B), hostile, cross-lab (Opus on Astra)

Reviewed object: `notes/z136/THROAT.md` at 25c551dd9 (`git diff fe0055107..25c551dd9` touches only this note on the lane side,
plus two z135 review files outside the lane; **no scripts or data** in the lane). Primary BP text: `.pi/side-agents/campaign-z136/bp/bar.txt`
ll. 42–67 ((V), its OAI26 source), 94–146 (Thm 1.3, Cor 1.4), 316–335 (Lemma 2.3). BP itself is **not** audited; it is
treated as an internal conditional.

**Verdict: ACCEPT-WITH-FIXES** (fixes are on form, labelling and the STATUS wording; I found no mathematical error in
§§6–8). Triage: RECORD (CONDITIONAL), confined to the repository's relaxation ledger. Not ES, and no existence result. No CLAIMED proof.

## 1. What was checked, line by line

**Theorem B statement and the p|m case (§6).** For `p|m`, `m=pm'`, we get `R=m'X−1≡3 (4)` and `Z=X`. For an odd `l|X`,
`R≡−1 (l)` gives `(l/R)=(−1/l)(−1)^{(l−1)/2}=+1`. For `2|X`, `8|m'X`, so `R≡7 (8)`. So every element w supported on Z has
`(w/R)=+1≠(−1/R)`, and (5) is empty. ✓

**Table §7 and R≡3 (4).** The X, S and Y rows are reduced correctly: gcd(R,Z)=1 in each, x−1 = R/p, R, pR. Every case of
`p∤m` falls into exactly one row. In the Y row, p may still divide R; this is harmless and the later steps do not use `p∤R` there. ✓

**Necessary tests (6).** I recomputed the Jacobi symbols by reciprocity, using `R≡3 (4)` and `p≡1 (4)`:
* X: `(l/R)=χ(l)` for odd `l|X`. `(2/R)=(2/p)` because `R≡−p (8)`. `(p/R)=χ(mX)`.
* S: `(l/R)=+1` for primes of T, and `(p/R)=χ(R)`. So e is odd and χ(R)=−1. `p|T` is excluded by χ(−1)=1.
* Y: `(l/R)=χ(l)`, because `R≡−p^{-1} (l)`, and `e=0` because `p∤T`.

All ✓. **Replay** (scratch `mktemp -d`; uv+sympy, `ulimit -v 2e6`, under 45 s, one process): p∈{5,13,17,29,37,41},
m∈{4,…,20}, X<120, w ranging over all signed products of the primes of Z with exponents in [−3,3] (|supp Z|≤4).
There were 5018 tuples obeying w≡−1 (R). (6) held for all of them, and no tuple had `p|m`.

**The surface V_d (7) and its threshold.**
* `F=((x−1)B−1)L−x^{2d}` is linear in L with coprime coefficients, so it is geometrically integral.
* The threshold is zero. `ω=dlog(x−1)∧dlog J=dx∧dB/J` (I checked the identity). A wedge of two dlogs has a pole of
  order at most one at any divisor. Take a divisor whose centre lies in the affine part. There x, B and L are regular. If
  ord J = 0, then ω is regular. If ord J > 0, then `JL=x^{2d}` gives ord x > 0, and `ω=x/(x−1)·dlog x∧dlog J` is regular.
* Every divisor centred at infinity lies in the reduced boundary. Hence ω∈H⁰(K_R+B_∞), ω≠0 because (x,B) are
  birational coordinates, and the threshold is 0.
* The one affine singular point, (0,−1,0), is covered by the same argument. ✓

**Exclusion of polynomial curves (§7).** I checked each step.
* L is polynomial on the curve, so J | x^{2d}, and at the zeros of J we have x=0 and A=B=−1. ✓
* x is nonconstant: if it were constant, JL would be a nonzero constant, so the curve would be constant. ✓
* J is nonconstant: if it were, J would equal −1 at a root of A, but J(t₀)>0. ✓
* B is nonconstant, for the same reason, since B(t₀)>0. ✓
* X face: |A(t₀)|_p = p, so by (a) |J(t₀)|>1. Then `h=d−e` is an integer, and `J/A^h=(x/A)^{h}x^e w≡(mX)^e p^{−e}w`
  reduces to ±1. Since χ(±1)=1 for p≡1 (4), this contradicts (6). ✓
* S face, e>0: (a) forces x(t₀)≡0 mod p, but x=mT is a p-unit. Contradiction. (This uses only e≠0.) ✓
* S face, e<0: interchange J and L. The identity `1+L=1−x^{2d}+L(J+1)` holds (checked), so B′ is polynomial on the same
  V_d. ✓
* Y face: A(t₀)≡0 and J(t₀) is a unit, so by (a) B(t₀) is integral and `w≡J≡−1 (p)`, which contradicts χ(w)=−1. ✓

**Local calculation (disk/tree lemma).** I hand-verified every claim:
* The radius ρ_α at which ‖J‖=1 is unique, because the norm is strictly increasing once ρ>0.
* Nested distinct disks contradict this monotonicity, so the disks are disjoint.
* The disks cover |J|≤1: take the closest root; then |J(t)| = the norm on the disk through t.
* ‖A‖,‖B‖ ≥ |value at the centre| = 1, and ‖A‖‖B‖ = ‖1+J‖ ≤ 1. So both norms are 1, and in the open interior both
  functions reduce to −1.
* All roots of A and B lie inside the disks, since J=−1 there. Therefore root contents change only at mergers.
* φ = log‖A‖/a − log‖J‖/j is harmonic on the finite tree, zero at the leaves, with zero slope at the top. By the maximum
  principle φ≡0, which gives equal root fractions.
* Outside the disks, all roots in one disk are equidistant from t. That gives the equality of normalized logs, and
  (t−β)/(t−α)≡1.
* Resultant identity: `lc(A)^j(−1)^a=(−1)^{aj}lc(J)^a(−1)^j`, so `(lcJ/lcA^h)^a=±1`, and this rational number is ±1. ✓

**§8 cutoff and dilations.**
* An extra prime in S has |v_l(w)| > d·v_l(Z) ≥ d, so ∏l ≤ B(w)^{1/d} ≤ H^{1/d}. The number of possible sets is ≤ H^{1/d}. ✓
* S-integrality: v_l(x) ≥ v_l(Z) off p in all three rows, so J and L are integral outside S. For l | R we have l∤Z, and
  x≡1, w≡−1 mod l^{v_l R}, so B is integral. Replayed on all 5018 tuples above (d=2): no non-S denominator appeared. ✓
* Q is S-supported and at most H^{O_d(1)}. Rankin's bound with #S ≪ log H gives H^{o(1)} choices of Q. ✓
* Dilation by Q is a projective linear map that fixes the hyperplane at infinity. It preserves degree, smooth loci and
  thresholds, and polynomial curves correspond to polynomial curves. BP's constant depends only on (s, D, ε) = (3, 2d, ε),
  which matches the uniformity stated in bar.txt ll. 94–120. ✓
* ε bookkeeping: H^{1/d} · H^{o(1)} · H^{ε/3} · H^{o(1)} ≪ H^ε. ✓
* The tuple is recovered as w = J/x^d, and mX = px is split in divisor-many ways. ✓

**Linked packets (§6).**
* w = (RY−Z)/Z = Y/W gives w+1 = RY/Z ≡ 0 (R).
* A prime of RY−Z that does not divide Z would remain in the denominator of W, contradicting rad D | Y. ✓
* Replay: all integral ES solutions with m∈{4,8} at p∈{13,…,53} — 158 ordered packets, every one inside (5).
* The fixed-cap remark `B(w)|Z^{1+2E}` checks by hand.

**The SWITCH counterexample (§8).** Replayed symbolically: ab = D⁴+48 and 1/x+1/y+1/z = 1 exactly. ✓

## 2. Challenges raised, and how they resolve
* *Does the BP smooth-locus/rational-parameter subtlety matter?* No, and it cuts in the note's favour. The p-adic argument
  works at **any** preimage t₀ ∈ ℂ_p and even for curves defined over ℚ̄, so the exclusion does not need `Y_sm` or a
  rational t₀. The sentence "This distinction matters below" (§6, Input BP) overstates; the argument is more robust than claimed.
* *Is B integral at p on the Y face, where p may divide R?* That is not needed. Integrality follows from (a) on the curve.
* *Are the points really integral after dilation by a Q that varies from point to point?* Yes. BP applies to an arbitrary
  subset A ⊂ V(ℚ) ∩ ℤ³ for each fixed (S,Q), and the constant is uniform in the coefficients.
* *Plausibility against known families:* HSUPPLY's w = p^{odd} at mX = p+3 satisfies (6) exactly when p ≡ 2 (3), as
  required. It contributes only log H per row, which is consistent with the bound.
* *Is it new?* The special case of integral ES solutions (f(p) ≪ p^ε, conditional on the same inputs) is already
  covered by Hu/BP-type results. The note makes no priority claim, so the result is new only as a repository relaxation
  bound. Priority was not searched.

## 3. Required fixes (by location)
1. **§0 Review line**: update from "none" to cite this review. Keep "cross-review owed" until a second review exists if it
   is promoted as RECORD.
2. **§0 label / STATUS delta**: spell out the dependency chain: (V) (empty-boundary rational Vojta over ℚ, attributed to
   OAI26 Thm A, unrefereed) ⇒ BP Cor. 1.4 (unrefereed deduction). Replace "even across 4|m" and "cost p^{o(1)}" with
   the exact count: `#{(m,X,w): 4|m, p<mX≤H, w≡−1 (R), B(w)≤H, rad B(w)|Z} ≪_ε H^ε, uniformly in primes p≡1 (4)`, upper
   bound only. Also add one clause saying that its integral-ES special case is not new.
3. **§6 Input BP**: soften "This distinction matters below". Note that the local test works at any ℂ_p preimage, so the
   smoothness of the curve at the point is not used.
4. **§7–8 notation**: the coordinate `B` collides with `B(w)=uv`, which is used in the same paragraphs. Rename the
   coordinate (e.g. β). This is cosmetic but invites misreading.
5. **§6 first paragraph**: say explicitly that p≡1 (4) and 4|m enter only through R≡3 (4) and χ(−1)=1, and that the X/S/Y
   tests are the only place where w≡−1 (R) is used beyond S-integrality. This helps a reader see where the restriction to
   these p and m comes from.

## 4. Coverage and what was NOT checked
* **Checked:** §§6–8 in full by hand. Replay of (6), the p|m emptiness, §8's S-integrality and the packet inclusion on
  small data. The SWITCH identity checked symbolically.
* **Not checked:** BP's proof, (V)/OAI26, §§1–5 (the Hu adaptation and the §3 geometric lemma), and §0's §§1–5 claims.
  The local disk lemma was verified by hand only. Nontrivial polynomial curves on V_d with J > 0 are very rare: a small
  hand search finds only J = −x^k, which has J < 0. So the lemma has no machine test. There is no lane script or data to audit.
