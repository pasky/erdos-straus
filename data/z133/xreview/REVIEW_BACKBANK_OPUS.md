# Hostile cross-lab review: z133 BACKBANK (Opus)

Target: `notes/z133/BACKBANK.md` at `b75bf05ae` (diff `64dabdfcc..b75bf05ae`, which touches the note only: no scripts or data
to replay). Sources read at `64dabdfcc`: KIT §0 and §7 (all of it), CHARGE §3, MICRO §5. Reviewer: Claude Opus, independent
of the Astra author.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in §§1–6. The required fixes concern scope and labelling: the
part of the result that matters for payment is much cheaper than the label suggests, and the headline "tied B coverage" has
no effect on the payment test. **Triage: NULL** (agreed). STATUS delta: none (agreed). No CLAIMED proof, no major flaw.

## 1. What is checked, line by line

**§1/§2 arithmetic (hand-checked and toy-replayed).**
* p ≡ 1 mod 8 in all six classes mod 840. h ≡ p, q ≡ −1 and P ≡ (−1)^J = 1 mod 64 give m₀ ≡ −p mod 64. Hence m₀ ≡ 3 mod 4, H
  is an integer, and H ≡ (1−p)/4 ≡ 0 mod 2, so p+4H² ≡ 1 mod 8 and k₀ ≡ 3 mod 8 for t₀ ≡ 3 mod 8.
* 4N = 4p+b². Since 4H ≡ 1 mod m₀, m₀ divides p+4H²b², and k₁ ≡ p/(−p) ≡ −1 mod 64. m₀x₁ = H(p+Hb²) and m₀ | p+Hb², so
  x₁ = HV. gcd(b,V) divides gcd(b,p) = 1, so the credit is H and the debt is b.
* t₀x₀ = p(t₀+1)/4+H², so gcd(H,x₀) = 1 under (H,(t₀+1)/4) = 1.
* At t = h, the even-subset product m ≡ −p mod 64. A hit mod z gives 64z | p+m, so b | x′, d = z and the debt is one. At t = 1,
  m ≡ −1 mod 64, and mx₂/16 = p(m+1)/64+z² gives d = (z,(m+1)/64) and (4z,x₂) = 4d.
* Equivalence I add: a hit at t = h holds iff N/m ≡ −1 mod 64z. This is exactly the Elsholtz–Tao Type II criterion (MICRO §5)
  with g = 16, consistent with the note's "complementary orientation".
* **Toy replay** (scratch `mktemp -d`, sympy, under 2 GB, under 10 s): 300 random CRT-built instances with J = 2, r ≡ −1 mod 64
  primes, h ≡ p mod 64 and p ≡ 1 mod 8. All identities above held, at every launch t₀ found, for t ∈ {1,h} and S ∈ {∅,P}. In
  146 instances a forced hit m ≡ −p mod z was planted, and `4/p = 1/x′+1/(pbj)+1/(16pV′j)` held exactly. The toy regime
  violates the size ranges (k₁ < p failed there), so the toy does **not** test directness or minimality.

**CHARGE §3 lock at the three levels (hand).** I checked the hypotheses only and did not re-prove the lock.
* At k₁: p = k₁m₀ − 4(Hb)², with R ≈ X⁴, W = b ≈ X and x/k ≈ m₀/4 ≈ X. The larger side of (2) is ≈ X²·X⁸·X⁴ = X¹⁴ ≤ p^.56,
  which is below k₁ ≥ p^{.96−o(1)}. ✓
* At k₂: the root is U = 4z with R = 16z², D = 4d and W = z/d ≥ v > 1. Both sides are ≤ X^{10+O(1)}. ✓
* At k₀: x₀/k₀ ≈ t₀/4 ≤ L¹⁶. ✓
* The lock makes the G = 16, u = z lift with credit 16d a genuine minimizer (credit g·b·D with b = 4).

**§3 arrivals.**
* Erdős–Turán: the CRT cosine product, the variable (m₀/r)^{−1} via q^{−1} mod r, and the bound
  E cos² = 1/2 − 1/(2(r−1)) ≤ 1/2 for r ∤ 2k. At most 5·10⁻⁵J/s primes divide a frequency, and 2^{−J/2} ≪ W^{−999}.
