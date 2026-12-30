# Hostile review: z133 SIGNATURE §§5–7 at 5db77630f (Opus, independent)

Reviewer: Claude Opus (cross-lab review of Astra work). Object: `git show 5db77630f:notes/z133/SIGNATURE.md`. The diff
4df970878..5db77630f touches only that note: §0 is rewritten and §§5–7 are new. No scripts or data were added.
Compared against `Z60_SIGNED.md` §§2–4 and `notes/z117/CAT4.md` §7.

**Verdict: ACCEPT-WITH-FIXES.** There is one real proof error. The h=1, A=0 branch of §6 has the sign of (12)–(13)
reversed, so the target vector as written produces primes where the Eisenstein main term is **positive**. The fix is a
one-line sign change, and the theorem survives it. Everything else I checked holds or needs only presentation fixes.
This is no CLAIMED proof of ES. The scope is the one stated: a restriction on one source of signed terms.

Triage: BARRIER-SCOPED, which I agree with. Merge it into the FRONTIER §6 line with SIGNED S1–S3 and CAT4 §7 (root cause:
the Eisenstein vector is forced negative by the square inequalities, and e=0 forces the anchors to vanish). STATUS
delta: none (agree).

## 1. Required fix (R1): the sign in §6 (12), (13) and the h=1 target

From (8) for a good prime m in class c, V_ξ(m²) = 1 − ξ(m)m^{−h} + ξ(m)²m^{1−2h}. Then (11) with A=0 reads

    −R(c) m^{−h} + R(c²) m^{1−2h} ≤ 0.

* For h ≥ 2 this gives R(c) ≥ 0, as the note says.
* For h = 1 it gives **R(c²) ≤ R(c)**, not "≥". Oddness (R(−c) = −R(c)) then gives **R(c²) ≤ −|R(c)|**.
* So (13) becomes Σ_{ξ²=1} e_ξ = avg_c R(c²) ≤ −avg|R(c)| < 0 for e ≠ 0, not > 0.

With the note's target (v_ξ = 1−δ on quadratic ξ), Σ e_ξ v_ξ = A − δ Σ_{ξ²=1} e_ξ, which is **> 0** when A = 0.

Checks behind this:
* The local factors of (10) were replayed numerically from the Gauss sums H_{ℓ^k}(n) for ℓ = 3, 5, 7:
  * a unit n gives 1 + (n/ℓ)z;
  * v_ℓ(n) = 1 gives 1 − z²;
  * v_ℓ(n) = 2 with square cofactor gives 1 + (ℓ−1)z² + ℓz³;
  * v_ℓ(n) = 2 with nonsquare cofactor gives a z³ coefficient of −ℓ (consistent with (n′/ℓ)).

  So V_ξ(ℓ²) = 1 − z + ℓz² holds for **any** ξ. I also checked it against θ³ (ξ = χ_{−4}): r₃(ℓ²)/(6ℓ) = 1 − ξ(ℓ)/ℓ + 1/ℓ
  for ℓ = 3, 5, 7, 11, 13, exactly. For a prime index, r₃(p) = 24√p·L(1,χ_{−4p})/π matches e·V(p) by hand. So the
  sign of (11) is not a convention issue.
* The bad branch is not vacuous at the level of the constraints the proof uses. On U = (ℤ/56)^× take R = −1 on the
  non-2-torsion squares, +1 on their negatives and 0 elsewhere. This R is real and odd with R(1) = 0, it satisfies the
  corrected (11) for every c, and it violates the note's (12). It gives avg R(c²) = −2/3, so the note's target gives
  +(2/3)δ > 0.

**Fix:**
* (12) for h=1: write `R(c²) ≤ R(c)`, so `R(c²) ≤ −|R(c)|`.
* (13): `Σ_{ξ²=1} e_ξ = avg R(c²) < 0`.
* Target: `v_ξ = 1+δ` for ξ² = 1.

Then Σ e v = A + δ Σ_{ξ²=1} e_ξ < 0. The approximation machinery is unchanged: any positive target is reachable for real
ξ, because L^S(1,ξ) and P_prelim(ξ) are positive and the logarithm is free. Note that the corrected inequality also
forces R(c) = 0 whenever c² = 1. In a purely quadratic mixture that gives R ≡ 0, which is consistent with SIGNED S2.
SIGNED never meets this error because ξ² = 1 throughout there.

