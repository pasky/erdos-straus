# Hostile cross-lab review: TRANSFER §11 (and the §0 delta) at `57d24bb8e`

Reviewer: Claude Opus, side agent z133-rtransferl. Author: Astra (GPT). Object: `git show 57d24bb8e:notes/z133/TRANSFER.md`
(sha256 `e42a03f7…30ac6`). Diff reviewed: `02c771f4e..57d24bb8e` (commits `ffdae6d44`, `57d24bb8e`). It touches only
`notes/z133/TRANSFER.md`: the §0 "Additional results"/Triage lines and the new §11, §11.1–11.3. There are no scripts or data in the diff.

**Verdict: ACCEPT-WITH-FIXES.** The fixes are minor and expository. I found no mathematical error in §11, §11.1, §11.2
or §11.3. No CLAIMED proof of ES is involved. The labels and the BARRIER-SCOPED / NULL-for-STATUS triage are correct.

## 1. Coverage

**Checked line by line by hand:** all of §11 (the class check, the Frobenius check, (21), the P_r recovery), the
eigenvalue and valuation estimates of §11.1, all of §11.2, all of §11.3, and the §0 summary sentences added in the diff.

**Taken as input, not re-audited:** §10 (the path cover §10.2, (18), (19), the claim that the displacement lies in
the image of N, and that the augmentation equals `v_q(z₀)` up to a unit), §7.4 rigidity, §8, and the TWODIC application
hypotheses (16). The classical Tate-curve facts were checked only for the specific uses below.

**Not checked:** §§1–9 apart from the pieces cited above. I did not audit TWODIC or the GLN interface. I did not
attempt a Lean replay.

**Replays.** These were scratch scripts in a `mktemp -d` directory, run with `uv`, `ulimit -v 2 GB`, one process and
each under 45 s. They are not committed, per the instructions.
* (a) The P_r identity. For r ≤ 13, `2^{2r}P_r` is odd and has integer coefficients, and `P_r(t) ≡ 1 mod 2^{r+1}` on
  300 random t ≡ 1 mod 4 each. PASS.
* (b) The §11.3 factorial polynomial. For k ≤ 11, `v₂∏(1−t/(4j+1)) ≥ 2k+v₂(k!)` on random t ≡ 1 mod 4. PASS.
* (c) Legendre curves over 𝔽_q for every odd prime q < 60 and every distinct trace a. I used `A = I+2·companion(B)`,
  an integral model with A ≡ I mod 2. The checks:
  * `#E ≡ 0 mod 4`, and `a ≡ 0 mod 4` for q ≡ 3 mod 4;
  * `ν_m` is an integer, nonzero, and satisfies both the (20) bound and the (22) bound, for m ≤ 15 and ε = ±1
    (2370 cases);
  * the 2-adic loss of `(I−ε^m(A^{-T})^{⊗m})^{-1}` is at most `2+m(1+1.5 log₂ q)` for m ≤ 4 (632 cases);
  * for q ≡ 3 mod 4, using 2-adic roots (Hensel, or norms in the inert case): `v(α^m−ε^m) ≤ v(α²−1)+v₂(m)`, and
    `v(α²−1) ≤ v₂ #E(𝔽_{q²}) ≤ 2log₂(q+1)`, for m < 40 (3354 cases);
  * `v(λ²−1) ≤ log₂(4q)`.

  All PASS, including the trace-zero curves (U = −1).
* (d) In 𝔽_{10009}, for 198 values a, with `U = a²`: `R = (a, ia(1−a))` satisfies `2R = P₀`, and `R + P₁ = (−a, −ia(1+a))`.
  This is the continuation a ↦ −a used in (21). PASS.

The replays are a sanity net for the inequalities. They do not prove anything about the cohomological argument.

## 2. Substance, step by step

**§11, the setting of W_m.** `L: T_w → ℤ₂(ε)` is the Tate quotient, so `L∘ρ_w(g) = ε(g)L` on all of `G_{ℚ_q}`. By
(18), `θ ↦ (Lθ)^m` is equivariant into `Sym^m(T_S^∨)⊗ε^mχ` *for the local group at q*, which is all that is used. Inertia
acts trivially on the target: ε is unramified, χ₂ and ρ_S are unramified at odd q, and the unipotent part of ρ_w is killed by L. ✓

**Kernel of L mod 2.** At `u_w ≡ 0` the minimal Legendre model, with c₄ a unit, reduces to `Z² = X²(X−1)`. It has
its node at (0,0), and P₁ = (1,0) is nonsingular. The identity component corresponds to the units in the Tate
parametrisation, so its 2-torsion is μ₂ = ker(L mod 2) = ⟨P₁⟩, and `Lθe₀` is odd. ✓

