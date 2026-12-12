# z90 BRIDGE R1c supplement: hostile cross-lab review by Opus

**Assigned range: `799336ecb..f1b05e8f0`** (one commit, `f1b05e8f0`). I reviewed the exact blobs via `git show f1b05e8f0:…`
for `notes/z90/BRIDGE.md` (§0, the §§2/5/6 edits, and new §§7–9) and `scripts/z90_bridge_reversal.py`. My checkout does
not contain this commit, so every file was read at the commit itself. For §7.1 I also read JOINT §§1, 4–5 at `44cb85c03`,
and the `ad3687dae` diff, which adds the BRIDGE dictionary in JOINT §6. No master file is touched. Reviewer: Claude Opus
(author lane: Astra). Single pass, no descendants.

Dependencies as labelled:
* Dirichlet GRH: choice of R; the main term of the signed q count in (7.1); R in §8.
* PNT; elementary square sieve; Brun–Titchmarsh (§5).
* Weil (character sums with polynomial arguments).
* A Burgess-type argument; Vaughan's identity; van der Corput second-derivative test; Vaaler polynomials.
* Selberg upper sieve, used in §8.
* The exponent pair conjecture (EPC), only for the §8 cutoff extension.
* JOINT §§4–5 definitions, used for the static and moving tests.

## Verdict

**ACCEPT §§7–9 as labelled, with one required §0 scope fix.** I found no mathematical error in any of:
* (7.2), checking the exponents step by step;
* the proof of (7.1), including the Möbius tail and the size of the phase window;
* §7.1 (both orientations: B bounds, E bounds, moving-payment and static-payment counts);
* the §8 log lemma, including the repeated-power accounting;
* the §9 replay.

**The earlier R1–R3 fixes are correctly incorporated** (details below). Triage NULL is still right. **There is no ES advance
and no STATUS promotion.** The new results again show that the supply is real but the full class is unpaid. §7.1 even
proves that actual static payments on the (7.1) supply number at most p^{0.021+o(1)} for fixed b. That is a *negative*
quantitative statement, and the note correctly reads it that way ("No relative-density argument on this supply can do
the job").

## Earlier fixes (from `REVIEW_BRIDGE_OPUS.md`): all verified

* **R1.** The §0 Result no longer says "pays". The §5 heading is now "sign-compatible replacements, not actual
  divisibility". §5 now states "This is the entire II.b divisibility problem in this family" and gives the reason (R | N
  is a class choice of e; q is free modulo 4eb). ✓
* **R2.** D is now said to be idle for the ES implication and for the order of the count. The D² twist "merely re-reads
  4eb | A+1". "No multiplicative amplification from CRT roots is achieved." The Theorem now says "agreeing with p mod R"
  and treats D only as a CRT interpretation. ✓
* **R3.** The heading is now "Genuine payment for each replacement n". ✓
* **Optional items, all adopted:**
  * BEYOND_34 §9.4 is cited in §2.
  * "exponentially small" is replaced by exp(−Θ(log³p)).
  * The "rel. GRH as in §2" qualifier is in place.
  * The Elsholtz–Tao mean-order remark is added, citing LOWER_TAIL.
  * The Scope line now says "at each of ≫Q/log Q eligible q".
  * The square sieve is in the label. ✓

## Required fix

**RC1. §0 Result: "with part of the complementary class, but not the complete class" (and "prescribed large hard prime").**
The text that gets quoted must carry the size of what is paid. The note's own content:
* (7.1) pays A ≡ −1 modulo **4bW ≤ 4T¹³ = 4p^{1.3·10⁻⁶}**.
* The required modulus is 4eb ≍ p^{0.49}·T^{−11…−3}.
* The unpaid factor is h = e/W ≥ Q/T²⁴ (as §9 says).

So "part of the class" means a p^{o(1)}-size sliver of a p^{0.49} modulus. Two further wording problems:
* "complementary class" is the wrong word. The class imposed in (7.1) is the A-class A ≡ −1. In §§6–7.1 "complementary"
  denotes S ≡ −p.
* "hard prime" is not a hypothesis of the theorem, which holds for every sufficiently large prime p ≡ 1 (8).