## 2. Line-by-line audit of §§5–7 (what holds)

* **(9), the cusp-constant transformation.** I checked by hand that the matrix [[u,β],[b²J, t−bJA′]] has determinant
  one, maps A′/b to (At+Bb)/(bt), and has a′x+d = t at x = A′/b. I also checked d ≡ t mod 8N and mod J, d > 0, and
  (J/d) = (J/t) = (−B/t). A numeric replay gave 1808 random instances (b over {2,3,4,6,8,9,12,24}, t up to 85, N = 12):
  all identities held and the Jacobi symbol matched (c/d) = (−B/t) every time.
* **The bad-sum vanishing for v_ℓ(b) > v_ℓ(M).** I checked by hand the determinant, the integrality of the top-right
  entry, and that J solves both congruences, which needs exactly v_ℓ(8N) < v_ℓ(b). I also checked d = 1−JA ≡ 1 mod
  8N, (bJ/d) = 1 and cx+d = 1. The exponential picks up a nontrivial ℓ-th root, so the sum is 0. Even ν follows
  because the bad sum depends on t only through t² mod b.
* **(10) and (8).** ξ = ψνχ_{−4}^h, and ξ(−1) = (−1)^h because ψ is even in the theta convention. The local factors
  are as replayed above. V_ξ(p) = L^S(h,ξχ_p)/L^S(h,ξ), including the special factor 1−z at p. There is no pole at
  h=1 because ξχ_p is odd (p ≡ 1 mod 4), and L(1,ξ) ≠ 0 for the normalisation. "e=0 ⇒ a_n(E) = 0 on the whole
  progression" holds.
* **§5.2, holomorphy at w=0.** This is the critical point at weight 3/2, because of Zagier's nonholomorphic Eisenstein
  series. The argument is sound:
  * Δ−λ(0) = L*L holds on C_c^∞ and extends to the form closure.
  * Its kernel consists of y^r times holomorphic cusp forms, since r > 1/2.
  * R(w) is orthogonal to that kernel, because P(w) has only constant modes and the cusp forms have zero constants.
  * There is a spectral gap on the complement, and λ(w) < λ(0) for w > 0.
  * Uniqueness of real-analytic continuation identifies the Dirichlet-series coefficient at w=0.

  There is no contradiction with Zagier: in his case no holomorphic F with those constants exists. Here the constants
  come from F, so y^rF − E₀ lies in the domain-kernel. The range of absolute convergence, Re w + r > 1, is right, and
  so is |C(a/q)| ≪ q^{−κ} (checked by hand from a chart).
* **§6, h≥2.** The inert-ratio expansion, the error O(Y^{−2h} + Y^{3−3h}) = o(Y^{−h}) for h ≥ 2, R(c) ≥ 0, and the
  margin −2R(c₀)(2Y)^{−h} all check out.
* **§6, the unary handling at κ=3/2.** Only scale one contributes for good ml. The scale-one coefficient is ψ(ml)·ml
  with ψ odd, so it cancels when the ±1 progressions are averaged.
* **§6, the approximation step.** Fourier inversion from real class sums onto conjugate-symmetric vectors is correct.
  The greedy signs converge because the reciprocal sums diverge in each class.
* **§6, (14).** I checked the steps by hand, not numerically:
  * the Pólya–Vinogradov cut at X^{3/4} gives O(X^{−1/4}log X);
  * the diagonal of the middle range gives X·log T/T, and divided by X/log X that is o(1) for T = (log X)^5;
  * the off-diagonal gives X^{3/4+ε};
  * Siegel–Walfisz applies at moduli ≤ Q·T² = (log X)^{O(1)};
  * the random-tail error is O(Y^{−1/2}) in L².

  Markov's inequality then gives a positive proportion in every dyad, hence positive **lower** density. The cusp
  exceptional set is O(X^{2−κ}), from Σ|a_n|² ≍ X^κ.
