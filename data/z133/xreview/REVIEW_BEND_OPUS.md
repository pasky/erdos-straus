# REVIEW — z133 BEND at `ef7026559` (independent hostile cross-lab Opus review)

Reviewed: `git show ef7026559:notes/z133/BEND.md` (§§0–5). The diff `64dabdfcc..ef7026559` has no BEND scripts or data: the lane note is the whole artefact. Inputs were read at `ef7026559`: z131 PRIMITIVE (all), z129 CHARGE §§1–4, z130 HEIR (all), z132 HUB §0, FRONTIER §7 "Sustain whole-debt decreases". HOP §7 was read at `05aa09888`.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in the main deductions. The fixes concern scope, labels and form. The most substantive one is F1: only the *exhibited* minimizer at the third level pays b.

**Triage: NULL (partial descent).** I agree; there is no STATUS delta. A FRONTIER §7 comparison line is fine with the wording fix F6. **No CLAIMED proof of ES. No major flaw.**

## 1. Coverage

* **Checked line by line by hand:**
  * §1 three-row arithmetic: integrality, `k≡3 mod 4`, directness, the `x=B I` identities, gcds before and after square reduction, and the CHARGE §3 (2) exponents.
  * §2 in full: the `t` progression, the bank sizes, the budget (5), the class modulus N, the GRH count and equidistribution of q, the CRT cosine bound, Markov/Erdős–Turán, the arc length, and the incidence and multiplicity count.
  * §3 parameter interface to PRIMITIVE §3 and its deletions 1–2, with all union-bound exponents.
  * §4 smooth-part, rough-part and Cauchy count.
  * §5 parameter interface to HEIR §§2–3 under `L→Z, w→v`.
* **Replayed independently.** All replays were single processes, `ulimit -v 1e6`, `timeout 45`, in a `mktemp -d` scratch dir. No scripts were committed.
  * **(R1) The note's EVIDENCE.** I re-implemented the stated enumeration at FAN's p. Primality and `p≡1 mod 840` are confirmed. I got **exactly 266, 266, 138** instances for rows 1/2/3. All asserts passed: direct level, `k≡3 mod 4`, credit and debt from `d=(u,x/F)`, the reduced gcd `D_CH`, `W=debt>1`, and both CHARGE (2) inequalities in exact integer form. I also asserted `tI=ph+AH²` with `(H,I)=1` on row 1, and `mI=p+(AH/g₀)b²` with `(I,b)=1` on row 2.
  * **(R2) Competitor enumeration, which the note explicitly did not do.** At `p=10²¹+1521` (prime, `≡1 mod 840`) I generated BEND-shaped rows, kept those passing CHARGE (2), factored x, and enumerated **every** lift with debt ≤ the claimed minimum: all `G|x`, all `d|x/G`, all `h` with `(h,x/(Gd))=1`, both types.
    * Results: rows 1/2/3 had **18/9/3 locked rows, 30/30 verified**. Each claimed debt is the exact unrestricted minimum. Every minimizer is Type II with `Gu²=R`, and every minimizer credit is divisible by `g·D_CH`.
  * **(R3) Toy chains.** I built **108 toy chains** `(A,t,H,g₀,b,s,G,c)` that satisfy all of (3) simultaneously. All chain identities and directness assertions passed. Of the rows in these chains, 39 pass the lock, and 39/39 have their minima confirmed by exhaustive enumeration. That includes 1 chain where all three locks hold and are verified.
* **Not checked:**
  * WIDE/CORREL/Hughes proof internals, which enter through PRIMITIVE §3. I checked only that BEND's parameter changes stay inside the ranges PRIMITIVE expresses in U, l and L.
  * The PRIMITIVE §1 lemma proof and the HEIR §§2–3 proofs, taken as inputs.
  * The GRH inputs.
  * Onset, which is vacuous anyway, and priority.
  * Asymptotic-regime numerics: no toy can reach `√W>10²⁰ log W`.

## 2. Main deductions: hand checks

### §1 parameters
* At the lower endpoint, `w≥10²⁰√W log W`, so `w/log w≈2·10²⁰√W` and `Z≈4·10¹⁶W≥10¹⁵W` ✓.
* Since `w≤W`, `l≤L≤T^{10⁻¹⁵}`. This matters for E's dyad count `(l+Z)2^{−100Z}≤T^{−10}`, which is fine. It is a genuine difference from PRIMITIVE, where `l≤e^Z` held for free.
* `Z≥w` eventually. This gives `m₀≥exp(−2K)≥T^{−.002}`.