Suggested wording: "For every large prime p≡1 (8), ≫p^{0.48998} e have an actual prime q∼p^{0.49}, (p/q)=−1, with
qR | p+4eb² and qR≡−1 modulo the small part 4bW≤p^{o(1)} of the II.b modulus 4eb; the class modulo e/W≈p^{0.49} is unpaid,
and exact payments on this supply number ≤p^{0.021+o(1)}."

## Optional

* **(7.2) needs one sentence on why the phase matters.** Without e(z/n), a bound for Σ_{n≤p^{.49}} Λ(n)(n/p) is beyond
  unconditional reach: nontrivial prime sums of a character mod p are known only from about p^{1/2+ε} (Karatsuba; from
  memory, not checked). The lemma works because in Type II the character factors out of the bilinear form and the
  cancellation comes from z(1/n−1/n′)/m. In Type I it uses Burgess at length p^{.29} > p^{1/4}. This is also why GRH is
  still needed for the main term of (7.1). Saying so pre-empts a hostile "this proves too much" objection, which I checked
  does not apply.
* **(7.2) step 1:** "at most one multiple of p" is correct for arbitrary interval position. For fixed a, a′, the quantity
  na′−n′a varies over an interval of length < 2VU < p after a constant shift. A half-sentence saying so would help readers
  who expect n small.
* **§7.1** uses JOINT's moving test without restating its ES meaning. JOINT §1 says b|c ⇔ uv|X gives the split, and §4
  gives r|X_k² ⇔ B_k|L_k. Add a pointer. The replay builds an ES triple for static hits only; no moving hit occurs. A
  matching triple construction for a moving hit would make the panel self-checking.
* **§7.1:** "In particular no collision among two low moving charges from these orientations is forced" is vague. Either
  say which JOINT §5 quantity it refers to, or drop it.
* **§8** is labelled "Original sizes", but its ranges (R, D ∈ [T², 2T²], b ∈ [T⁸, 2T⁸], e ∈ (T³³/2, T³³], Q = p^{1/4}) are a
  sub-box of §5's. State this.

## Line-by-line checks

### (7.2) exponential sum: correct

