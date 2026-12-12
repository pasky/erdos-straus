# z90 BRIDGE R2c: hostile cross-lab review by Opus

**Assigned range: `4b12d84bb..e9de73b0c`** (one commit, `e9de73b0c`). I reviewed the exact blobs via `git show e9de73b0c:…`:
* `notes/z90/BRIDGE.md`: §0, and new §§17, 17.1, 18 and the R3 proposal;
* `scripts/z90_bridge_reciprocal.py`.

No master file is touched. Reviewer: Claude Opus (author lane: Astra). Single pass, no descendants. This report also
**corrects an over-broad remark in my R2b review** (§A below).

Dependencies as labelled:
* §17: Dirichlet GRH (the smoothed explicit formula of §2, for primes of size L⁴ and L²⁰ with conductors up to
  p·exp(.01n) and 4pQ²), PNT, and the divisor bound;
* §18: Dirichlet's theorem for the integer version; the two-linear-form Dickson conjecture for the prime-input version.

## Verdict

**ACCEPT §§17–18 as labelled (PROVED rel. GRH / Dirichlet; prime twins CONDITIONAL on Dickson). There is no required fix.**
There are optional precision items, mainly about the finite §18 instance.
* I found no error in the low-cut saturation theorem, the high-cut deletion lemma, the Corollary/positivity bound of §17.1,
  or the one-unit twin transfer of §18.
* The results are again negative for the strategy. On actual forced rows, GRH makes every low cut look like the
  independent comparator, with strictly positive low-order form, while every high cut is empty. The note says so
  ("not the needed sign of the pooled form"). Triage NULL is right. **There is no ES advance and no STATUS promotion.**

## A. Correction to my R2b review (`REVIEW_BRIDGE_R2B_OPUS.md`, "Relevance to named inputs")

I wrote: "N ≤ (log p)⁵, while the moduli are p^{o(1)} ≥ exp(c(log log p)²) ≫ N even without h … So the expected value of
**every** non-empty moment is ≪ 1". **That is wrong as stated.**
* exp(O((log log p)²)) is the *largest* order-t modulus without h, not a lower bound.
* A single small cut such as d_J = 3 has n_J ≈ N/φ(3) = N/2 pairs, which is not rare. §16's own data show positive
  order-1 marginals on many rows.
* §17 now proves more: on constructed actual rows, *all* cuts d_J ≤ exp(.01n) are uniform to relative error
  exp(−.08n) under GRH.

**Intended and correct range.** The "expected value ≪ 1" remark holds only for cuts with φ(d_J) ≫ N. In the §14 family
those are, for example, every cut containing the terminal block h (d_J ≥ p^β), or products of enough small primes.

**The R2b conclusion survives with that scoping.** The §14 recovery needs *all* moments through order t, including the
rare high cuts. The full mask is the extreme high cut, and it alone decides the hit. The rare cuts are the ones no
equidistribution input can supply. The low cuts can be controlled, but by §17.1 they carry no sign information. So the
statement "informationally equivalent to the hit bit; a standard input supplying them would restate the target" applies
to the high-cut moments, not to every moment.

## B. §17 low-cut saturation: checked, correct

**Sizes.**
* (L²⁰)^m = exp(20·.04V·log L) = p^{.8}.
* m is odd, so k ≡ 3 (4) and (p/k) = (−1)^m = −1.
* Q = (L⁴)^n = p^{.004+o(1)}.
* Z = exp(.01n), with n = ⌊V/1000⌋.

**Planting Q.**
* For any nontrivial ψ of G_d × {±1} with d ≤ Z, the map l ↦ ψ(l mod d, (l/p)) is a nonprincipal Dirichlet character
  mod dp (the tag part is the Legendre character mod p).
* Under GRH the weighted prime mean at size L⁴ is O(L³)/L⁴ = o(1), uniformly in d ≤ Z.
* Mean squares: E|(1+z)/2|² = 1/2 + Re(Ez)/2. For the box, E(1+2Re z)²/9 ≤ (3 + 2|Ez²| + o(1))/9 ≤ 5/9 + o(1).
* By independence and Markov, together with the union bound over ≤ Z·2Z pairs (d, ψ), the failure probability is
  ≤ 2·exp(n(.22 + log .6)) → 0.
* Repeated primes cost O(n² log L/L⁴).
* Fourier inversion over ≤ 2φ(d) ≤ 2Z characters gives relative error ≤ 2·exp(−.09n).
* Convolution with the t-part preserves this exactly, because (residue, tag) is a homomorphism (the Legendre symbol is
  multiplicative). That needs only X = Qt with (Q,t) = 1, and d coprime to Q, which holds automatically since the prime
  sizes L⁴ and L²⁰ are disjoint.

**Forcing X ≡ Q (mod Q²).**
* 4Q − p is a unit mod Q².
* Each draw has nontrivial Fourier coefficient O(L¹⁰·L)/L²⁰ = O(L⁻⁹) on G_{Q²}. After expanding the two sign projectors,
  every twist is nonprincipal because (Q, 4p) = 1.