**(21).** Verified by hand and by replay (d). The transports of a half of P₀ differ by 0 or P₁ ∈ μ₂ ⊂ μ₄ = ker(L mod 4),
so `Lθe₀ mod 4` does not depend on θ, and one unit rescaling suffices. ✓

**Class check.** I recomputed the affine commutator. Write g = (a,A), with a ∈ 2^{j−1}W and A ≡ I mod 2^j, and h = (b,B),
with B ≡ I mod 2. Then [g,h] has translation `(I−CB)a + (A−C)b` with C = [A,B] ≡ I mod 2^{j+1}. Both terms lie in
2^jW. ✓

On N, J is trivial: the Legendre monodromy factors through P₀. So the crossed homomorphism restricts to a
homomorphism. Its value on `hc_wh^{-1}` is `J(h)Φ(c_w)`, which matches Φ_m on the relabelled meridian. These
conjugates topologically generate N, so `Φ_m` kills `N∩Γ_{b+1}P`. The path and action conventions affect only signs
and inverses, not the conclusion. ✓

**Frobenius check.** The cocycle restricted to inertia is a homomorphism, and `v(στσ^{-1}) = σv(τ)` because
`στσ^{-1}` acts trivially. So `(σ−q)v(τ) = 0`. ✓

The determinant claim, the integrality of `∏(α^iβ^{m−i}−ε^m)`, and the bound `(1+q^{m/2})^{m+1}` are correct, and the
inequality `log₂(1+x) ≤ 1+log₂x` gives (20). ✓ The adjugate argument works on lifts in the free module mod 2^b. ✓

**Recovering the sum.** `∑c_θ` depends on the chosen lift only through the augmentation, which factors through
class 1. Φ_m factors through class b, so evaluating at e₀ is legitimate. ✓

P_r is the truncated binomial series of `(1+x)^{-1/2}`. Its terms with j ≥ 1 have valuation at least `s₂(j)+j`, so the
branch is ≡ 1 mod 4 and equals `t^{-1}`. The tail actually has valuation ≥ r+2, so the stated r+1 has slack.
`2^{2r}(P_r(t_θ)−1) ∈ 2^{3r+1}ℤ₂`, which gives `∑c_θ ≡ 0 mod 2^{r+1}`, against `v₂(∑c_θ) = r`. ✓

**§11.1.**
* The eigenvalues are ≡ 1 mod 2, since A = I+2B with B integral. They are distinct, because 4q is not a square. ✓
* The bound `v(α−β)+v(α+β) ≤ ½log₂(4q) + (1+½log₂q) = log₂(4q)` is right. ✓
* The LTE step is correct, but the stated reason is incomplete; see F2. Since λ ≡ 1 mod 2, v(λ−1) ≥ 1 and so
  v(λ²−1) ≥ 2 > v(2). After that, every squaring gains exactly one bit. Odd powers keep v(λ−1) ≤ v(λ²−1). So in fact
  `v(λ^k−1) ≤ log₂(4q)+v₂(k)−1` for even k. ✓
* The max/conjugate-product step is valid for odd m, because i₀ ≠ m−i₀. ✓
* The ultrametric subtraction runs in the correct direction: v(x_i) ≤ v(x_i−x_{i₀}) when v(x_i) ≤ v(x_{i₀}). ✓
* The final sum, with `v₂(i₀!)+v₂((m−i₀)!) ≤ m`, is right. ✓
* The trace-zero case gives a valuation of only ½v₂(q+1) per factor (the conjugate factors have equal valuation), which
  is better than stated. ✓ Replays confirm the bound.

**§11.2 (q ≡ 3 mod 4).**
* tr A = q+1−4 det B ≡ 0 mod 4. ✓
* disc((A−I)/2) = (trA)²/4 − q ≡ 1 mod 4 is odd, so B is diagonalisable with integral eigenbasis over an unramified
  extension O of degree ≤ 2 (separable reduction). ✓
* Choosing u with `Lθ₀(u)` a unit, and the congruence `Lθ(u) ≡ 1 mod 2` for all θ, follow from J ≡ I mod 2. ✓
* Evaluating at u, using homogeneity, gives `(α^m−ε^m)∑c_θt_θ^m ≡ 0` in O/2^b. ✓
* The estimate `v(α^m−ε^m) ≤ v(α²−1)+v₂(m)` holds, with slack 1. ✓
* `v(α²−1) ≤ v₂#E(𝔽_{q²}) ≤ 2log₂(q+1)`, where `#E(𝔽_{q²}) = (1−α²)(1−β²) = (q+1)²−a²`. ✓
* Valuations in O are integral, so the ceilings and floors are harmless. ✓
* `1−(1−t)^{r+1} ≡ 1 mod 2^{r+1}` for t ≡ 1 mod 2 in any ring. ✓ ℤ/2^b → O/2^b is free, so the conclusion descends. ✓
* (23) is correct, and so is the conclusion O(N+log Q): log N is absorbed. TWODIC has Q ≡ 3 mod 8, so §11.2 applies to it.

