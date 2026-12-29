# REVIEW_KIT_OPUSE — hostile cross-lab review of z132 KIT §7 at `5f6d09278`

Reviewer: Claude Opus (side agent z132-rkite). Author lane: Astra. Object: `git show 5f6d09278:notes/z132/KIT.md`; the commit
diff `d08def5d9..5f6d09278` touches only that note: the §0 Result/Label/Scope/Triage for §7, and the new §7 (7.1–7.4). There are no
lane scripts or data in the diff.

**Verdict: ACCEPT-WITH-FIXES.** The §7 argument is sound as far as I could check line by line. One sentence in §7.3 is false as
written ("using just the exceptional list for s₁"), but it is repaired by a one-line change that leaves the bounds as they are
(F1). The other fixes concern form and scope. Triage NULL and STATUS delta none are appropriate. The §7 label, CONDITIONAL
additionally on Dedekind ERH, is correctly scoped. **No CLAIMED proof of ES. No major flaw.**

## 1. What §7 claims (restated)

Under the §1 banks outcome and the §4 product law (`V=10⁸lw`, `Y=e^V`, `Z₀=X^100`, B′ rough, in D₀ classes mod P₀), with
probability 1−o(1):
(A1) the pair products qq′ (q≠q′ in one bank) generate `G=(ℤ/B′)^×`;
(A2) no nonprincipal χ that has prime order ≤X^.01, or product of local orders ≤X^.01, satisfies (6).
Generation here allows repetitions. It is **not** a squarefree odd-subset hit on −1, so it does not give the §4 bridge. The note
says this itself in the §7 preamble, in Scope ("generation with repetitions … need not join them") and in the closing paragraph.
I agree that this is the honest scope.

## 2. Line-by-line checks

### 7.1 Ambient bound, squarefree and repeated large prime indices: CHECKED, correct
* **Mass bound.** Each B′ has at most O(L/V) q′ (since `B′²+4pg′≍p`, `q′≍Y^.98`), and there are ≫N′D′/l pairs with
  `N′≍32Y/(P₀·.98V)`. So the per-integer mass is ≪ `L l P₀/(Y D₀)`, and a set of ≤(D₀Y/P₀)X^−.005 integers has mass
  ≪ `L l X^−.005 = l X^−.004 = o(1)` (`L=X^.001`). ✓
* **Squarefree.** For z²≤Y/P₀, the count per class is Y/(z²P₀)+1 ≤ 2Y/(z²P₀). Summed over z>Z₀ this gives D₀Y/(P₀Z₀). For the tail
  z²>Y/P₀, the sum ∑2Y/z² ≪ √(YP₀) = Y^{.51+o(1)} ≪ Y^{.98−o(1)}X^−.005. ✓
* **Shared prime r>X^.01 of z₁−1, z₂−1.**
  * For r>Y^.05, (V/r)² summed gives Y^.95V². ✓
  * For D≤Y/P₀, ∑_r (U₁/r)(U₂/r)·3Y/(DP₀) ≪ Y/(P₀X^.01), times O(V²) dyads. ✓
  * For D>Y/P₀ I checked the character expansion mod P₀. Projecting the class mod r with ψ mod r keeps ξψ nonprincipal mod rP₀
    because r∤P₀ (r>X^.01>2l²). Under Dirichlet GRH each dyad gives ≪√U V². Error: Y^.05·(2Y/D)·√D V⁶ ≤ Y^{.56+o(1)} ≪ Y^.98X^−.005. ✓
  * The main term carries an extra 1/φ(P₀). P₀/φ(P₀)≪V is a large overestimate (it is actually 1+o(1)), but harmless.
  * Minor (F5): the text says that distinctness is dropped before the expansion. The coupling range `e z₁z₂∈(Y,2Y]` must
    *also* be dropped before the expansion (only e≤2Y/D is kept). This is legitimate for a nonnegative count, but it should be
    said.

### 7.2 Kummer / prime-ideal estimate (11): CHECKED, correct
* **Identification of the inner sum.** For z≡1 (s), z splits completely in K=ℚ(ζ_s). For rational A,
  `(A/σ_t𝔷)_s = (A/𝔷)_s^t`, so {(A/𝔷′)_s : 𝔷′|z} = {θ(A) : ord θ = s}, indexed by t∈(ℤ/s)^×. Hence
  `S_s(a,ξ;U)=∑_{N𝔭 prime ∈(U,2U]} ξ(N𝔭)(A_a/𝔭)_s`. Every unramified degree-one 𝔭 with N𝔭 = z∤s has z≡1 (s). ✓