* So the target probability is (1+o(1))/φ(Q²): relative error ≤ Q²·L^{−9m} = p^{.008−.36}.
* Repeats cost o(1).
* The maximal mass of a single k is m!·(O(log L)/L²⁰)^m = p^{.04−.8+o(1)}.
* Hence there are ≥ p^{.752−o(1)} distinct squarefree k.
* X = Qt with t ≡ 1 (mod Q), so (Q,t) = 1.

**High-cut deletion (elementary).** For an opposite pair at d | k with d ≥ D:
* remove the gcd (a unit mod d) to get X = auv, d | u+v, v ≥ d/2, au ≤ 2X/d < p/d;
* then d | p+4au², and 4au | 4X = p+dh, so h ≡ −p·d⁻¹ (mod 4au);
* there are p^{o(1)} choices of d per (a,u), and each d gives ≤ 1 + p/(4Dau) values of h;
* summing over au ≤ p/D gives ≪ p^{1+ε}/D rows.

This counts rows in the *whole* range k < p, so subtracting it from the constructed set is legitimate. At D = p^{.26} it
removes ≤ p^{.74+o(1)}, leaving ≥ p^{.75}. Every surviving row has no opposite pair at any d ≥ p^{.26}, including d = k.
So these are genuine Type II misses at forced rows of the *actual* p, as stated. The note explicitly does not claim ES
failure or almost-all behaviour.

**GRH range.** All uses are at prime sizes x = L⁴ or L²⁰ against conductors of size p^{1+o(1)}. The GRH error
√x·log(conductor) is L³ against L⁴, and L¹¹ against L²⁰. This is the same regime as §2 and is correctly labelled. Nothing
weaker (BV, Siegel–Walfisz) would suffice at this length.

## C. §17.1: checked, correct

* **Sample 1 (unordered distinct pairs).** a and b are independent uniform divisors, and the conditional uniformity
  of b's residue gives Pr[d_J | a+b] = ∏ 1/(r_i−1)·(1 + O(e^{−.08n})). The diagonal is never opposite and costs
  O(2^{−n}).
* **Sample 2 (opposite tags).** (X/p) = (k/p) = −1, so complementation swaps tags. Hence exactly τ/2 of each, and X is not
  a square.
* **Sample 3 (complementary pairs).** a² ≡ −X ≡ −p/4 (mod r) has 2 roots, since (−p/r) = (−1)(−1) = 1. That gives
  θ_i = 2/(r_i−1).
* **Form bound.**
  * E[z_i F²] = ‖√θ F₀ + √(1−θ) F₁‖² ≤ 2θ‖F‖² + 2‖F₁‖².
  * Σ_i‖F_{1,i}‖² ≤ t‖F‖².
  * Σθ_i ≤ 2m/L²⁰ = o(1).
  * So the independent form is ≥ (m − 1 − 2t − o(1))‖F‖²_θ. The note writes (m−2t−o(1))‖F‖² − ‖F‖², which is the same
    thing.
* **Actual vs. independent law.**
  * Monomials of order ≤ 2t+1 have modulus ≤ (2L²⁰)^{2t+1} ≤ exp(.004n) ≤ Z.
  * Entry errors are ≤ m·L^{22t}·exp(−.08n). The operator-norm change over (m+1)^t basis vectors is
    exp(−.0777n + o(n)) = o(1). ✓
* **Strictness.** The form is strictly positive for every nonzero F, because the θ-norm is positive. This is consistent:
  the rows are misses, so they must be PSD anyway. The §14 recovery order log₂N ≥ 2n is far beyond t ≈ 10⁻⁴n/log L.

## D. §18 one-unit twins: checked, correct

* **Construction.**
  * b_i = (r_i−1)/2 is odd, and private primes s_i make b_i ∤ lcm_{j≠i} b_j.
  * q has order 2b_J mod d_J, and −1 = q^{b_J} because b_J/b_i is odd.
  * The divisors of X = q^B·t are q^a and q^a·t with 0 ≤ a ≤ B = L−2, and t ≡ q^{2j} (mod k).
* **The hit at j = 1 is unique.** At j = 0 no exponent difference equals L. At j = 1 exactly the pair of exponents
  (0, L) does, and both are unique.
* **Proper J.** b_J | L with L/b_J odd and ≥ 3, so the run 0…L−2 covers every residue.
* **Complementary differences.** 2a − B − 2j runs over L−1 consecutive odd numbers. The count of odd multiples of b_J
  is L/b_J − 1 + j. Changing j trades digit L−2 (no agreement) for −L (full agreement). Every proper mask occurs at
  j = 0 through the difference b_J.
* **All pairs.** C = (L/b_J − 1)/2 + 1[0 … b_J−2] mod 2b_J. Cross-group overlap at shift b_J is 0, and at shift b_J ± 2
  it is 1. So every nonempty moment rises by exactly 1, and by Möbius the histogram moves one pair from ∅ to full. The
  form change is −F(1)² − (m−1)F(0)².