* Markov plus the union over at most W^110 values of d leaves a loss of W^{−389}.
* Sieve level 100 in dimension one, the sieve remainder 2^{J+2}W^{−400}, multiplicity Ω² ≤ (10⁶s²)², and the s^10 and s^18
  bookkeeping.
* Launch second moment: t₀ ≤ L¹⁶ ≤ e^{16s} is below every prime of A, so the root class for q exists.
* The q-equidistribution mod P needs P ≪ √Q, which holds since A = X^{o(1)}.

All correct. **Cosmetic:** §1 says s^20 while §3 derives s^18.

**§4 regularity.**
* Squarefreeness by the class count and the absolute count.
* Rankin for property 1: X^{−α/4} = exp(−s log s/1600), and the log of the product is O(√s log s).
* Property 2: the dyad and ψ-projection argument, including ∑_{a|A,a>1} 1/a ≈ s⁶e^{−20s}, and the trivial bound U/r valid
  because y ≥ r+1.
* Property 3 by Rankin with α = 1/s.
* (3): I verified φ(f)/λ(f) ≤ ∏ gcd(y−1,y′−1) by the valuation argument (sorted valuations) and randomly (20,000 squarefree f,
  0 violations). Characters of order dividing j number at most j·φ/λ. ✓

**§5.1.** The bound "#z ≡ 0 mod d ≤ 3M/d" is uniform in P, and dividing by M before averaging correctly decouples the P-dependent
z-set from F_P(χ). Primes of d exceed W ≫ e^{21s}, so d is automatically coprime to A, independently of P. All twists by the
class mod 64 and by (−p/·) stay nonprincipal, because the conductors are coprime and d is odd and coprime to p. The constant
is .4 − log 2 = −.293 < −.28. ✓

**§5.2: Kummer twists at bank moduli and shared conductors.** This is the crux, and it is correct.
* *a > 2.* For a rational radicand, (B/σ𝔶)_a = σ((B/𝔶)_a) = (B/𝔶)_a^{−1}, while ψ∘Norm is σ-invariant. If η·(ψ∘N) were
  trivial, then η = η∘σ = η^{−1}, so η² = 1, contradicting exact order a > 2. This argument does not need the radicand primes
  to be coprime to A. That is precisely the change from KIT §7.2, where q ∤ P₀ made nonprincipality automatic.
  * The order is exactly a because some r ∈ I has valuation ±1 and r ∤ a, as the r | a were deleted.
  * Galois reading: for a > 2 the field E(B^{1/a}) is non-abelian over ℚ, so its Frobenius data are independent of y mod A.
  * The conductor and discriminant budget is exp(O(J))·√U against U ≥ A^10/2 with log A ≈ 20s⁷ ≫ J. ✓
* *a = 2.* Here (B_c/y) is a Dirichlet character mod 4A, so it can be principal against ψ, and no single class cancels. By
  reciprocity, (B_c/y) = (−1)^{n(y−1)/2} ∏(y/r) with every r ≡ 3 mod 4. Flipping the root at one r with c_r ≠ 0 keeps the
  class set S_f and flips the sign. The GRH main terms over classes mod 4A are equal, so they cancel. ✓
* **Numerical illustration** (A = 7·11, B = 77, primes y ≤ 10⁶):
  * a = 2 on a single class mod 4A gives sums equal to ±n exactly (655, 638, −664, −640).
  * The paired class has the opposite sign.
  * The cubic analogue on single classes gives 11 and 20 over n ≈ 650, i.e. it cancels.

  This confirms that the two-class mechanism is necessary at a = 2 and unnecessary at a > 2.
* Constant term: the factor φ((A,a)) appears, and ∑_{j≤K} j(A,j) ≤ K²·#{e|A, e≤K} = K²e^{o(J)}. ✓
* Expansion: c ∈ {−1,0,1}^I, coefficient mass 1, constant term 2^{−|I|}. ✓

**§6.**
* |ĉ(χ)|² ≤ 2(F₊+F₋): from the identity "average over even subsets = (∏(1+χ)+∏(1−χ))/2^J". Randomly checked on 20,000
  unit vectors, 0 violations.