* **Nonprincipality for a≠0.** q∤s (q>X^.9>s) and q is unramified in K, so v_𝔮(A_a) = ±1. Then x^s−A_a is Eisenstein at each
  𝔮|q, so the extension is totally ramified of degree s and the symbol character ramifies at 𝔮. ξ∘N is unramified at 𝔮 because
  q∤P₀. So the product is ramified at 𝔮, hence nonprincipal. ✓ This also settles **cyclotomic entanglement**: the Kummer part
  is detected by ramification at a large prime that is unramified in Q(ζ_s, ζ_{P₀}), so no entanglement can trivialise it.
  The only entanglement is K∩ℚ(ζ_{P₀}) = ℚ(ζ_{gcd(s,P₀)}), and it is exactly the exceptional set at a=0.
* **Exceptional ξ.** ξ∘N is principal ⇔ ξ(z)=1 for all z≡1 (s), z∤P₀. By Dirichlet and CRT (P₀ squarefree) the image of {z≡1 (s)} in
  (ℤ/P₀)^× is the kernel of reduction to (ℤ/gcd(s,P₀))^×. So ξ factors through gcd(s,P₀): exactly φ(gcd(s,P₀)) ≤ φ(s) characters. ✓
  The toy replay (§3) confirms the count.
* **Conductor and uniformity.**
  * Radicand log O(s l²) after reducing the exponents mod s (q^{−1}→q^{s−1}). ✓
  * |disc(x^s−R)| = s^s R^{s−1}. Its K/ℚ norm is the [K:ℚ]-th power: log O(s³l²) (crude but valid). ✓
  * Conductor ⊂ relative discriminant by conductor–discriminant for cyclic L/K: 𝔣(ψ) | ∏_ψ 𝔣(ψ) = 𝔡_{L/K}. ✓
  * ξ∘N has finite conductor | P₀𝒪_K. K is totally complex for s≥3; s=2 is the Dirichlet case. ✓
  * With [K:ℚ] ≤ X^.01, log(d_K N𝔣) ≤ X^{.03+o(1)}, and the GRH bound gives √U·X^{.06+o(1)} ≤ √U X^.2. ✓
  * Prime powers, degree≥2 primes and ramified primes all lie below U or cost O(s√U log²U). The ramified primes divide sA_aP₀,
    all < Z₀ ≤ U. ✓
* **ERH validation.** The input that is needed is GRH for finite-order Hecke L-functions over ℚ(ζ_s), for the characters of the
  abelian extension L = ℚ(ζ_s, ζ_{P₀}, A_a^{1/s}) of K. Since ζ_L = ∏_ψ L(s,ψ*), and each nontrivial L(s,ψ*) is entire while ζ_K has its
  only pole at 1, every critical-strip zero of L(s,ψ*) is a zero of ζ_L. So "Dedekind ERH for all number fields" suffices. ✓
  The z99 LIT_UPDATE §1 description (any zero in the open strip has Re 1/2, every number field; HeckeArtin.lean also covers
  finite-order Hecke characters) matches this use. I did **not** inspect or replay the external Lean artifact. The note
  labels §7 CONDITIONAL on it, which is correct.
* **Form (F4).** The explicit-formula bound is cited "as in z126 UNROLL §11", but that section states a split-prime count
  inside a Hooley argument. The bound as written, √U(log(d_K N𝔣)+n_K log 2U)² for primitive nonprincipal χ, is a valid
  weakening of the standard one (e.g. Iwaniec–Kowalski Thm 5.15 / Lagarias–Odlyzko). Cite the standard source, and say that
  the bound is applied to the primitive character, with the imprimitive primes removed as stated.

### 7.3 Averaging the near-character test: CHECKED; one false sentence (F1), conclusion intact
* **Factor and tuple counts.**
  * Ω(B′) ≤ log(2Y)/log Z₀ ≈ 10⁶w ≤ 2·10⁶w. ✓
  * Prime-order χ ⇒ every nontrivial local component has order r (constant tuple). ✓
  * Tuple count: product tuples are bounded via the weight X^.02/∏s_j² ≥ 1, giving X^.02(ζ(2)−1)^k. ✓
  * Dyad choices V^k = exp(O(w²)) = X^{o(1)}. ✓
* **The test weight F.** F ≥ 0. Its expansion `(1/2+ε/4 χ+ε/4 χ̄)^{⊗h}` gives c_0 = 2^−h and ∑|c_a| = 1. ✓
* **Factorisation.** It is legitimate: repeats are allowed and ordered tuples are overcounted before the expansion, and the count
  is nonnegative. With the twist ξ(∏z_j) it factors as ∏_j S_{s_j}(a,ξ;U_j). ✓