* **Admissibility and distinctness.**
  * t is a unit at every prime of 210k, and p_j ≡ 4q^{B+2j} (mod r_i) is a nonresidue.
  * At ℓ = q the second form is the nonzero constant −k.
  * The forms are not proportional. So the two-form Dickson hypothesis is exactly what the prime version needs.
  * p₀ ≠ p₁ (different t). The integer version needs only Dirichlet. The note scopes it correctly: "integer twins do not
    model simultaneous prime failure".

## E. Replay and independent coverage

**Author script.** `scripts/z90_bridge_reciprocal.py` at `e9de73b0c` (0.4 s) reproduces every §18 number:
* k = 46531, L = 585, τ = 1168;
* moments 37888 / 22724 / 7536 / 8708 / 2800 / 1556 / 0, then +1 each;
* complementary histogram 486 / 48 / 24 / 12 / 8 / 4 / 2 / 0 and the transfer;
* at 3153419441929, k = 6506471: complement counts 5 / 5 / 4, occupancies 162 / 176 / 222, and no two-coordinate
  agreement in either histogram;
* the split-triple checks at 11119687681, 8813281 and 280636280569.

**Scratch-run error (mine, not the note's).** My first independent twin attempt used r = 7. Since 7 | 840, the
requirement p ≡ 1 (mod 840) forces (p/7) = 1, which contradicts the required (p/r) = −1. My unbounded search for t
therefore never terminated, and I aborted it. The note's construction requires r_i ≡ 1 (mod 105) and so excludes
r = 7. **This was a bug in my scratch script only.** I rewrote the check with bounded loops and r prime to 210.

**Independent engine** (`/tmp/xrb/r2c/indep.py`, SymPy, bounded loops, outside the repository).
* **(1) A new twin instance**, not the note's: r = 11, 19, 59 (all prime to 210), k = 12331 ≡ 3 (mod 8),
  b = 5, 9, 29, L = 1305, q = 13.
  * Primes t: j=0 gives t = 6634079; j=1 gives t = 1973129. Both p_j ≡ 1 (mod 840), and (p_j/r_i) = −1 for every i. As in
    the note, primality of p_j was not tested.
  * There are 2608 divisors, and residues were computed from the actual big integers.
  * Moments go from 340080 / 188928 / 37744 / 58608 / 11584 / 6256 / 0 to +1 at every nonempty mask.
  * The complementary transfer is exactly ∅ → full, and the formula L/b_J − 1 + j holds at all seven masks.
* **(2) The high-cut deletion mechanism** at p = 60017, D = p^{.26}, p^{.4}, p^{.5}, over every k < p with k ≡ 3 (4).
  * For every row with an opposite pair at some d ≥ D (4285, 1285 and 409 rows), I asserted X = auv·(…),
    d | p + 4au², and 4au | p + dh.
  * Rows/(p/D) is 1.21, 1.73 and 1.66, consistent with p^{1+ε}/D.

## F. Optional

* **§18 pressure instance.** r = 19, 31, 79 does **not** satisfy the stated sufficient congruences:
  * 31 ≡ 79 ≡ 7 (mod 8);
  * none of the three is ≡ 1 (mod 105);
  * b₁ = 9 has no private prime.

  It does satisfy the properties actually used: b_i odd, b_i ∤ lcm_{j≠i} b_j (9 ∤ 195), k ≡ 3 (mod 8), and 1+k a unit
  mod 105. Say this, or state the construction with these weaker hypotheses: "private prime" can be weakened to
  b_i ∤ lcm_{j≠i} b_j.
* **§17 Theorem.** p ≡ 1 (mod 8) is not needed beyond p ≡ 1 (mod 4) together with k ≡ 3 (mod 4). The statement
  "(1+O(exp(−.08n)))" could note that the inversion actually gives 2·exp(−.09n).
* **§17.1.** Write the bound as (m − 2t − 1 − o(1))‖F‖²_θ.
* **R3 proposal.** It is unreviewed here, being labelled "not a theorem". Its own instruction to check JOINT first is
  appropriate.

## What I did NOT check

* Uniformity constants of the GRH explicit formula at the stated conductors. I used the standard smoothed bound, as in my
  §2 review.
* The quoted literature on Dickson.
* Any numerical analogue of §17. Its sizes (m ≈ L/(25 log L) primes of size L²⁰) are out of reach.
* The R3 Hall-type proposal.

## Promotion recommendation

* **STATUS:** none.
* **WAVES:** a NULL line, for example: "BRIDGE R2c (rel. GRH): ≥ p^{.75} forced actual rows k ≈ p^{.8} whose divisor
  (residue, tag) laws are uniform on every cut ≤ exp(cL/log L), with strictly positive low-order pooled form, while every
  cut ≥ p^{.26} is empty (elementary deletion ≪ p^{1+ε}/D). Integer twin inputs (prime twins rel. Dickson) differ by one
  pair moved ∅ → full, with all proper-cut moments +1."
* **Correction.** The R2b review's moment-rarity sentence must not be quoted in masters as stated; use the scoped version
  in §A.
