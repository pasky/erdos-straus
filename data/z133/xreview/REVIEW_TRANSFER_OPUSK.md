# Hostile review K: TRANSFER §11 (at 57d24bb8e), Opus

Reviewer: Claude Opus (side agent z133-rtransferk). Author lab: GPT/Astra. Scope: the diff `02c771f4e..57d24bb8e`
(two commits, `ffdae6d44` and `57d24bb8e`). It touches only `notes/z133/TRANSFER.md`: §0 "Additional results" and Triage,
plus the new §11 (§11.1–11.3). **No scripts or data are in the diff.** §10, which §11 builds on, was read for what
§11 uses: the path cover, the module M of (19), (18), the projection reduction of §10.1 and §7.4 rigidity. §10 was
not re-audited in full.

**Verdict: ACCEPT-WITH-FIXES.** The fixes are minor and expository. I found no mathematical error in (20), (22), (23)
or (24), and no proof claim. Triage: **BARRIER-SCOPED**. §11 is a quantitative sharpening of the §10 no-go, so the
existing §10 line in FRONTIER §6 should absorb it; no new line is needed. It is NULL for STATUS, and the STATUS delta
is none. The labels and scope are correct: PROVED relative to classical inputs, with no assertion about ES.

## 1. What §11 claims

Take a single moving edge at a colliding odd prime q, i.e. under (16). Suppose the putative section's displacement z₀
has `r = v₂(v_q z₀)`. Then no section exists through:
* class (20), which is O(r² log q), at any odd q;
* class (22), which is O(r log q), at any odd q;
* class (24), which is O(r + k·log q) with `2k + v₂(k!) ≥ r+1`, at any odd q;
* class (23), `b = r+1+⌈2log₂(q+1)⌉+⌊log₂(r+1)⌋`, which is additive, for q ≡ 3 mod 4.

The outer actions need one class more, by §8. For TWODIC (E = 2^N, so r = N; Q ≡ 3 mod 8 at both 5465c335e and §7.1
here) this gives a necessary condition for a section through class m: m < N + 2log₂(Q+1) + log₂(N+1) + O(1). The
quantifiers are stated correctly. The bound is a necessary cost on fixed data. It does not contradict TWODIC, where
N and Q are chosen after m.

## 2. Line-by-line audit of the main proof of (20)

* **Definition of Φ_m.** θ ↦ (Lθ)^m is a degree-m form on T_S/2^b with values in ℤ/2^b(ε^m χ).
  * It is equivariant for the decomposition group at q, because L is G_{ℚ_q}-equivariant onto the unramified
    quotient ℤ₂(ε) and (18) holds.
  * Inertia acts trivially on the target: ρ_S is unramified (good reduction, q odd), Lρ_w(τ) = L, and χ(τ) = 1.
  * Checked. Note that Φ_m is **only locally** equivariant (fix F2).
* **(21), kernel of L mod 2.** At u_w ≡ 0 the minimal Legendre model has a node at (0,0). P₁ = (1,0) reduces to a
  nonsingular point. Over the unramified splitting field, E₀ ≅ O^× (Tate), so E₀[2] = {O,P₁} is the image of μ₂, which
  is the mod-2 kernel of L. Hence Lθe₀ is odd. Checked by hand.
* **(21), the mod-4 claim.** Halving (0,0) on y² = x(x−1)(x−U) gives x = ±√U. I verified symbolically with sympy that
  R = (a, ia(1−a)) satisfies 2R = P₀ and that **R + P₁ = (−a, −ia(1+a)) = R(−a)**. So the geometric transports of a
  half of P₀ lie in {R′, R′+P₁}. Modulo 4 the columns θe₀ therefore differ by 0 or 2θe₁, which L kills because Lθe₁ is
  even. Checked.
* **Class check.** Extend Φ_m(c_w) to a crossed homomorphism of free P into W ⋊ J(P).
  * The extension is a homomorphism on N, because J is trivial on N = ker(P → P₀).
  * It agrees with Φ_m on conjugates of c_w: f(hc_wh⁻¹) = J(h)f(c_w).
  * For the induction, write x = (a,A) ∈ Γ_j and y = (c,C). The translation part of [x,y] is
    A(I−C)A⁻¹·a + A(I−CA⁻¹C⁻¹)·c, which is divisible by 2^j.
  * [1+2^jM, 1+2M] ⊂ 1+2^{j+1}M, and the set of pairs (2^{j−1}|translation, linear part ≡ I mod 2^j) is a subgroup.
  * Hence Γ_{b+1}P has translation part ≡ 0 mod 2^b. Correct.