* **§7, the cancellation argument.**
  * The projection preserves (7): squares off the progression get 0, and squares on it are unchanged because E
    vanishes there.
  * The odd periodic scale-one unary coefficient u satisfies u ≤ 0 on the classes with c² = 1, which are closed under
    negation, so u ≡ 0.
  * The Hecke formula gives the displayed inequality, with O(l^{−1/2}) coming from the D_ψ(l)l^{h−1} term.
  * G(l) is real by the conjugate systems. The positive-part bound converges, the signed sum is bounded by L(1,φ) ≠ 0,
    and the second moment is bounded by Deligne. The pole coefficient Σ|C_φ|² must therefore vanish: Rankin–Selberg
    has a simple pole at φ = φ′ and is holomorphic and nonzero for φ ≠ φ′, by strong multiplicity one.
  * Taking m = 1 and then good primes m, with D_ψ injective, gives c_{φψ} = 0.
  * §2 then gives a central zero with root number +1, hence even order ≥ 2, because G has trivial central character.
  * The "finitely many fixed indices" are the unary scales n = t. This is correct.
* **Quantifiers.** The same q_c, Y and CRT data serve every member of the finite menu. Mixed menus of h=1 and h≥2
  members are compatible: the h=1 sign choices sit beyond Y₀³, and the h≥2 tail error is sign-independent. M depends
  only on N. The common set lies inside 1 mod M, which sits inside the hard class 1 mod 840.

## 3. Lesser fixes (F, by location)

* **F1, §0, Label/Inputs and §5 Inputs.** List explicitly the inputs §7 uses: L(1,φ) ≠ 0 for newforms with nontrivial
  character, and holomorphy and nonvanishing at 1 of L(φ×φ̄′) for φ ≠ φ′ (Jacquet–Shalika/Shahidi, as in SIGNED
  (RS*), but now with characters). Today §7 says only "standard L-function nonvanishing at one".
* **F2, §5 scope paragraph.** Name the exclusions explicitly:
  * integral weight, where CAT4 §13 shows a signed escape;
  * weight 1/2 (h=0);
  * weakly holomorphic and mock forms (SIGNED §4.3);
  * indefinite and Fourier–Jacobi sources (SIGNED §4.4).

  "General nonholomorphic forms" is too vague.
* **F3, §5 coset-theta sentence.** Cite why a fixed coset theta lies on Γ₁(N′) with the theta multiplier (for example
  Shimura 1973 Prop. 2.1), or label the sentence Assessment.
* **F4, §6, h≥2.** Optional strengthening: for an all-h≥2 menu this already gives negativity at every large prime of
  one fixed progression (cusp ≪ p^{κ/2}), matching CAT4 §7(2). The note currently states only positive density.
* **F5, form.** Several symbols are overloaded:
  * A: a numerator in §5.3 and Σe_ξ in §6;
  * e: the exponential and the Eisenstein vector;
  * J: an integer in §5.3 and the projected form in §7;
  * H: the cusp part and H_t;
  * R(w) in §5.2 and R(c) in §6;
  * Y, reused in §6.

  Define "positive square-class character" as χ_n(ℓ) = (n/ℓ). 8·840·N is redundant, since 8 | 840. Add a one-line
  remark that Zagier's weight-3/2 series does not contradict §5.2, because the constants come from a holomorphic F.
* **F6, §0 Review.** Update after the reviews. One cross-lab review (this one) plus the fix satisfies the
  BARRIER-SCOPED gate.

## 4. Coverage and what was not checked

* **Checked:**
  * §§5–7 read line by line;
  * the (9) and bad-sum matrices by hand and numerically (1808 instances);
  * the local Gauss-sum polynomials numerically (ℓ = 3, 5, 7, k ≤ 5);
  * V(ℓ²) against r₃ (5 primes) and V(p) against r₃(p) by hand;
  * a sign counterexample to (12) as written, on (ℤ/56)^×;
  * §5.2 spectral logic, (14) and the §7 RS argument by hand.

  Scratch was in a mktemp directory; each check took under 1 s and used one process.
* **Not checked:**
  * §§1–4, which are unchanged in this diff;
  * the ψ versus ψ̄ multiplier conventions, which are harmless because they only relabel ξ;
  * the rigorous details of the Rellich/Hardy discreteness paragraph, which are standard;
  * whether any actual modular form realizes the h=1, A=0, e≠0 branch;
  * coset-theta modularity;
  * the Waldspurger inputs, which were not re-verified;
  * the literature and priority of the Eisenstein formula (the note claims none).
