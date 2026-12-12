# Hostile cross-lab review of `notes/z93/GLUE.md` R4a (§17, §16 changes, §0 and the reading guide)

**Reviewer:** Claude Opus. **Date:** 2026-12-12 UTC.

**Assigned range:** exactly `46f1f0154..32bad9ab7`. It contains two commits:

| commit | content |
|---|---|
| `16d423f4e` | §16 W1 and review items |
| `32bad9ab7` | §17, the §0 rewrite, the reading guide |

I read the note with `git show 32bad9ab7:notes/z93/GLUE.md` and reviewed no uncommitted state.

## Verdict

**ACCEPT.**

PROVED:
* the two-point estimate (43)/(44), relative to the §1 expansion machinery;
* the polynomial reduction (45), elementary;
* the sufficiency (46) ⇒ central (29), and hence ⇒ the §13.3 implication. This uses (30), the §15.1 neighbourhoods,
  (44) and (45).

The note correctly says that (42) and (46) are **not** proved.

**One recommended export-wording fix (E1):** in the §0 Result, the coefficient 165/(4π²) holds **as q → ∞**. It should
not read "for any odd prime nonresidue q" without that qualifier.

There are no mathematical errors. No ES claim, no CLAIMED event, no ALERT.

## 1. §16 changes: VERIFIED

