# REVIEW_FORCE_OPUSD — hostile cross-lab review of z132 FORCE at `967658814`

Reviewer: Claude Opus (independent; the author is Astra). Object: `git show 967658814:notes/z132/FORCE.md`, i.e. the
diff `56c7c4578..967658814`. That diff touches only the note: there are no scripts or data. Focus: the new §4
(unconditional variant). §§1–3 were re-checked line by line as well, because the earlier commit carries "Review: none".

**Verdict: ACCEPT-WITH-FIXES.** The fixes concern form and scope wording. I found no mathematical gap.
**Triage:** I agree with BARRIER-SCOPED (one FRONTIER §6 line); STATUS delta none. **No CLAIMED proof of ES; no major flaw.**

## 1. Quantifiers (what exactly is proved in §4)

Fix J ≥ 1, then an odd prime C > 3J with (2/C) = −1. Then fix B₀ and the primes r_i, all depending only on J and C.
There are arbitrarily large primes ℓ, by Dirichlet in one progression mod `8C∏_{q≤B₀}q∏r_i`. For **each** such ℓ there are:

* M = M(J,C,ℓ), supported on the primes ≤ B₁ and on f;
* a reduced class a₀ mod M;
* constants X₀(J,C,ℓ) and c(J,C,ℓ) > 0.

These satisfy two statements.

**(i) On the progression, before any sieve.** Every p ≡ a₀ (M) with p > Jℓ is ≡ 1 (840) and has least nonresidue ℓ
and ★. At such p, no (1) has m or d supported on primes ≤ B₁. In particular there is no full-credit Type I lift at k < p
with quotient a ≤ Jℓ.

**(ii) After the sieve.** For X ≥ X₀, at least `c·X/(log X)^{K+1}` of the primes p ∈ (X,2X] in this class have the
following property: every (1) with ab ≤ Jℓ forces **both** m and d to have a prime factor > Z_p = p^{1/(10000K)}.
Here K = #{(a,b) : ab ≤ Jℓ} ≍ Jℓ log(Jℓ).

The order of choices is J → C → (B₀, r_i) → ℓ → (B₁, f, R, M) → X. For a given p the statement concerns only its own ℓ,
and nothing is uniform in ℓ. X₀ is at least M^{O(1)} ≥ e^{cJℓ}, so these p satisfy ℓ ≪ log p. Z_p exceeds B₁ only once
log p ≫ K log B₁. The note states this order, in §0 and §4.3, but not the consequence ℓ ≪ log p (fix S2).

## 2. Line-by-line checks (hand-checks unless noted)

**§1 sign lemma (2).** Re-derived both parity cases.
* y odd: then m ≡ 3 (4), and m ≡ 7 (8) when 2 | ab.
* y even: 4 | m forces 4 | a+b, hence ab ≡ 3 (4). If 8 | m, then ab ≡ 7 (8). Jacobi reciprocity then gives
  (−ab/M) = (M/ab).
* y = 0 is automatically impossible: it would force ab = 1 and 4 | p+1.

(m,ab) = 1 and (m,p) = 1 need only ab < p. Correct. *Replayed:* brute force over 25 primes p ≡ 1 (8) in (200, 2600),
all coprime pairs with ab < min(p,300), all divisors m and α ∈ {1,p}. 16,297 solvable instances of (1), **0 violations**
of (2).

**§1 common-factor reduction.** I checked the following:
* s² | m;
* N ≡ −α(y/s)² mod 4(g/s)²AB;
* (N, g/s) = 1, which uses g < p;
* N | Ap+B.

*Replayed:* 30,812 explicit noncoprime solutions (m,y) over 10 primes, **0 failures** of any of these conditions. In §4
the new complement d s²/g gains only primes of g ≤ Jℓ, so small support survives in both directions. Correct.

**§1 lift identities.** I checked `ka = b + dy²` for x = Gdb and k = 4x − p. In PUSH §1 notation the lift is
F = G, u = dy, with gcd(u, x/F) = d·(y,b) = d. That gives credit Gd and debt y. The full-credit translation gives
k | 1 + αdy², with α = p for Type I and α = 1 for Type II. Correct.

**List (4) completeness.** For coprime a,b with ab ≤ Jℓ and ℓ | a+Cb, I verified that min(a,b) ≤ N and c ≤ N. The pairs
with ℓ | ab number at most 2J², and the two families are disjoint. *Replayed* for (J,C) ∈ {(1,5), (1,11), (2,11),
(3,13), (4,29)}, with three primes ℓ ∈ [10⁴, 3·10⁴] each, ℓ ≡ 1 (8) and ℓ ≡ 1/2 (C). Results:
* missing pairs: 0;
* ℓ | ab pair counts: 2, 6, 10 and 14, all ≤ 2J²;
* the least price among pairs with ℓ | a+Cb or ℓ | ab equals (2ℓ−1)/C exactly;
* the first h with ℓ | h + C equals ℓ − C.