* Cauchy gives √(2K e^{−.24J}) = o(1).
* The Markov deletion M·e^{−.04J} ≪ M·e^{−5s}, and the q-multiplicity cost is M·e^{−4s}/s⁸ = o(M/s^18). ✓

## 2. Required fixes

**R1 (§0 Label/Result/Scope; §5 preamble): separate the payment content from the B claim.** The only payment consequences are:
* at t = 1: u | d and v ∤ d, giving credit 16d > 16W;
* at t = h: a hit at u and v.

Both use only the quotient (ℤ/u)^××(ℤ/v)^×, whose characters have conductor dividing uv ≤ W⁴ < √X. For these, a §5.1-type
bound with the trivial character count (at most d characters per conductor d) gives ∑_{d≤W⁴} 3·2^{−J+o(J)} ≪ e^{−.69J}W⁴.
Hence the forced partial transfer is **CONDITIONAL on Dirichlet GRH only** (plus CHARGE §3 and the elementary inputs). It does
not use Dedekind ERH, the KIT §7.2 explicit formula, §5.2, or §4 properties 1–3.

Dedekind ERH is used only for the characters of conductor > √X, that is, for coverage of B and of arbitrary quotients of
order ≤ K. State the label in two parts.

**R2 (§0 "the step beyond KIT…", §1 "Tied coverage"): say plainly that B-coverage is payment-inert.** The credit
d = (z,(m+1)/64) depends only on full prime components of z. Prescribing −1 (or −p) on B changes no gcd and pays nothing.

This means the new two-class (Kummer at a = 2) mechanism, which the §0 prose presents as the advance, is needed only for the
inert B claim and not for the partial payment. Readers should not infer that the simultaneous small-prime hit is progress
toward the residual test.

## 3. Recommended fixes (non-blocking)

* **Onset (§1, "even … s above 2000"):** this understates vacuity.
  * Property 1's Rankin step needs log s > 1.6·10⁴.
  * |B|W⁴ < K needs s ≳ 5·10⁶.
  * (3) gives φ/λ ≤ exp(5·10¹²s⁵), so "exp(o(J))" needs s ≫ 10¹³.

  Name the dominant constraint.
* **§1 vs §3:** reconcile s^20 with s^18.
* **§5.2 a > 2:** add the one-line proof (B/σ𝔶)_a = σ((B/𝔶)_a). Note that σ acts by inversion on μ_a only for a > 2, and
  that the degree-one 𝔶 over y satisfy σ𝔶 ≠ 𝔶.
* **§6 Limit, sharpening:** since 64z > 64X and m ≤ 2048X, the t = h target class contains at most 32 integers in range.
  Equivalently, N/m ≡ −1 mod 64z. A bank has only 2^{J+2} ≤ 4(2048X)^{log2/log127} ≈ X^{.143} divisors, because all bank
  primes are ≥ 127. So within this architecture the full hit is a coincidence of expected size X^{−6/7+o(1)}, whatever J is,
  not a matter of enlarging the bank.
* **Notation:** d is used for the gcd credit, the conductor, the sieve modulus and the Rankin variable, and W for the roughness
  level and the lock debt. Consider renaming.

## 4. Labels, scope and falsifiers

* The CONDITIONAL label is correct (after R1, sharper).
* The scope disclaimers are accurate:
  * no single subset in the full group;
  * no ES;
  * no whole-debt transfer;
  * no minimum over levels;
  * no averaging over p.

  Every sampling (P random, q, z) holds p fixed. ✓
* F1 is valid: for p = n², −p is a non-residue mod every r ≡ 3 mod 4, so no split bank exists.
* F2–F4 are adequate and make no predictions.
* "Review: none" was correct at the time of writing.

## 5. Coverage and what was NOT checked

**Not checked:**
* the proof of the CHARGE §3 lock (hypotheses only);
* the uniform Hecke explicit formula (KIT §7.2), whose sources and degree dependence are taken as stated;
* GRH and ERH themselves;
* the linear-sieve constants beyond "level 100 is positive";
* the CUT launch mass constant (taken as in CUT);
* exact numerical constants in §4 beyond the onset estimates above.

There were no scripts or data to replay. The toy checks are identity checks only, outside the size regime, and say nothing
about directness, minimality or any asymptotic estimate.