* **Frobenius check.** On trivially acting inertia, v(στσ⁻¹) = σv(τ) and v(τ^q) = qv(τ), so (σ−q)v(τ) = 0 needs no
  coinvariants.
  * The determinant is ∏(α^iβ^{m−i} − ε^m) up to units. It is nonzero because |·| = q^{m/2} > 1, and it is at most
    (1+q^{m/2})^{m+1}.
  * The adjugate argument then gives Φ_m(v(τ)) ≡ 0 mod 2^{3r+1}.
  * Arithmetic: (m+1)log₂(1+q^{m/2}) ≤ (2r+2)(1+((2r+1)/2)log₂q) for m ≤ 2r+1. Correct.
* **Recovering the sum.** The lift ambiguity lies in N∩Γ_{b+1}P, which every Φ_m kills. The augmentation Σc_θ is the
  w-coordinate in P^ab, which is unaffected for b ≥ 1, and it equals v_q(z₀)·unit. Correct.
* **P_r.** The identity binom(−1/2,j) = (−1)^j binom(2j,j)/4^j holds. Term j has valuation ≥ j + s₂(j) ≥ j+1 when
  v(t²−1) ≥ 3, so the branch is ≡ 1 mod 4 and the series equals 1/t. The tail has valuation ≥ r+2, which is better than
  the claimed r+1. 2^{2r}P_r ∈ ℤ[t] is odd. The step from 2^{2r}Σc_θP_r(t_θ) ≡ 0 mod 2^{3r+1} to Σc_θ ≡ 0 mod 2^{r+1}
  is correct.

## 3. §§11.1–11.3

* **§11.1.**
  * α and β are ≡ 1 mod 2 and distinct (a² = 4q is impossible).
  * v(λ²−1) = v(α−β)+v(α+β) ≤ ½log(4q) + (1+½log q) = log(4q).
  * Lifting the exponent: odd k preserves the valuation, and after the first squaring each further squaring adds exactly
    one bit. So v(λ^k−1) ≤ log₂(4q)+v₂(k).
  * The maximal factor: m is odd, so i₀ ≠ m−i₀ and the paired product is a nonzero integer of absolute value
    ≤ (1+q^{m/2})².
  * The other factors are bounded by v(λ^{i−i₀}−1), and the sum of the v₂(|i−i₀|) is v₂(i₀!(m−i₀)!) ≤ m−1.
  * Trace 0 (which forces q ≡ 3 mod 4): each factor ≤ v₂(q+1). The bound holds.
* **§11.2.**
  * A ≡ I mod 2 gives tr A ≡ q+1 ≡ 0 mod 4. X = (A−I)/2 then has discriminant a²/4 − q ≡ 1 mod 4, so X has distinct
    residual eigenvalues, an unramified extension of degree ≤ 2, and an integral eigenbasis.
  * Evaluating the polynomial at an eigenvector u gives (σΦ)(u) = qε^mα^{−m}Φ(u). Correct.
  * v(α²−1) ≤ v₂|E(𝔽_{q²})| ≤ 2log₂(q+1).
  * 1−(1−t)^{r+1} has integer coefficients, degrees 1..r+1, and t_θ ≡ 1 mod 2O.
  * ℤ/2^{r+1} ↪ O/2^{r+1}. The bound (23) is correct.
* **§11.3.**
  * The projector entries have valuation ≥ −½log₂(4q) each.
  * (1−t/(4j+1)) = 4(j−s)/(4j+1) with t = 1+4s, so the product is 4^k k! binom(s,k)·unit, with Z₂-integral
    coefficients.
  * The bound (24) is correct.
  * For **even m with i = m/2** the "two-factor" argument is replaced by the single integer q^{m/2}−ε^m, which still
    satisfies the bound (fix F3).

## 4. Independent replays (all exact, each run < 45 s, ulimit −v 2 GB, mktemp scratch)

1. **sympy check of (21).** It confirms R + P₁ = R(−a) and x(2R) = 0.
2. **P_r ≡ 1 mod 2^{r+1}.** Checked for r ≤ 11 and about 2000 values of t ≡ 1 mod 4 of both signs: 0 failures.
   **Factorial product valuation ≥ 2k+v₂(k!)** for k ≤ 11: 0 failures.
