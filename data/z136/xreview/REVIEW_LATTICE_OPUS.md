# Hostile cross-lab review — z136 LATTICE at `3b6720631`

Reviewer: Opus 5.5 (Claude), independent of the Astra author. Object: `notes/z136/LATTICE.md` at `3b6720631`
(the diff `fe0055107..3b6720631` touches only this note; there are no scripts or data). Scope requested: §§0–6 with the
exact reduced-numerator formulation, all-height static analysis including the switches, the actual lower bounds and the
scopes. I also read §§7–8.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in the main deductions. All required fixes are about form,
label or scope. No CLAIMED proof of ES. Triage **BARRIER-SCOPED** agreed. STATUS delta: none.

## 1. Coverage

**Checked by hand, line by line:**
* §1: the three faces S/X/Y (Z and lowest terms, including R>p on S); the "actual exit" equivalence; the both-ways proof
  of (1) (R | A+pB and AB | C, coprimality of (A+pB)/R with AB); the d=v=1 trivial packet giving product ≤ R ≤ 3ℓ; the
  STAND-retention remark R₀/(R₀,R)<ℓ ⇒ ℓ | R.
* §2: the reduction (4), including t | R, uv₀ | Z, m | hv₀+ju, (m,hj)=1 and g = nZ/(uv₀). The p∤uv₀ S-case: nBD ≤ (2/3)th,
  the identity (4nBD−th)A = tjB+n, the count L^{β+o(1)} of p-independent labels, and the deletion of marks. The p | uv₀
  S-case (5) and its coprimalities. The profile and the least nonresidue via reciprocity (all of 2, 3, 5, 7 are residues for
  p≡1 mod 840). The ★ second-moment step. Class cost (6).
* §3: the exponent T(P^c) ≍ L^{a−1}. The Euler-product bound (7). The randomized sieve majorization in (8)/(9): survival
  ≥ weight because z<1; ∏(1−(1−z)ρ/r) gives T^d; the primality factor log L/L; slope primes have bounded reciprocal mass.
  The short-divisor device (10) (the smallest ⌊δs⌋ primes have product ≤ d^δ). (11) and the dyadic sum ∑T ≍ L^a. The
  harmonic F-moments under triple and τ-pair measures, and the Hölder removal of F "in an exponent upper bound".