* **Trivial bound and sizes.** |S_s| ≤ φ(s)(U/s+1) ≤ 2U, because there are φ(s) characters of exact order s and density 1/φ(s) of z≡1 (s).
  So the "number of characters" does not blow up even for r^k-many χ. ✓
* **a≠0 terms.** ≤ √D(CX^.2)^k.
  * Since D ≥ Z₀^k = X^{100k}, this is ≤ D X^{−40}. ✓
  * For D>Y/P₀: X^{.2k} ≤ X^{4·10⁵w} = Y^{.004}, so the bound is ≤ D·Y^{−.49+.004+o(1)} ≤ D Y^−.45. ✓ The margin is only in the
    constants 2·10⁶ and 10⁸, but it is there.
* **(F1) False as written.** "also valid for the constant term except for ≤X^.01 characters ξ, using just the exceptional list
  for s₁". Take a product tuple, e.g. s₁ = 3 and s₂ = r₀ a prime factor of P₀ (r₀ ≤ 2l² ≤ X^.01, so this is allowed), and ξ a
  nonprincipal character through r₀. Then ξ is not exceptional for s₁, but S_{s₂}(0,ξ;U₂) ≍ U₂/log U₂. The constant term is then
  ≍ √U₁X^.2·D/U₁, which for D>Y/P₀ is **not** ≤ √D(CX^.2)^k ≤ DY^−.45 (U₁ can be as small as X^100).
  **Repair:** use the union over j of the exceptional lists. Its size is ≤ ∑_j φ(gcd(s_j,P₀)) ≤ ∑_j s_j ≤ ∏ s_j ≤ X^.01 in the product
  case; in the constant prime case all the lists coincide. For ξ outside the union every factor obeys (11), so √D(CX^.2)^k
  holds. For ξ inside it, the constant term is ≤ 2^{−h}2^kD as stated. The displayed costs and the final
  O((D₀Y/P₀)X^−5) are unchanged.
  (Alternatively, the partially exceptional ξ cost ≤ 2^kD X^{.2}/√U₁ ≤ D X^{−49}, which also fits.)
  In the constant (prime-order) case, which is what §7.4 uses for r ≤ X^.01, the sentence is literally true. So A1 is unaffected
  even before the fix.
* **D≤Y/P₀ branch.**
  * Only the principal ξ₀ appears. It is exceptional, so its constant term is 2^{k−h}D, and the e count is Y/(∏z·P₀)+1 ≤ 3Y/(DP₀). ✓
  * 2^{−h} = X^{−6.93} ≤ X^{−6}. ✓
  * The totals are ≤ (D₀Y/P₀)X^{−6.9+.02+o(1)} in the first display. In the second display, D₀·Y^{.55} plus
    D₀Y·X^{.03−6.93}V/P₀. Both fit X^−5. ✓
* **Detection step.** ∏(1−δ_t) ≥ 1−∑δ_t with E δ = (1/(2n))∑(1−εReχ(q)) ≤ 2log(4Y)/n, so the average ≥ 1−2h log(4Y)/n > 1/2,
  because n = exp(w^1.2) ≫ hV. ✓ The bound is uniform in the h distinct primes and therefore per bank. So the passage to the
  product law is valid even though χ may depend on (i, B′). ✓

### 7.4 Finishing generation: CHECKED, correct
* **Proper subgroup.** A proper subgroup ⇒ a prime-order character kills every qq′. With ≥3 primes, χ is constant c on the bank
  with c² = 1, so (6) holds with deficit 0. For r ≤ X^.01 this is excluded by A2. ✓
* **Large r.** For r > X^.01, B′ is squarefree and off the 7.1 exceptions, so the r-rank of Ĝ is ≤ 1. All order-r characters
  then share one kernel, and one representative per r suffices: O(V/(.01l)) = O(w) ≪ n^.1 of them, fixed by B′ alone. ✓
* **Appeal to §4.** I checked the §4 arbitrary-list conclusion that §7.4 relies on:
  * the induced primitive conductor is > Z₀ because B′ is rough;
  * the atoms are ≪ l/Z₀ by (2), and the conductor is ≤ 2Y ≤ exp(l³);
  * (3) gives ≪ l^{10}/√n per position, and with n^.1 positions the total is ≪ n^{−.4}l^{10} = o(1).
  A constant ±1 value would make |avg| = 1, contradicting the list conclusion. ✓