3. **ν_m bounds.** For all primes 3 ≤ q < 200, all a with a² ≤ 4q and a ≡ q+1 mod 4 (A ≡ I mod 2), ε = ±1 and
   m ≤ 15, I computed ν_m = v₂∏(α^iβ^{m−i}−ε^m) exactly in ℤ[α]. That is 12,240 cases.
   * (20)'s bound (m+1)(1+(m/2)log q): 0 violations.
   * (22)'s bound for odd m: 0 violations; the minimum slack is 6.17 bits.
   * §11.2 inequalities (v(α^m−ε^m) ≤ v(α²−1)+v₂(m), v(α²−1) ≤ 2log₂(q+1), for q ≡ 3 mod 4 and m < 40, using the
     integral basis {1,(α−1)/2}): 0 violations.
4. **§11.3 inverse-matrix loss.** I built explicit integer matrices A ≡ I mod 2 for q ≤ 43 and m ≤ 4, and computed
   (I−ε^m(A^{−T})^{⊗m})⁻¹ exactly. The minimum entry valuation always satisfied ≥ −(2+m(1+1.5log₂q)): 456 cases,
   0 violations, minimum slack 4.38.

**Not checked:**
* §10 in full: the orbit/trace route, the order count of (17) and the rank 1+2h.
* TWODIC §§6–9 constructions and constants.
* §§1–9, including GLN.
* Standard Tate-uniformization and étale-dictionary facts, beyond the hand checks above.
* No Lean replay, and no end-to-end toy simulation of a finite-depth section.

## 5. Challenges and debate

* **Is the obstruction really local?** Yes. The proof uses the global section only through its restriction to
  G_{ℚ_q}, the projection reduction (§10.1/§7.4) and the augmentation. The content is a local statement: a section over
  ℚ_q of V′ whose projection is the good point section u_S cannot change the U−u_w Kummer valuation by a nonzero amount
  at class ≈ (23). This is plausible, because the good and multiplicative Legendre fibres are distinguishable at
  Frobenius. It explains why the depth is about v₂(v_q z₀) + O(log q): the section is a 2-adically small perturbation.
  The note's closing paragraph of §10 already says this; one sentence in §11 making locality explicit would help (fix
  F5).
* **A consistency falsifier for TWODIC.** At fixed data, (23) forces TWODIC's N(m) to satisfy
  N + 2log₂(Q+1) + log₂(N+1) + 2 > m. TWODIC's losses are "bounded in m", so its N(m) must in effect grow at least
  linearly in m when log Q is small relative to m. This is not a contradiction, because N and Q are free. But any future
  explicit TWODIC constant violating this would be refuted. It is worth one sentence (fix F6).
* **q ≡ 1 mod 4.** Here a ≡ 2 mod 4 and the discriminant of X is even. The eigenlines can coincide mod π or be
  ramified, so the single-eigenline trick may fail. The additive bound is **correctly scoped** to q ≡ 3 mod 4, which
  covers the actual collision primes. Whether it is additive at q ≡ 1 mod 4 is an open question; it is not claimed.
* **Comparison with §7.** §7 gives an absolute class (8,912,967) at E = 65536, independent of Q. (23) at r = 16 gives
  ≈ 21+2log₂Q. That is better only when log₂Q < about 4.5M, which holds for any realistic Q. The two serve different
  quantifiers. Fine.

## 6. Required fixes (minor, by location)

* **F1 (§11 theorem paragraph).** "m ≪ (1+N)² log Q" is the (20) bound and is superseded by §11.1/§11.2. Add
  "(improved in §§11.1–11.2)" so the sharpest claim is not misread. §0 already quotes the improved form.
* **F2 (§11 definition of Φ_m, "(18) gives equivariance at q").** Say explicitly that this is equivariance for the
  decomposition group G_{ℚ_q} only, since L and ε are local. Global equivariance is neither claimed nor needed.
* **F3 (§11.3, "two-factor integer argument").** For even m and i = m/2, use the single integer q^{m/2}−ε^m. The bound
  2+m·log₂q still holds.
* **F4 (§11.2, "Scale u … using a lift of the path transport on the full Tate module").** This is unclear and
  unnecessary. Scaling u by the unit Lθ₀(u)⁻¹ mod 2^b suffices.
* **F5 (§11 opening).** Add one sentence saying that only the restriction to G_{ℚ_q}, the projection reduction and the
  augmentation are used, so the obstruction is local at q given the projection.
* **F6 (§11.2 last paragraph; optional).** Record the consistency constraint on TWODIC's N(m) from §5 as a falsifier.
* **F7 (§0 Review line).** It still says "none". Update it at export to cite the cross-lab reviews of §§10–11.