**§4.1 local digits.** I checked the following:
* At q ∈ (B₀,B₁], q ≠ ℓ, at most 2N² + 2J² classes are excluded, and fewer than (q−1)/2 square classes are available.
  This holds because B₀ > 4N² + 4J² + 3. When q | ab there is no condition.
* Least nonresidue ℓ: χ(ℓ) = (C/ℓ) = (ℓ/C) = (2/C) = −1, and every q < ℓ is a residue by the prescriptions.
* ★: 4R·B·C₀ − R − B = Bf − R = p. The class −R mod f is a unit, and f ∤ ap+b because 0 < aR − b < f.

**§4.1 three cases** (re-derived independently):
* **A**, ℓ ∤ ab(a+Cb). Every prime q ≤ B₁ with q ≠ ℓ has χ(q) = +1. The sieve removes (B₁,Z_p], and f is harmless.
  So χ(m) = 1 and χ(ab) = 1, which contradicts (2).
* **B**, ℓ | a+Cb. Then r_i divides the coordinate L_i(ℓ). The small support is ℓ together with primes ≤ B₀; all of them
  are squares mod r_i, using r_i ≡ −1 mod 8∏q, reciprocity, and ℓ ≡ Ce/c or e/c. Also ap+b ≡ e or ep mod r_i, which is a
  square because p is a square at r_i ≤ B₁. Since r_i ≡ 3 (4), the classes −1 and −p are nonsquares. This settles both
  sides (m or d).
* **C**, ℓ | ab. C ∤ ap+b because 0 < 2e+j ≤ 3J < C. All primes q ≤ B₀ with q ≠ C are squares mod ℓ, since ℓ ≡ 1 (q)
  and ℓ ≡ 1 (8).
  * ℓ | a: χ(m) = 1, so α = 1 fails; m is a square mod ℓ while −p is not.
  * ℓ | b: ap+b ≡ ep (ℓ) is a nonsquare and χ(ap+b) = −1. In either support case χ(m) equals the class of m mod ℓ. This
    is incompatible with α = 1 (which needs χ = −1 with a square class) and with α = p (which needs χ = +1 with a
    nonsquare class).

All correct. In §4 the r_i need no mutual prescriptions, because the avoidance at q = r_j already prevents r_j | ap+b.
That remark is correct.

**Type I corollary.** From ka = 1 + pdy² and k < p we get dy² < a, so d < a ≤ Jℓ < B₁. This holds already before the
sieve, on the whole class mod M. Correct.

**Type II caveat.** k = 1/a + (p + 1/a)y²/m. After the sieve m > Z_p is forced, giving the stated bound. The honest
statement that Type II is not fully excluded unconditionally is correct.

**Activation.** h = ℓ − C is the first h with ℓ | hp+1. The cheapest coprime active price is (2ℓ−1)/C, attained only at
(e,c) = (1,2), since c ≡ 2e (C) and C ≥ 5. Pairs with a common factor below that price contain only positive primes.
This holds unconditionally for small-supported negative divisors; the note correctly flags that a large negative prime
could activate a cheaper shift. Unflagged but harmless: pairs with ℓ | b are genuinely active via ap+b itself, at price
≥ ℓ > (2ℓ−1)/C.