### Row arithmetic
* **Row 1.** `tx=pAh+A²H²`, so `x=AI` and `d=A(H,I)=A` ✓.
* **Row 2.** `D_CH=(AH/g₀)(b,I)=AH/g₀`, so the credit is AH, and **every** minimizer's credit is divisible by `g₀D_CH=AH` ✓.
* **Row 3.** `D_CH=a(bs/G)(c,aI)=a·bs/G`, so the debt is c ✓. The reduced minimizer has credit `bs/a` (see F1).
* **Lock exponents.** These are `p^{.16}` and `p^{.56}` against `k≥p^{.96}` ✓. The exponents would still hold at `X=p^.05`, so `.04` is merely conservative.

### §2
* **t progression.** `(4A−1,8A²)=1` and `h≡1 mod 2A` ✓. The main term is `T^{.1}/A²≥T^{.08}`, against an error of `T^{.05}L²` ✓.
* **Budget (5).**
  * D, E and A together give `log R≈4.04·10⁵ Z log Z+O(Z)` ✓.
  * `log P≈3·10¹⁰Z(log Z)²` ✓.
  * `Z(log Z)²≤4·10⁻²⁴w²`, which is `<log U` ✓.
* **Class modulus.** `N≤16T^{.22}≤T^{.23}`. The pairwise coprimality of `4g₀A², t, rad h` holds ✓.
* **Sign-avoidance claim.** At most one root sign fails per prime ✓: `4AH≡1` with `16A²H²≡−4p` excludes the opposite sign.
* **Distribution of q.** The relative error per class mod `NP` is `X^{−1/2+o(1)}`. Summed over the `φ(P)` classes it is still `X^{−1/2+o(1)}` ✓.
* **Fourier coefficient.** It is exactly `∏_r cos(2πi z_r[(m/r)⁻¹]_r/r)`, by CRT and uniform signs ✓.
  * The mean `|cos|` is at most `√(½−1/(2(r−1)))<1/√2`, which gives `exp(−.3466(J−o(J)))` ✓.
  * Markov at `e^{−.1J}` and the union over `i≤e^{.03J}` cost `e^{−.2J}` ✓. Erdős–Turán then gives `O(e^{−.03J})`, which beats the stated `e^{−.02J}` ✓.
* **Arc length.** It is `≥1/(64RAV)≥e^{−.00046J}` ✓, and it lies inside `[0,1)` since `m>32AVX` ✓.
* **Incidence count.** `|Ω|/(Nl)` divided by `O(L/l)` gives `≥|Ω|/(NL)≥|Ω|T^{−.24}` ✓.

### §3
* **Fit with PRIMITIVE.** `S=T²=e^{2Z}≤U` and `B≤U` ✓, so `s,u,|s−u|≤U` and `4suB≤4U³` remain inside PRIMITIVE's U-expressed bounds.
* **Conductor loss.** It is `L^{O(1)}=e^{O(W)}`, which is dominated by `l^{.05}` ✓.
* **Chebyshev.** The exceptional set costs `O(T^{−1.998})`, leaving `≥T^{1.9}` negative multipliers ✓.
* **Deletion 1.**
  * Jacobi positivity: `(r/n)=(n/r)(−1)^{(r−1)/2}=1` since `n≡−1 mod 4r` ✓.
  * The extra annihilator gives `f′f″|n`, so `min≤√n` ✓.
  * Mass `≤2/f` needs `f≤X/B` ✓.
  * Union over s gives `2T²T^{−10}` ✓.
* **Deletion 2.**
  * Hypotheses: `K≥10⁵log Z` and `w₁≥Z(log Z)³` ✓.
  * Each list costs `T^{−300}/P′`. The union over `s, g, M, e` is `T^{2+70+1+1−300}` ✓.
  * Rounding is `X^{−1+o(1)}` ✓.
* **Interval.** `MnT^{−8}≤8XT^{−5}<Y/T` ✓, and `I₀⊂(1,b)` ✓.
* **Divisibility of c.** `A|c` is compatible: A is a unit mod n, and the lemma forces `(a,M)=1` ✓.

### §4
* The number of n with smooth part `B₀>X^{.1}` is `≤8XT²·T²·e^{−V₀/10}`, with `V₀/10=10¹³Z(log Z)²≫log B` ✓.
* The rough part has `≤25V₀` prime factors since `L/l=25`, so `Q` has `exp(O(w²))` choices ✓.
* `∑N_G²≪X l^{O(1)}` via the Euler product `∏(1+6/r)` ✓.
* Cauchy with the injection `b↦(c,G,s,Q,B₀)` gives `|C|≥N_b²/(X e^{O(w²)})` ✓.

### §5
Under `L→Z, w→v` the HEIR constraints all hold:
* `J_{R′}≥Z^{.56}` ✓.
* `log M₁=O(Z^{.8}v⁴)=o(Z)`, so `M₁≤T` ✓.
* `log M_{i+1}=O(J_i/v²)` ✓.
* GRH at `Y=Z⁴⁰` with modulus `≤e^{.02N_i}` ✓.
* `log P_{i,s}=30vJ_i=o(N_i)` ✓.
* The next-stage normalized length is `≥e^{−.002J}` ✓.