* Union of the o(1) events ⇒ A1. ✓

## 3. Independent replay (toy scale)
I ran a toy replay in the scratch directory `mktemp -d` → `/tmp/tmp.0oVxtZvZxL/toy.py` (sha256 `5e25988e…8655`).
* **Setup:** pure Python, `uv run --offline --no-project`, `ulimit -v 2 GB`, timeout 300 s, < 2 min. Parameters: P₀ = 7·13,
  U = 40000, primes z∈(U,2U], all 72 characters ξ mod 91, and s ∈ {2,3,7,13,14,26}. The full
  S_s(a,ξ;U) = ∑ξ(z)∑_{ord θ=s}θ(A) was computed directly from discrete logs.
* **Results for a = 0:** the number of ξ with |S| > 0.3·φ(s)·#z is exactly φ(gcd(s,91)) = 1, 1, 6, 12, 6, 12. The exceptional
  ones give |S| = φ(s)·#z, the others ≤ 167.
* **Results for a ≠ 0** (A = 1009 and A = 1013/1019): |S| ≤ 160 for every ξ and every s, which is √U-scale cancellation with no
  exceptions.
* **Caveat:** this checks the exceptional-set characterisation, the absence of any a≠0 exception and the identification of the
  inner sum. It does not check the asymptotic constants (no finite onset is claimed; the note is numerically vacuous, e.g. §4
  needs w^.2 > 25).

Log-scale parameter hand-checks: all margins stated above. The tightest is Y^{.004} versus the room Y^{.04} in the a≠0 bound
for D>Y/P₀.

## 4. Form, labels, scope, falsifiers
* **(F2)** In the §7 preamble, "We do not obtain (1) or (2) here at the §6 scale" collides with equations (1), (2) of §§1–2. Write
  "assertions 1–2". Also say briefly why they fail at the §6 scale: Z₀ < X there, so the bank primes are no longer below every
  prime factor of B′ (and U ≥ Z₀ ≫ X^{.2k} fails).
* **(F3)** In §0, the first Label line ("PROVED relative to …") should be tagged "(§§1–6)", so that §7 is not read as PROVED. The
  §7 label also uses Dirichlet GRH in §7.1, which should be listed explicitly. Review: change "none" to point to this file once
  the fixes are applied.
* **(F6, optional)** Reused symbols: D (the overlap in (1)/(3) versus ∏U_j in §7), h (an atom exponent in §5 versus the sample size in
  §7), r (the sample count in §5 versus a prime in §7), S (subsets in (5) versus S_s). Rename in §7.
* **Triage NULL / STATUS none:** agreed. A2 and A1 are conditional, scale-restricted, and allow repetitions. They neither join the
  two first-transfer populations nor touch the (6) obstruction for characters of large composite order, which the closing
  paragraph correctly flags.
* **Falsifiers:** §7 is uniform over *any* h distinct primes in (X^.9, 64X) and uses p only through the D₀ classes mod P₀. So it
  makes no square-class, numerator-eight, composite or restricted prediction, and F1–F4 are unaffected. One sanity
  check is worth making: the quadratic character (−pg/·) is constant on the bank, but it has conductor ≍ p, not a divisor of B′.
  So it is not a character of G and is no counterexample to A2.
* **Priority / novelty:** not assessed. No claim is made.

## 5. Coverage pins
**Checked:** the §0 changes; §7.1–7.4 line by line; the §4 list conclusion and the (2)/(3) interfaces as used by §7; the ERH→Hecke-GRH
deduction; the description of the input in z99 LIT_UPDATE §1; the toy numerics above.

**Not checked:**
* §§1–3 and 5–6 beyond those interfaces, CUT §§1–4 and the Hughes adaptations;
* the external Lean artifacts for Dirichlet GRH or Dedekind ERH;
* exact absolute constants in the explicit formula, and any finite onset;
* priority.

## 6. Required fixes (by location)
* **F1 (§7.3, "using just the exceptional list for s₁"):** replace it with the union of the exceptional lists over j (size
  ≤ X^.01). Substantive wording, no change to the bounds.
* **F2 (§7 preamble):** "(1) or (2)" → "assertions 1–2", plus the one-clause reason.
* **F3 (§0):** tag the Label "(§§1–6)"; list Dirichlet GRH for §7.1 in the §7 label; update Review.
* **F4 (§7.2):** cite a standard GRH explicit-formula source for primitive Hecke characters.
* **F5 (§7.1, D>Y/P₀):** state that the coupling range constraint is also dropped before the character expansion.
* **F6 (optional):** rename the colliding symbols.