* §4: the class mod m; the reduction to ∑F(R)τ₃(C)w(C)/R; D ≫ X^{1/3}; the length condition with q ≤ X^{.06}; the dyadic
  integral ∫x^{3z−1} giving L^{3a}. The P⁺(R)>Y step: the unweighted bound up to exp(L^{κ'}), Rankin at 1/log Y for
  smooth R, and Cauchy.
* §5, all four cases: identity (13) and the positivity of s; (E,tjB)=1 in Case 1; (14), including n ≪ ptjB/R; (s,th)=1
  and (s,tj)=(4,tj). For each case I checked the fixed variables, the progression step, the parameter length (P^.09, P^.25,
  P^.19, P^.19, P/(3H)), the slope of p, the weight split and the distinct zeros. I checked the exponent bookkeeping, which
  gives L^{3a}/q in each case, and (15)/(16) including the √(thX) split. On the congruences at q: linear cases give one
  class; the quadratic in Case 4 (small s) gives at most two classes, with the leading-coefficient degeneracies handled. In
  the Y-smooth F₀ argument I checked the class count (17), including the square-root bound at prime powers and the prime
  divisors of t, and Rankin (18), which gives exp(−.01L^{1−κ}+O(√L)) against L^{O(1)}.
* §6: the derivation of (19), including i∈{−1,0,1} on X and i=0 on Y. The largest-factor elimination, with exponent i+s
  on X and x ≡ (4uv)^{−1} on Y. (20) with the m-sum L^{2κ}/q. All six (21) shapes give binomials G with exponents 1 or 2,
  for example h+4jDB², hA+jB, 4hA²D+j. The F-restoration in (22) uses blocks ≤ X and the divisor-power moment. The q
  averaging gives L^{β+5κ−1}, and 5κ<1+2a ⇔ κ<1/3. The spent-factor variant gives β+2a+κ and β+5κ/2, both ≤ β+3a.
* §7: the static construction (R₀r | du+pv, uv | e, (du,v)=1 ⇒ (1) with g=1) and the distinct nonzero classes. The pair
  mass ≫ L²φ(R₀d)/(R₀²d), so μ ≍ L²/(R₀d) ≥ L^{ε}. BV with τ-weights via Cauchy. The 2k-th moment, the CRT error, and the
  union over O(L³) pairs. For the moving payments: σ = .99 log L − log log L; the tails j ≥ 4 log L (giving L^{−1.58}) and
  j < .95 log L (Poisson rate ≈ 8·10⁻⁴·log L: positive but tiny); independence for words of different support; joint
  probability ≤ |G[2]|/|G|² for equal support; M ≫ L^{.0437}.
* §8: the exponent (2) closes all sums, and its stated scope is correct.

**Independent replays** (scratch `mktemp -d`, uv + sympy, `ulimit -v 4e6`, each under 45 s):
1. Symbolic checks: (13) from (5); the Case-1 E identity; Δ₀ = 16D²n²+16Dsth on the line sB=n+thA; and the ★ identity
   4/p = 1/(BJ′)+1/(pJ′)+1/(pBJ′) for p = B(4J′−1)−1. All are exact zeros.
2. Brute-force enumeration of reduced decompositions R/Z = y/U+v/V with yv ≤ 30, on face S with p ∈ {17,41,73,89,97,113}
   and R ≡ 3 (4), R < 90. There were 2152 decompositions (1311 with p | uv₀, 841 with p∤uv₀). On every one I checked (4),
   (5), every stated coprimality, (13), (s,th)=1, (s,tj)=(4,tj) and the p∤uv₀ inequality and identity: 0 failures.
3. The same enumeration on faces X and Y (yv ≤ 20, R<p): 1944 decompositions satisfy (19), including i=0 on Y. 0 failures.
4. The equivalence in (1) on 311 random STAND tuples: 0 mismatches.
5. A planted §7 static multiplier: (d,u,v,R₀,r) = (1,1,2,33,23) and p = 1774921 ≡ 1 (840). This gives an exact ES solution
   4/p = 1/1899878590·… with all three denominators integral.
6. The pair bound for words of equal support with determinant 2: on G=(Z/3ℓ)^* for ℓ = 5, 13, 17, exactly 4 = |G[2]|
   joint hits. The bound in the note is attained, so it is sharp.

The unplanted §7 search at p ≈ 10⁷ found none. This is expected, since μ is O(1) at L ≈ 16, and it is not a falsifier.

**Not checked:**
* The clean-scale input of STEER §4 / WILD_ES §8.
* The internals of BYPASS §9.1 (16). It is cited for binomials; the shapes match its hypotheses, and it has its own
  review E.
* The precise uniform upper-bound sieve theorem used in §3 (dimension ≤ 3, arbitrary sifting sets). I accepted it as
  standard.
* Quantitative BV/Siegel–Walfisz constants, beyond checking moduli ≤ T^{.45} and R ≪ (log endpoint)^{100}.
* Priority and the comparison claims against EVERY, FERRY and BYPASS.
* The checkpoint `ebed72bbc` on its own.
* Any asymptotic-scale numerics, which are infeasible.

## 2. Assessment of the sharpest claims

* **S at all heights.** This is correct, and the "switch before sieving" in §5 is the real content. Note, however, that on
  S with p | uv₀ the heights are **automatically** R ≤ P^{2+o(1)}: Case 1 gives R ≤ P·H^{O(1)}, and otherwise (14) and
  B ≤ (n+thA)/s give R ≪ P²H³. The note does say that every variable is ≤ P³. So "no height cutoff" is true, but the
  nontrivial range is (P^.9, P^{2+o(1)}], where the label may exceed p. The §0 wording should say so (fix F3).
* **Smooth / small labels.** §4 actually proves more than §0 states. At the selected p, on S, **no** packet with
  yv ≤ L^β exists at any marked R ≤ exp(L^{κ'}), weight or no weight. Y-smooth marked R are excluded at every height. This
  is the precise form of "a prime this large in the label".
* **Moving faces and spent ratios.** Correct, with the stated R ≤ Y_p and R ≤ exp(L^{κ/2}) ranges. The (22) remainder
  is the delicate point. The averaging over marks happens before p is chosen and does not involve p, so there is no
  circularity.
* **Nonvacuity.** This is genuinely on the same primes: every deletion is o(ΔP/L) against ≫ΔP/L primes with ★. The claim
  "≫(log p)^{.04}" works with exponent margin .0437 and a positive Poisson rate ≈ 8·10⁻⁴. These are asymptotic only (the
  note already makes no effective claim).
* **Consistency sanity check.** A heuristic count of §7's static packets (≈L per p, each with weight ≈ L^{3(a−1)}) gives
  L^{3a−2}. This is below §4's bound L^{3a−1}, so there is no internal tension between the obstruction and the supply.
* **STAND inclusion (§1/§7).** STAND (2) and §2 give Q ≤ ℓ^{1+ε/2} and d ≤ 4ℓ^{.36ε} with ε ≤ 1/2, so
  R₀d ≤ ℓ^{1.43+o(1)} ≤ (log p)^{5/3}. Hence ε=1/3 works, (Q,d)=1 and Q is odd. Verified.

## 3. Required fixes (by location)

* **F1 §0 Review:** replace "none" with this review (commit and coverage).
* **F2 §0 Label:** say that WILD_ES §8, STEER §4, BYPASS §9.1 (16), MESHES §6, FERRY §2 and STEEP §2 are **internal**
  notes (internally reviewed), not published theorems. Following AGENTS §3, write "PROVED rel. … (internal review only)".
* **F3 §0 Result / §1 bullet "no upper bound imposed on R":** add that on S such packets automatically have R ≤ P^{2+o(1)},
  so the new range is R ∈ (P^.9, P^{2+o(1)}], including R>p. Also state the stronger small-label form: no packet at all for
  marked R ≤ exp(L^{κ'}) on S (see §2 above).
* **F4 §0 Scope / §2 ★:** display the solubility identity 4/p = 1/(BJ′)+1/(pJ′)+1/(pBJ′) and say explicitly that the
  selected primes are already ES-soluble by it. The barrier concerns a route, not open primes.
* **F5 §2 ★ second moment:** "at most two such primes" is misleading, since p+1 can have many prime factors in (L²,L⁴]. The
  intended statement is "pairs of such primes (Brun–Titchmarsh on Wff′)".
* **F6 §1 nonvacuity sentence:** specify that the ≫(log p)^{.04} completions have ab | N with all primes in the interval I
  of §7 (p∤ab), that they are counted up to swapping a and b, and that they exclude the zero word.
* **F7 Notation, throughout:** several symbols carry two or more meanings.
  * X and Y are both the face names and the cutoffs; the note acknowledges this, but it still hurts.
  * Δ is the profile density and Δ₀ is a discriminant.
  * F(·) is the small-prime factor and F₀ is a smooth divisor.
  * u and v appear in (4), in STAND, in §6 (the small factors) and in §7.
  * s is both the §5 cofactor and the §6 index.
  * j is a numerator, the index of τ_j and the §7 set size.
  * d is a form count, a modulus and STAND's coefficient.
  * a is the exponent, appears in a₀ and is the completion term a.
  * I is both an integral and the prime interval.
  * M is a weight index and an expected count.
  * T is the function T(X) and the §7 dyad.

  At minimum, rename the §6 index (s→ι) and the §7 set size (j→J).
* **F8 §3:** name the sieve theorem used for "uniform local upper dimension-three bound" (for example Selberg's upper
  bound, or the fundamental lemma with arbitrary sifting sets, ρ ≤ 3). Alternatively, label §3 sketch-level, as BYPASS
  does for its analogous step.

Optional:
* Say in §7 that μ ≍ L²/(R₀d), which is what (23) amounts to. This makes the L^{ε} lower bound immediate.
* Note that the 4/|G|² bound is sharp (replay 6).

## 4. Falsifier and screen check

* F1–F4 are as stated. The theorem is a necessary-cost statement at selected primes, and §8 correctly disclaims any
  transfer to a prescribed p.
* The averaging is used only to construct examples and to deny uniform supply.
* Nothing here implies ES, or a failure of ES. BARRIER-SCOPED (one FRONTIER §6 line, merged with the STAND/FERRY
  mark-retention line where the root cause is shared). No STATUS change.