**§11.3.**
* The spectral projectors on the dual have denominators at most `v(α−β) ≤ ½log₂(4q)`. ✓
* The m-fold product projectors lose at most m(1+½log₂q). ✓
* Each scalar `1−ε^mλ_I` has valuation at most 2+m log₂q by the two-factor argument. For even m with i = m/2 the factor
  is self-conjugate and equals the integer q^{m/2}−1, so the bound still holds; see F3. ✓
* Inverting X on integral lifts gives the stated integral loss. ✓
* The factorial polynomial equals `4^k(−1)^k k!·binom(s,k)` with t = 1+4s. ✓ Replay (b) confirms it.

**§0 delta.** The sentences "O((1+N) log Q)" via (22) and "O(N+log Q) for Q≡3 mod 4" via (23) are accurate, as is
"No GLN or interpolation input needed". ✓

## 3. Challenges, debated

1. **Is the obstruction global or local?**

   Once the displacement is known to lie in N, every step of §11 uses only `G_{ℚ_q}`. That step comes from the global
   rigidity of §7.4. So §11 is really a **local** theorem at q. A local cocycle valued in `N/(N∩Γ_{b+1}P)`, for the
   seed's local action, cannot have weight-one Kummer valuation of 2-adic valuation r.

   This bears directly on TWODIC §9.1, whose local target `exp u_g(t)` at Q is such a cocycle in N_w with valuation
   2^N. Consequently TWODIC's implicit threshold `N₀(m)` must satisfy

       m < N + 1 + ⌈2log₂(Q+1)⌉ + ⌊log₂(N+1)⌋        (for Q ≡ 3 mod 4).

   So TWODIC's per-m loss constant H(m) in §9.3 must grow roughly linearly in m, modulo log Q. TWODIC claims only
   "bounded in terms of m", so there is **no contradiction**. But this is a sharp, checkable interface: any explicit
   TWODIC bound that is sublinear in m, with Q fixed, would refute one of the two notes.

   The note's closing sentence in §11.2 ("necessary cost … not a contradiction") is correct, but it understates this
   interface (F5).

2. **Hidden use of the full module M at class b?** No. The note correctly avoids it. Only the Φ_m factor through class b,
   and the c_θ come from one fixed lift.

3. **Ramified splitting fields in §11.1/§11.3.** The valuation arguments are stated with v₂(2) = 1 and real valuations,
   and the final inversions are applied to ℚ₂-matrices. Integrality is recovered correctly. No issue.

4. **Generality.** The scope is honest. It covers a single moving edge with the other first characters fixed, the
   hypotheses (16), and agreement at 2. It does not cover simultaneous multi-label changes or non-rational seeds, as
   §10.1 states. Nothing in §11 claims more.

## 4. Required fixes (minor)

* **F1 (§0, Review line).** Record this review: `Review: cross-model §11 (data/z133/xreview/REVIEW_TRANSFER_OPUSL.md)`.
  §10 and §§1–9 remain un-reviewed by this report.
* **F2 (§11.1, LTE sentence).** State why squarings gain exactly one bit: λ ≡ 1 mod 2, hence v(λ²−1) ≥ 2. Note that
  odd powers keep v(λ−1) ≤ v(λ²−1). As written, the claim is false for general units in ramified fields.
* **F3 (§11.3, "two-factor integer argument").** Mention the self-conjugate case i = m/2 for even m, where the factor
  is the integer q^{m/2}−1.
* **F4 (§11, Theorem paragraph).** "m ≪ (1+N)² log Q" is superseded within the same section. Point to (22)–(24) there,
  or say "(20) alone gives…".

## 5. Recommended (not required)

* **F5 (§11.2, last paragraph, or §10.1 comparison).** Add the locality remark and the explicit necessary condition on
  TWODIC's N₀(m) from §3.1, as an interface or falsifier for TWODIC §9.3.
* **F6 (optional).** (23) can be tightened by one bit (`v₂(m)−1` for even m), and the P_r tail is ≥ r+2. This is
  cosmetic.

## 6. Triage

I agree with the note: **BARRIER-SCOPED** (FRONTIER §6, one line, merged with the existing §10 colliding-puncture line,
whose root cause is the same), **NULL for STATUS**, STATUS delta none. Labels: §11 is PROVED relative to the classical
inputs and to §10/§7.4, which are taken as input here. It is not an ES result and needs no GLN.