**Step 1 (hybrid Burgess).** Each step checks out:
* sup_P|·|^{2r} ≤ (#frequencies)·mean. There are O_r(B⁶) frequencies, and since the function is nonnegative, every
  Fourier coefficient is bounded by the mean.
* Summing over x mod p: even-multiplicity tuples number O_r(B^r) and cost p each; all others cost O_r(√p) by Weil for a
  real χ.
* ν: Σν = VU. Σν² ≪ VU log p, from the interval argument above with U ≤ V.
* Hölder exponent: I recomputed −(.58−.00024−1/(2r))/(2r) − 1/(2r) + 3/(2r²) + 3/(4r). This equals the note's
  (r+7)/(4r²) − .29/r + .00012/r, which is **−0.000196 at r = 64**.
* The endpoint loss is p^{−.00024}, so the claimed saving p^{−.00017} holds, with room for logs.
* The shifted phase P(n+ab) is cubic in b, and χ(n+ab) = χ(a)χ(x+b). ✓

**Step 2 (Vaughan Type I).**
* The decomposition Λ = Λ_{≤U} + μ_{≤V}*L − μ_{≤V}*Λ_{≤U}*1 + μ_{>V}*Λ_{>U}*1 is correct, and the first term vanishes on
  [Q,2Q].
* The fourth-order Taylor remainder is ≍ (z/Q)(lV/N₁)⁴ ≤ p^{.5101−4·.13998} = p^{−.0498}. ✓
* The Legendre twist becomes χ(l)χ(j+c) with p∤l. ✓
* Without the twist, the second-derivative bound √F + (N₁/l)/√F, summed over classes and m ≤ p^{.06}, gives
  ≪ p^{.32} + p^{.24}. ✓

**Step 3 (Type II).**
* The characters are multiplicative and go into the coefficients.
* G ≍ F|n−n′|/N₁ ≥ p^{.265}, and G/M₁² ≤ F·J·N₁/Q² = p^{−.215}. ✓
* Block total: Q(J^{−1/2} + p^{−.05}) = Q·p^{−.005}. ✓
* Only the Type I Legendre steps need the full p^{−.00012} margin, and they have it.

### (7.1) proof: correct

* **Sizes.**
  * H = E/(RDW²) ≥ Q/T³⁵. ✓
  * The step is l = 4b²DW²d² ≤ 4T⁷⁹ ≤ p^{.00002}, so (7.2) applies. ✓
  * Phase window: z/Q = j·p^{.51}/(R·l) with 4T²⁰ ≤ Rl ≤ 4T⁸³ and 1 ≤ j ≤ T⁸⁰. This gives exponents .51 − 8.3·10⁻⁶ to
    .51 + 6·10⁻⁶, inside [.5099, .5101]. ✓
* **Projectors.** The class split mod l (G | l) and the character projector are handled correctly, with total error
  ≪ l·log p·p^{.49−.00012}. Against the main term H/φ(G) ≥ p^{.49−4.8·10⁻⁶}, the ratio is p^{−.0001} even after the
  factor T²⁵ from summing over d. ✓
* **Vaaler.** The zero-frequency loss Q/T⁸⁰ per d is fine. ✓
* **Möbius.** The sieve is valid because d coprime to RDW is automatic (W∤h, and R, D ∤ h by class). The main-term
  Euler factor is ≥ 6/π². The tail d > T²⁵ costs ≪ (H/T²⁵ + √E)·log p. At most two q ∈ (Q,2Q] divide N, since
  q³ > p^{1.47}. ✓
* **Final count.** Dividing by 2·log(2Q) gives ≫ p^{.4899952}/log p > p^{.48998}. ✓
* **Side conditions.**
  * A/(4eb) ≥ T¹³/8, so the II.b class is not excluded by size.
  * The (−ep/D) = 1 condition holds via the class of h mod D.
  * The CRT roots X, Y exist for p. ✓

### §7.1: correct

* X_k − r = C_k − s. ✓
* Sizes: s ≤ 2QT^{−2}, k ≥ QT², and k ≪ p^{.51}. Hence L_k ≪ p^{.51} and B_k ≫ p^{.48}. Moreover B_A ≫ p/A ≫ p^{.509} > √r,
  so moving payment at A is impossible. ✓
* k | pv + u: from k | p+4s, multiply by C_k (4C_k ≡ 1 mod k) and divide by J_k | C_k (coprime to k). ✓
* v/u ≪ p^{.02}T². Pairs with u ≤ p^{.22}: O(p^{.461+o(1)}) = O(p^{.47}). ✓
* Static equivalence s | C² ⇔ eb | C for squarefree e: valuations give ⌈(v(e)+2v(b))/2⌉ = v(b)+v(e). ✓ With e = e₁u² the
  price becomes e₁ub. ✓
* **Moving at S:** r | (C_S−s)² with quotient ≪ p^{.02}, so the squarefree part of r is ≤ p^{.02}. The r lie in an interval
  of length o(√p) near p/4, while consecutive a·j² there differ by ≥ 2√r ≈ √p. So there are ≤ p^{.02} values of e. ✓
* **Static count:** k | pv₀ + b with v₀ = C_k/(eb) ≪ p^{.02}T¹¹. Then (v₀, k) recovers e, giving ≤ p^{.021+o(1)}. ✓

### §8 log lemma: correct (EPC part conditional, as labelled)

* **Setup.** The progression step is L = 4b², coprime to every n. H ∈ [T³¹/4, T³¹/2].
* **Lower bound.** Good e have liminf density ≥ (2−ζ(2))/2 = 0.1775. Each has log n ≥ (3998+o(1))·log T.
* **Small bases l ≤ H.** These cost (31+o(1))·H·log T. The π(H)·log p term is ≍ 129H = o(H log T). ✓
* **(8.1).** Main term and inclusion–exclusion are fine.
  * Phase size: h·p/(R·L·X), with U = X/(dL) ≥ T¹¹/64 and F ≤ T⁵⁰⁰⁰, which is inside the EPC range stated.
  * Selberg weights: the min-form 1/G, and G ≥ (φ(L)/L)·log Z.
  * Summed square-root errors: √(XL)·Z^{1+o(1)} ≤ T^{30+o(1)}, which is o(H/log T), but **only by one power of T**. It
    is tight but valid.
  * Per dyad the bound is H·log 2/(2 log T). Over 9·log T/log 2 dyads, with weight log(2Y), this gives (180+o(1))·H·log T.
    ✓
* **Repeated powers.** l² | n ⇒ l² | N ∈ [p, p+16T⁴⁹]. The pair count per dyad is ≪ T⁴⁹/X + X/T²⁵ + T^ε√X ≤ T²⁰ ≪ H/log T,
  and paying log p per pair is legitimate. Equality N = p is impossible. ✓
* **Net.** (0.17·3998 − 31 − 180)/4000 = 0.117 ≥ 0.1. ✓
* **Crossing the price.** The prime exceeds T⁴⁰, times R ≥ T², which is > 8T⁴¹ ≥ 4eb. ✓ The note correctly says that this
  puts the prime neither in [Q,2Q] nor in a class, and gives no sign.

### §9 R2 candidate

The spectral claim is correct. On odd characters of (ℤ/M)^×, the symmetrized prime-translation operator has eigenvalues
Re Σ_l w_l χ(l)/Σ_l w_l. Under GRH this is O(log M/√Y) = O(C^{−1/2}), with deleted l | M costing ≤ log M. This is the
standard "GRH ⇒ small primes generate" mechanism. The proposal names exactly the missing step: a joint lower bound on the
miss-induced odd vector. It adds no hidden hypothesis. It is labelled as a direction, not proved.

## Replay and independent coverage

* **Author script.** `scripts/z90_bridge_reversal.py` at `f1b05e8f0` reproduces every §9 number:
  * rows 1/0/5/5 at W=1, and 0 at W=7;
  * costs [19181, 19181, 87595003679, 87595003679] at 3153419441929;
  * costs [1371, 14167, 34097755991, 289830896921] at 6955940568721;
  * the static control (q, e) = (120331, 2279) at 40524390481 = 5·120331·67355 − 36·2279 (I checked the identity; f = 22).
* **Independent engine** (SymPy, outside the repository at `/tmp/xrb/c/indep7.py`). It enumerates e first, factors N/R,
  and tests q ∈ (Q,2Q], (p/q) = −1 and qR ≡ −1 (4bW) directly. It computes the moving test directly as r | X_k² rather than
  via B_k | L_k. Every row, cost and hit matches.
* **Status of 6955940568721.** It is an R₈ zero in `data/z80/extreme/factor.txt` ("unordered R8 0"), not an ES failure, as
  the note says.
* **Arithmetic checks.** The Burgess exponent (−0.0001959 at r=64) and the §8 constants (0.1775, net 0.117) were
  recomputed numerically.

## What I did NOT check

* The asymptotic theorems numerically. Their exponents (T = p^{10⁻⁷}, p^{1/4000}) are far out of reach, and the miniature
  tests only algebra, as the note says.
* Full rigour of the Vaughan/van der Corput bookkeeping in (7.2) beyond exponents and conditions: dyadic counts,
  partial-summation constants, and the "product restricted to an interval" separation in Type II (standard).
* The exact hypotheses of the EPC formulation, versus Graham–Kolesnik's derivative conditions, for the shifted
  reciprocal/inverse-square phases. They are standard for such monomials, but I did not verify them line by line.
* The Karatsuba-range remark above, which is from memory.
* JOINT §1's conversion of a moving hit into an ES triple, which I took from JOINT's earlier reviewed text.
* JOINT §6 (`ad3687dae`), which is unreviewed, beyond confirming that its BRIDGE dictionary (static label k=A, h=S)
  agrees with §7.1.
* Literature priority.

## Promotion recommendation

* **STATUS:** none.
* **WAVES:** add to the BRIDGE NULL line: "R1c: rel. GRH (+ unconditional twisted prime-sum lemma), ≫p^{.48998} actual
  q∼p^{.49} with qR | p+4eb² and the class paid only mod 4bW = p^{o(1)}. Exact payments on this supply are ≤ p^{.021+o(1)}.
  Under EPC, ≥ .1H e at §5 scale have a prime factor > T⁴⁰, which crosses the price size but is not in the band or class."
* **FRONTIER §6:** at most one merged line, with the quantified scope of RC1.
* **(7.2):** if it is ever cited elsewhere, it should get its own cross-check as an unrefereed analytic lemma.