**§4.2 sieve.** I checked each of the following:
* ρ(q) ≤ K, and g(q) ≤ 1/2 because B₁ > 2K + 2.
* P_i ≥ e^{−2λ_i} ≥ e^{−4K}. This uses 1 − x ≥ e^{−2x} for x ≤ 1/2, which the note leaves implicit.
* The Bonferroni parities: n_i is even, U_i − L_i = Σ_{ω(d)=n_i} 1_d ≥ 0, and its model mean is e_{n_i}(g) ≤ λ^n/n!.
* The pointwise telescoping inequality. It needs only 0 ≤ I_j ≤ U_j, and U_j ≥ I_j ≥ 0 holds.
* The model expectation factorises over disjoint bins, giving ≥ ½∏P_i ≫_{K,B₁} (log Z)^{−K}.
* Coefficients are O(#bins) = O(log log X).
* Support: Σ2^{−i}·100(K+i+1) = 200K + 400 ≤ 600K, so d ≤ (2X)^{.06} ≤ X^{.07}.
* The Cauchy–Schwarz split. Bombieri–Vinogradov applies to the moduli Md ≤ M·X^{.07}, with M fixed. The trivial bound
  E_{Md} ≪ X/φ(d) and ∏(1 + K²/(q−1)) ≪ (log X)^{K²} complete it. Taking A > K² + 2K + 4 absorbs everything.

*Replayed numerically:*
* `Σ_i e^{4K}(2eK/n_i)^{n_i}` ≤ 4·10⁻³¹² at K = 1. The largest log term is ≤ −2.8·10⁶ at K = 10⁴, so far below ½.
* The support exponent 200K + 400 ≤ 600K for all K ≥ 1.
* Σ_{y<q≤y²} 1/(q−1) ≤ 0.69 for y ∈ {3, 10, 30, 100, 300}, so λ_i ≤ 2K holds with room.

The argument is a correct elementary fundamental lemma in dimension ≤ K at level X^{.07}. An exponent of order 1/K is
intrinsic to any sieve lower bound of dimension K, so the 1/(10000K) is not wasteful in kind.

**Dickson alternative (§4.1 end).** With all valuations through B₁ fixed and one Dickson use for p and every Q_{a,b},
each ap+b becomes F·Q with F B₁-smooth and Q prime. So one side of every factorization is B₁-smooth. Admissibility
holds: there are at most K+1 < B₁/2 forms, and f divides the slopes but not the values. Correct.

**§§2–3 (conditional) spot re-check.** I checked the following:
* The ordering r_i before r_j when S_j(z_i) = 0. This uses z_i = (C−1)e_j/c_j < z_j, and with both primes ≡ 3 (4) it
  gives (r_i/r_j) = −(r_j/r_i) = −(−1/r_i) = 1.
* Facts 1 and 2. Here S_i(ℓ) ≡ e_i mod r_i, and the sums in (5) are prime to C and to the r_i.
* The case analysis on (7). It holds, with Q ≡ 1/ℓ mod r_i, Q ≡ 1 mod ℓ when ℓ | a, and Q ≡ p mod ℓ when ℓ | b.

I found no gap.

## 3. Required fixes (by location)

* **R1 (§0, Result (§4)).** "every full-credit Type I quotient exceeds Jℓ there" should read "...at every direct level
  k < p (quotient a = (1+pdy²)/k in §1's notation)". The deduction uses k < p.
* **R2 (§4.2, Mertens sentence).** "since we used a sufficiently large B₀" should be **B₁**, since the bins lie above B₁.
  Better still, state λ_i ≤ K·Σ_{y<q≤y²} 1/(q−1) ≤ 2K for y ≥ B₁, and add "using 1 − x ≥ e^{−2x}, x ≤ ½" for P_i.
* **R3 (§4.3 / §0 Scope, framing).** Say explicitly what the unconditional part is.
  * Statement (i) is a fixed-progression congruence fact for each fixed ℓ, of the same nature as B1, i.e. a local
    obstruction mod M.
  * The content beyond B1 is twofold. First, the price menu scales with the input's **own** least nonresidue for every
    J; this is not a menu fixed before ℓ. Second, the sieve upgrade gives a power-size prime on both sides.
  * Add the comparison with z126 `notes/z126/WILD3.md` Thm C (fixed-L progressions with least nonresidue L and ★ that
    defeat finite trees fixed before L). It is the closest existing fixed-ℓ progression barrier, and §4.3 currently cites
    only z111 STEER, z126 WILD and B1.
* **R4 (§0 Review line).** Update the line from "none" once this and any other reviews land.

## 4. Suggested (non-blocking)

* **S1.** The §4.2 sieve could add one sentence noting that it reproduces the standard Fundamental Lemma of sieve theory
  (Brun's sieve; see Halberstam–Richert, *Sieve Methods*, Ch. 2) combined with BV. This gives the reader a cross-check.
* **S2.** State that the constructed p satisfy log p ≫ Jℓ, through M and X₀, so ℓ ≪ log p. This makes clear the result
  does not contradict, or touch, any least-nonresidue upper bound.
* **S3.** Mention that the pairs with ℓ | b are active through ap+b itself at price ≥ ℓ, consistent with the minimal
  prices.
* **S4.** The links `PUSH.md` and "PUSH §§1,6 at `da8854de0`" do not resolve on `side-agent/z132-force` at
  `967658814`, because PUSH lives on another lane branch. Make sure they resolve after merge.

## 5. Coverage pinned

* **Checked by hand:** all of §1, §4.1, §4.2 and the Dickson alternative; §§2–3 at the level of every case and sign
  computation; the §0 labels and scope against the proofs. The label "PROVED rel. Dirichlet, reciprocity, CRT,
  Bonferroni, Mertens, PNT, BV" is accurate. The §§1–3 label "CONDITIONAL on Dickson (two uses)" is accurate.
* **Replayed:** the computational checks in §2 above, run with `uv run --offline --no-project --with sympy`,
  `ulimit -v 2000000`, a 300 s timeout and one process, in a `mktemp -d` scratch directory. Scripts are not committed.
* **Not checked:**
  * No instance of the actual construction. M involves the primorial of B₁ > 2Jℓ with ℓ > e^{B₀}, so it is infeasible.
  * The F1–F4 screens beyond plausibility; they are vacuous for a barrier.
  * Whether any PUSH or SHOULDER lane statement depends on the excluded quotient range.
  * The priority or novelty of the sieve itself, which is standard.