Coprimality via `M₁|b` is correct and necessary at this scale, and the note says so explicitly; that is good. The labels (7) as CONDITIONAL and the honest limits paragraph are appropriate.

### §0 claims
* At `X=p^.04`: `T/2>exp(10⁻²⁵(W/log W)²)` and `4V` is larger still ✓.
* Both ratios exceed every fixed power of L ✓.
* The population is `X exp(−O(W²))` ✓.

## 3. Challenges and plausible failure points

* **(a) Whole-debt claim at the second move.** CHARGE §3 gives every minimizer at row 3 a credit divisible by `g·D_CH=bs/a`. This contains b only if `a|s`, which is generically false, since `a|D` has primes of size `~Z²⁰`.
  * **(R2) shows it concretely:** at `p=10²¹+1521`, label `n=71`, `G=9`, `bs=18`, debt 10, the minimizer credits are {6, 18}.
  * So only the displayed lift credits b. This matches the campaign convention ("a displayed minimizer must credit the preceding debt", FRONTIER §7) and PRIMITIVE §1's explicit caveat. BEND omits the caveat, and §0 ("carry … two whole debts") reads stronger than proved.
  * At the *first* move, every minimizer does credit AH ⊇ H.
* **(b) Is §3 really "relative to PRIMITIVE"?** No: it re-runs PRIMITIVE §3's *argument* with `S=e^{2Z}`, `Z≍w²/(log w)²`, instead of `(log p)²`. I found no quantity that breaks; everything PRIMITIVE expresses in U is unchanged. But this is a new parameter instance. The PRIMITIVE reviews (C–E) checked it only at `S=(log p)²`, `B≤U`. The label should say so.
* **(c) Supplied composite t in (2).** The arithmetic works: the "each prime power" sign choice and `(H,I)=1` via `(H,ph)`. Prime factors of t may coincide with primes of D or E; I found no conflict, since `n≡−1` at primes of b and row 1 is independent.
* **(d) Population versus ratio.** The ratio gain is purchased with a population of `X e^{−O(W²)}` against HUB's `X L^{−.13}`. The note says so; the comparison is correct.
* **(e) Novelty.** In substance this is PRIMITIVE with T promoted from `log p` to the method's true ceiling `exp(cw²/(log w)²)`, set by `log B≲Z(log Z)²<log U`. It also adds the A/t prescriptions and the price-absorbing first move. Fine for NULL; it is not a new mechanism.

## 4. Required fixes (by location)

* **F1 (§1 "use the unreduced lift" paragraph; §0 Result/Scope).** State that at the third level only the exhibited minimizer has credit bs. Every minimizer has credit divisible by `bs/a`, which need not contain b, so the second "whole-debt" move is in the displayed-minimizer sense. At the second level every minimizer credits AH. Mirror PRIMITIVE §1's sentence.
* **F2 (§0 Label).** Say that §3 is PRIMITIVE §3's proof re-parametrized here (`S=T²=e^{2Z}`, `B≤U`), not a quotation. PRIMITIVE's review covered only `S=(log p)²`. Likewise, §2 adapts PRIMITIVE §4 (the new A, t, h classes and the V-shifted dyad), and §5 uses HEIR §§2–3 at bank scale `L→Z, w→v`.
* **F3 (§0 intro, HOP link).** `notes/z133/HOP.md` is not in the tree at `ef7026559`, and its pin `05aa09888` is not an ancestor. The link dangles until integration; integrate after HOP, or pin it explicitly.
* **F4 (§5 last paragraph).** "This improves the entrance scale of the later banks over … modulus `≤L^ε`" is asserted, not proved. Label it Assessment or give the one-line comparison.
* **F5 (§5).** State explicitly `N_i=⌈J_i v³⌉`. Note that HEIR's ranges `(Z³⁰,2Z³⁰]` and `(Z⁴⁰,2Z⁴⁰]` overlap those of P and E. Avoiding M₁ in P is stated; the overlap of E with `D_i` is harmless and should be said once.
* **F6 (Triage).** Change "may both exceed" to "both exceed (PROVED rel. §0 inputs)". In the comparison, cite DUAL §5 (`4L^.58`, `L^.35/2`) as the previous best whole-debt ratios on the FRONTIER line.
* **Nit (§1, row 1).** `(H,I)=1` needs only `(H,p)=1` and `(H,h)=1`; `(H,t)=1` plays no role there.
* **Nit (Review line).** Update the line with this review.

## 5. Falsifier screens

F1–F4 are correct as stated. At an odd unit square, `(−p/t)=(−1/t)=−1` for `t≡3 mod 4`, so no launch label exists, and `(n/p)=−1` is impossible. No claim is made at 8/131, 8/241, 4545, or at the restricted cases 409, 2521 and 3361.