* **W1:** the S⁎ definition now reads "**even-index** ordinary digits". ✓
* **O1:** G⁺ = {b+t mod p : b/p ∈ G, 1 ≤ t ≤ N} is now explicit. ✓
* **O2:** "the budget's o(1) is uniform in the summation range; the fixed interior margins absorb it." ✓
* **O3:** "for mean rather than pointwise protection". ✓
* *Optional.* Three older phrases, "even digit" in §2 (line 40), §5 ("Remaining tie") and §13.2 ("For an even digit
  c≥H"), still mean even-index from context. Unifying them would help export readers. Not required.

## 2. §17.1: the two-point operator, including the operator replacement

**The change of variables.** With y = 1/(x+j), we get 1/(x+k) = y/(1+(k−j)y). This is the lower shear [[1,0],[m,1]],
with m = k − j ≢ 0 (mod p) and det 1. ✓

**The operator replacement for S in (2).** The measure is the law of U_t·φ_m·U_{t′} with t, t′ ≤ N = p^δ.

*Coset bound.*
* Two right shifts with the same left shift put U_{t′₂−t′₁} in L, so L ⊇ U (the upper unipotent group, which fixes ∞).
* A second left shift then puts φ_m⁻¹·U_{t₂−t₁}·φ_m in L. This is unipotent and fixes φ_m⁻¹(∞) = −1/m ≠ ∞.
* Two unipotent subgroups with distinct fixed points generate SL₂(F_p). Conjugating by an upper translation moves −1/m
  to 0, giving upper and lower unipotents.
* So every coset has mass ≤ 1/N, **uniformly in m**. ✓

*Smoothing.* Inserting translations on intervals of length ≫ p^(2δ) costs O_M(p^(−δ/2)) in normalised L².

*Conclusion.*
* The (2) argument gives (43) on the orthocomplement of constants: E g_j g_k ≪ p^(−c(δ)) for all distinct j, k mod p.
* E g_j² = β(1−β), since f is an indicator.
* (44) follows by Cauchy on the off-diagonal terms: B·Σ|w_j|²·p^(−c).

*Replay.* p = 1000003, f = the digit-≤3 set through T = 30 (β = .0992). I estimated E(f−β)(f∘φ_m − β) from 2·10⁵
samples for m ∈ {1, 2, 7, 1000, 123457}. All values were within 2 standard errors of 0 (|·| ≤ 4·10⁻⁴), against
β(1−β) = .089.

**The sparse-source diagnosis.** By Cauchy, E_{x∈S}|J|⁻¹Σ_J g_j ≤ α^(−1/2)·(β/|J|)^(1/2). At α = B^(−3.5) and
|J| = B this is B^1.25·√β. The note correctly says this is the obstruction from passing to sparse inputs, and correctly
says that it does not disprove (42).

## 3. §17.2: reduction to the distinct eight-shift bound (45)

**The identity.** The ordered-distinct sum Σ Π z_{j_i} equals P₁⁸ plus a fixed linear combination over non-singleton
set partitions of Π P_{|block|} (exponential formula).

**Bounding the correction.** Singletons give a factors of P₁. Each of the b ≥ 1 blocks of size ≥ 2 gives |P_s| ≤ B.
So a + 2b ≤ 8 and a ≤ 6. Split at |P₁| = A√B:
* above the split, every correction term is ≤ (small)·|P₁|⁸;
* below, every term is ≤ A⁸B⁴.

So the correction is ≤ ½|P₁|⁸ + O(B⁴). P₁ is real, so P₁⁸ ≥ 0 can be moved to the left. With 0 ≤ w_j ≤ 1 and positive
parts, this gives (45). The signed-weight version (no positive parts) also holds for real bounded weights. ✓

**Replay.** I computed sup((½P₁⁸ − 8!·e₈(z))/B⁴) over random real z ∈ [−1, 1]^B, including adversarial biased
families, for B = 16 … 512. The values stayed in [7·10³, 8·10⁴] with no growth in B. So the O(B⁴) constant is absolute,
as expected from combinatorial coefficients such as 105 for P₂⁴.

**Consequences.**
* *(42) at ρ = .01.* Take f = 1_{G⁺−[1,N]}, whose mean is |G| + O(p^(−δ)). A hit of G⁺ after the shift t forces an
  f-hit at (a+j)⁻¹. Hölder on S (density ≥ B^(−3.5)) with w = 1_J gives (B/|J|)·B^(3.5/8)·B^(−1/2) ≤ B^(.01−.0625),
  which is ≪ B^(−.01). ✓
* *The central test.* D₈(1_G) ≪ B^(−3−κ) with κ < 1 gives E|Z_w|⁸ ≪ B^(−3−κ) for each bounded model weight. That is
  exactly the §15.4 revised criterion with 2r = 8. ✓
* The g_j here agree with the g(a+j) of §15.2, with 0⁻¹ = 0. Single products change by O(1/p) between the projective
  and affine conventions, as stated.

## 4. §17.3: the weighted lattice condition (46), constants and quantifiers

**Quantifiers.** In order: δ fixed, then κ ∈ (0,1), then σ < min(δ/100, c(δ)/2), then ε < min(σ/100, κσ/30), then d
with 2d < σκ/16 (and small enough for the unmarked mixing). M fixes G, and p → ∞ last. "No density exponent is sent to
zero inside a fixed-p count" is correct.

**From (46) to the eighth moment.** x and Λ are independent and the R_j are bounded (|R_j| ≤ W⁺ + m = O(1)). So the
signed version of (45), applied pointwise in Λ, gives
E_x ∫ Z⁸ dν ≤ 2·(left side of (46)) + O(B⁻⁴) ≪ B^(−3−κ). ✓
The converse inequality is also correct.

**Decoupling from the p-correlated lattice.**
* After shift averaging, the summand at a marked x is B⁻¹Σ_j f_j·W(U_jΛ_x).
* For every Λ ∈ DΛ_x (D from §15.1, injective at marked lattices, measure ≍ B⁻³p^(−12ε)), the sandwich
  W(U_jΛ_x) ≤ W⁺(U_jΛ) ≤ W⁺⁺(U_jΛ_x) holds, by the same I + O(ρ) conjugation estimate.
* Since f ≥ 0, average the middle term over DΛ_x and write f_j = g_j + β.
* *β-term:* bounded by W⁺⁺ and (30), with an absolute constant (as §15.2).
* *m·B⁻¹Σg_j term:* bounded in absolute value. Its mean is O(B^(−1/2)) by (44), using σ < c(δ)/2 so that
  B·p^(−c) ≤ B⁻¹.
* *Z term:* Hölder over the neighbourhood, then extending to the whole lattice space, gives
  ((1/vol D)·E_x∫|Z|⁸)^(1/8) ≤ (B³p^(12ε)·B^(−3−κ))^(1/8).
* ε < κσ/30 gives p^(12ε) < B^(.4κ), so this is ≤ B^(−.075κ) ≤ B^(−κ/16). ✓
* *Absorption.* With |E|, |G| ≥ p^(−d), 2d < σκ/16 absorbs p·B^(−κ/16), p·B^(−1/2) and the boundary costs against
  p|E||G|/H. ✓

**Result.** Central (29) holds with the absolute main constant from (30), and so does the §13.3 conditional
o(log p log₂ p). The decoupling (positivity, then Haar-neighbourhood averaging, then extension to the whole space at
cost vol(D)⁻¹) is valid. It is exactly why the exponent 3 + κ, rather than 21 or 24, suffices.

**The comparison remark.** E_x∫Z² = β(1−β)·Var_ν(W⁺)/B + O(p^(−c)), using U_j-invariance of Haar. ✓

**Scope.** (46) is a one-sided signed estimate for a single G family on central K and H. It is not necessary and not
proved, and no Zaremba input is used. Stated correctly.

## 5. §0 and the reading guide: export wording and scope

**Result line.**
* "Asymmetric gluing lowers both z86 leading constants for λ(p) by one eighth (§9)" is accurate: it multiplies by 7/8.
* "**gives an explicit coefficient 165/(4π²) for any odd prime nonresidue q at p≡1 (4) (§11)**" needs the qualifier
  **"as q→∞ (uniformly in p), i.e. λ(p) ≤ (165/(4π²)+o(1)) log q log₂ q"**. Without it, an export reader could take
  the coefficient as a bound at each fixed q. The STATUS delta has the correct "as q→∞". **(E1, recommended before
  export.)**

**Scope, Label, Triage and STATUS delta.**
* These are consistent with the reviewed statements:
  * (11) at all sufficiently large primes;
  * (12) relative to Lean-checked, unrefereed Dirichlet GRH, with the deduction not formalised;
  * the z86 all-q ≪ bound retained;
  * no improvement in order;
  * no ES.
* Optional: keep "repository comparison only, no external priority" in the STATUS §1B sentence as in the existing z86
  row (E2).

**Reading guide.**
* It correctly isolates §§9–11 from (29), (31), (42), (46), pointwise Zaremba and preprint critical-window claims. I
  confirmed independence in R2/R2b: §§9–11 use only the WILD transfer, ABH, Weil–Estermann, Burgess/Mertens or PNT/GRH,
  the sieve, Pólya–Vinogradov and Katz–Deligne.
* "Changing the q-order would still need control across both varying moduli" is consistent with §§3–5.
* "A fixed bound on the wings as a function of q alone is already excluded on sterile profiles (`WILD` §4A)" matches
  the WILD theorem's scope, which is short words at bounded H(q).

**Review line.** It still says "§17 none" and should cite this report after acceptance.

## 6. Recommended / optional changes

* **E1 (recommended, export).** Add "as q→∞" in the §0 Result clause for 165/(4π²).
* **E2 (optional).** Keep "repository comparison only" in the STATUS sentence.
* **O1 (optional).** Unify the three older "even digit" phrases (§2, §5, §13.2) to "even-index digit".
* **O2 (optional).** In (45), note that the O(B⁴) constant is absolute but large: of order the partition coefficients,
  ~10⁴–10⁵ numerically. This is harmless.

## 7. Replays (bounded, under 3 s each; scratch under /tmp, not committed)

* The (45) identity constant for B = 16 … 512: bounded, with no growth in B.
* (43) two-point correlations at p = 1000003 for five shears, including a large m: all ≈ 0 within sampling error.
* Not replayable: (46), (42), and the exponent c(δ).

## 8. Not checked

* Effectivity and explicit constants (c(δ), the Haar volume of D).
* Whether (46) or (42) holds for any deep G (open).
* Literature priority.
* Lean.

## 9. Promotion

* No change to the STATUS numbers beyond the already-reviewed §9 and §11 items.
* §17 is NULL/method. (46) may replace (31)/(42) as the sharpest recorded FRONTIER §7 target for an order-level λ gain
  (o(log p log₂ p), still not O(log p) and not ES).
