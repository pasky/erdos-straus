# Cross-lab hostile review: z124 PERIOD (Opus 5.5)

Reviewed: `notes/z124/PERIOD.md` at `3bb6bda41` (the only file changed in `903e8d724..3bb6bda41`; there are no lane scripts or data).
Reviewer: Claude Opus 5.5 (side agent z124-rperiod). The author is Astra, so this is a cross-lab review.

**Verdict: ACCEPT-WITH-FIXES.** The mathematics checks out line by line: the changed-run peel, the digit and exchange argument, the
numeric envelopes (K<1 included), the 2521 certificate and the BV counting in §5. Every required fix concerns **scope and form**.
The headline phrase "well below the head threshold" is true only asymptotically. At realistic p the new criterion and TWIST's head
test are **incomparable**, and they gain only a few tilts on each other (§C below). There is no CLAIMED proof and no major flaw.

Triage agreed: BARRIER-SCOPED / method extension of TWIST. Merge it into TWIST's FRONTIER §6 line and add a WAVES line.
STATUS delta: none.

## A. Line-by-line checks of the main deductions

**§1 setup.** λ is TWIST §5's λ because `4/L=1/D`, and `τ=1/(1−λ)=Lλ` follows from `λ(1−λ)=1/L`. I checked this numerically
at D=11, 12, 20 and 100. At D=11, `λ=.02327<.024` and `τ=1.02382<1.025`. The F₀ renaming avoids TWIST's L. However, PERIOD's
`L=4D` collides with TWIST's group name L. This is harmless, but should be said (F6).

**(2) and (3).** The identities `CF=N+eh`, `iC=bj+h` and `jF=ai+h` hold, as does `r=Lh+1=L(Cα+Fβ−eαβ)`. The latter is TWIST (2)
multiplied by L. The bound `|e|≤τ(a+b+λ)` is TWIST §5's bound after reflection. The reflection is conjugation by `diag(1,−1)`.
It commutes with Δ, negates a, b, i, j, C and F, and leaves e and h unchanged. The two inequalities in (3) follow from
`f²≤|CF|` and `|α|,|β|≤λ`. The CF=0 portal step is correct: `e≡3 (4)`, `e|p` and `0<|e|<p` give e=−1. Here `|e|<p` holds
easily, because `p≥LN−2.1N`.

**Changed-run peel (§2).**
* Set `j′=j−h/F`. Then `j′F=ai` and `C′=ej′−a=a(ei−F)/F=ab/F`, so `h′=j′F−ai=0`.
* The h=0 relations `iC′=bj′`, `ai=j′F` and `a+C′=ej′` hold, so `(U,V)` is a TWIST (3) leg.
* **Replay:** I took 3000 random instances with arbitrary `p=4Dab−e`, `h≠0` and `F|h`. In every one, `ΔU=VΔ` held as an exact
  integer matrix identity.
* Run counts:
  * On X, `U⁻¹X=A^(−kC′)X₁` replaces two runs by at most one.
  * On Y, `V⁻¹Y=B^(mF)A^(k(j′−j))Y₁` replaces two runs by two. They do not merge, because Y₁ is empty or B-leading.
  * So the total drops by at least 1 ✓.
* The C|h variant is symmetric: on X, two runs are replaced by two; on Y, two runs are replaced by at most one. The weight
  bookkeeping is unchanged from TWIST §3. A nonzero-weight leg needs a, i, j′ (equivalently C′, F) all of one sign, and that
  gives a positive winding-one pair. The peel is a genuine group factorization, not a word prefix. That is fine for generation,
  and the note says so correctly.

**§3 envelopes.** I re-derived every constant:
* `N≤p/(L−2.1)≤1.0501KL` and `|e|≤2.226KL`.
* `λ|e|≤2.286K`, and `R≥Lt−1≥(43/44)Lt` (this uses `Lt≥44`).
* `f≤10K`:
  * In the case R≥10K, `|C|≥.3728R`, and then `f≤3.29K/(.37·43/44)=9.1K`.
  * In the case R<10K, `f²<33.7K²`.
* **Unstated dependency (F2):** `K≥1/5` follows from `f≥2` and `f≤10K`. Several steps silently use it:
  * `|i|≤2(b+f)/(Lf)≤1.06K+2/L≤2K` needs `.94K≥2/L`;
  * `1/τ≤5K`;
  * `R≤Lt+1≤2.12KL` needs `KL≥5.6`;
  * `10K≤160K²`.

  All of them hold once `K≥1/5`, which is proved, but the note never says that it is used there.
* Large e: `pi+F=b(Lai−1)` is an identity, and `F|i` would imply `F|h`. The bound `|ai|≤2(a+N/f)/L≤3.18K` holds ✓.
* Smaller e:
  * `(L/τ−L/2)t≤(.53L+17.3)K` gives `t≤(1.113+.826)K=1.94K`.
  * The identity `p=LCF−er` holds, so `r|hp+FG`.
  * `G≠0` holds because `(r,h)=1` and `1<R<p`.

**Digit sign and exchange (§3).**
* On the α side, `1/A^(kn)(x)=2kn+1/x`, so `1/α=L(n+1/(2kx))` with `|1/(2kx)|≤λ`.
* On the exchanged β side, `2kY₁=2k(W′−2mn′)=−L(n′−2kW′/L)`. This is the same form with `n=−n′`. The sign is immaterial
  because only `|n−δ|` enters.
* Equation (5) is algebraically exact for complex α, β and δ: `G=−δr−(n−δ)LFβ+eβ`.
* The limit α→0 when that tail is empty gives `R≤τf`, so a nonempty tail is forced when `R>2τf` ✓.
* The second line of (5) uses `R−τf>R/2` and `2τfλ|e|/R≤λ|e|`. It sums to at most about 13.7K, below the stated 16K.
* **Replay of the disk and digit lemma:** I used 20 000 random k, m≤12 and reduced words up to 6 runs, with imaginary inputs
  from 10⁻⁴ to 10⁴. The maximum of `|α|/λ`, `|δ|/λ` and the β analogues was 0.99999999997. So the lemma is sharp but never
  exceeded.
* The WLOG `|F|≤|C|` relabels `(a,i,α,C)↔(b,j,β,F)`. This is a symmetry of (2), the definition of h and the blocking
  condition. The digit is then taken on the tape that is actually C's partner ✓.

**Equivalence bookkeeping.** "The last three imply the first with no test" is correct, through TWIST's `3⇔4, 3→2→1`.

**Count in §1.**
* For D≥p^(9/20), `K≤p^(1/10)/16`.
* There are `#(v,w)=O(K³)`.
* `vp+w≠0` because `160K²<p`.
* There are O(p^ε) divisors d of `vp+w`, and then O(p^ε) divisors of `d−1` that equal `4D·s`. Here `|Ls+1|≠1` automatically.

So the bound `O_ε(p^(3/10+ε))` is right.

**Asymmetric exit.** The positive tuple `(x,y,d,D₀)=(b/g,F/g,i/g,Dag²/F)` gives `4D₀xy−(x+y)/d=4Dab−(b+F)/i=4Dab−e=p`.
Integrality follows from `F/g | Da` ✓. I did not cross-check the comparison with LOAN §3.

## B. The 2521 certificate (§4), replayed exactly

* p=2521 is prime and `≡1 (840)`.
* The complete Type II list is `(4,161,3,1), (2,159,7,2), (2,29,1,11)`, using TWIST §4's exhaustive bounds. So D₀≤11, and no
  multiplier is ≥13 ✓.
* In N≤49, `(−p mod 4N)≤N+1` holds exactly for N=8, 40 and 49, with e=7, 39 and 27. None of the factor sums is divisible by
  its e ✓.
* The direct implementation of TWIST's head test (6) passes exactly at D=14, 15 and 17–59 in 2..59. It fails at 2–13 and at
  16, which is consistent: the D≥13 argument covers 16. The note's "D≤12 fails because of `N>4D`" argument is valid ✓.
* At D=11 I enumerated all heads with N≤79 and `|i|,|j|≤300`. These boxes contain every head allowed by the note's own bounds.
  **No blocked head even satisfies (3)**, so the residue step (`hp mod R ∈ {1,16}`) is correct but not even needed. The
  closest call, `FG≡−16 mod 43`, would need `(f,|G|)=(2,8)`, far beyond `|G|<6`.
* The López b=1 zero claim in F4 matches `B1_LINE.md` (193, 2521, 66529) ✓.
* Under (1) itself, D=11–17 are all listed at 2521. So the general theorem adds nothing at 2521, and only the D=11 special
  argument does, as §0 says.
* **Label:** these are small hand computations. They should say "hand computation, independently replayed (Opus, exact
  integer Python)" rather than leave the labelling implicit (F4).

## C. Stress test of "blocked ⇒ listed", and the practical reach (the main critique)

**Chain test.**
* Sample: 12 random primes p≡1 (4) in [2·10⁴, 6·10⁴], plus 2521 and 3361, at all `11≤D≤√p`. That is 2163 pairs.
* For each pair I enumerated, exactly, all integer heads with `|h|≤10K+6` and every divisor F of `N+eh`. I kept the blocked heads
  that satisfy the necessary inequality (3), and then applied the note's own case split.
* Results:
  * 19 851 heads survive (3).
  * Of these, 14 048 are large-e. For every one, the explicit triple `(−ai,i,F)` satisfies (1).
  * Of the 5803 small-e heads:
    * every one has `t≤2K` and `f≤10K`;
    * 3664 admit no G within bound (5), so the digit argument excludes them;
    * 2139 do admit such a G, and every one of those G yields a valid `(h,h,FG)` triple.
  * The largest `|G|/K` was 3.21, against 16.
  * Every one of the 184 (p,D) pairs with survivors is listed by a brute-force evaluation of (1).
* Coverage limit: this tests the deduction under the note's necessary conditions. It does not generate actual words in H.

**Reach. This is the substantive form problem.** I evaluated (1) by brute force, with the w-progression for each (s,v), and
compared it with TWIST's head test.

| p | D listed by K bin | head-pass D that are listed | new unlisted D failing the head test |
|---|---|---|---|
| 1000033 | all D with K≥1; 46/103 with K∈[.5,1) | 21 | 15, min 253 (√p/4≈250; head-pass min 258; (7) min 355) |
| 1000037 | same pattern | 20 | 16 |
| ≈10⁹ | unlisted fractions 359/463 (K∈[1,2)), 51/410 ([2,4)), 0/579 ([4,8)) | | |
| ≈10¹¹ | unlisted fractions 390/407, 311/410, 30/414 | | |

* Among the new tilts at 1000033, D=293 does carry a nonzero period, via `(1,854,1,293)`. So the extension is not vacuous in
  practice (EVIDENCE).
* A heuristic expected hit count for (1) is about `2560 K^3.5 log K/√p`. A factor-2 gain in D (K≈4) therefore needs roughly
  p≳10¹¹. The asymptotic claim (D≥p^(9/20)) is correct, but it describes astronomically large p.
* **The two criteria are incomparable:** some head-test D are listed under (1). The honest coverage statement is "unlisted
  **or** passing the head test".
* The counting in §5 needs θ>4/9, because the listed count is `X^(5−9θ)`. BV needs θ<1/2. The choice 9/20 sits inside this
  narrow window. It is fine, and could be stated.

**K<1.** For `K<1/2`, (1) is unsatisfiable (`|v|≥1>2K`), so every such D≥11 is unlisted. The proof then yields a contradiction for
blocked heads: large e would need `|i|≤2K<1`, and small e would need `t≤1.94K<1`. That is consistent: the theorem extends TWIST's
(7) from `p≤8D²−11D` to `p<8D²` at no cost. In the range `K∈[1/5,1)` all the constants hold, as checked above.

## D. §5 (BV)

* q=4D−1 with 210|D is coprime to 840.
* The moduli `840q` are distinct and at most `O(X^.45)≪√X/log^A X`.
* The main terms sum to `≫X/log X`, because `Σ1/D` over the dyadic range with 210|D is about `log2/210`.
* The case s=−1 forces `q|w−v` with `|w−v|≪X^.2<q`, and hence `w=v`, which contradicts `w∤v` ✓.
* For s≠−1, `gcd(q,Ls+1)=gcd(q,s+1)≤|s+1|`.
* With g=gcd(v,Ls+1), the modulus is at least `cD²/g`, and the w-sum cancels g.
* The total is `X^(9/20)·K²·K³=X^(19/20)` ✓.
* The payment `(1,(p+1)/q,1,D)` works, and the head (1,N) with h=1 fails TWIST's test since N≈X^.55/4>4D ✓.

**Small gap (F3):** the count is of **pairs** (p,D). Infinitely many distinct primes follow because each p lies in at most
τ(p+1) pairs. Say so.

## E. Other points
* §6: ν is a homomorphism onto ℤ (EISEN Thm 5.1), so the normal-closure statement is right. "Arbitrary changes of base path by
  conjugation" should read "conjugation within Θ" (F5).
* The F-screens are acceptable. F2 does not assert any even multiplier.
* "Review: none" in §0 must be updated to cite this file.

## Required fixes
* **F1 (§0 Result, §1 "in particular", "Thus if II fails…").**
  * Scope "well below the head threshold" as asymptotic, with an effective gain only for very large p. At p≈10⁶ every D with
    K≥1 is listed, and only about 15 tilts are new.
  * State the coverage as the union "unlisted or passing TWIST's head test". The two criteria are incomparable: about 20
    head-pass D are listed at p≈10⁶.
  * Rephrase the conclusion: if II fails, a nonzero period at D≥11 needs D **both** listed and failing the head test.
* **F2 (§3).** Derive `K≥1/5` explicitly from `f≥2` and `f≤10K`, and flag its four uses.
* **F3 (§5).** Make the step from pairs to distinct primes explicit (τ(p+1) multiplicity). Optionally state the window θ∈(4/9,1/2).
* **F4 (§0 Label, §4).** Mark the 2521 lists as hand computations replayed here. State that the head test is defined only for
  D≥2. Optionally note that (3) alone already excludes every blocked integer head at D=11.
* **F5 (§6).** Write "conjugation within Θ".
* **F6 (optional, §1).** Flag the L=4D versus TWIST-group-L notation clash.
* **§0 Review line.** Cite this report.

## Coverage
* **Checked:**
  * all of §§1–5 by hand;
  * exact replays of the strip leg identity, the 2521 lists, the head test and the D=11 enumeration;
  * a numerical check of the disk and digit lemma;
  * the blocked⇒listed chain on 2163 (p,D) pairs;
  * censuses of the (1) list and head-test reach at about 10⁶ (all D), and sampled at 10⁹ and 10¹¹.
* **Not checked:**
  * EISEN §§5–6 (the period formula and Theorem 5.1, taken as given);
  * TWIST §§1–3 and 5 internals beyond the interfaces used (already reviewed in R1 and R2);
  * LOAN §3 comparison;
  * the F1–F3 screen rows beyond reading;
  * BV itself (standard);
  * any generation of actual elements of H, so there is no end-to-end period computation on a peeled word.
* **Resources:** each replay was one process under `ulimit -v 1000000` and ran in under 2 minutes. The scripts were throwaway, in
  `/tmp/prv`, and are not committed. They implement exactly the formulas quoted above.

## S1. Recheck of the author pin `798b001a1` (supersedes `3bb6bda41`)

Scope of this supplement: the fixes to §§0–6 in `git diff 3bb6bda41..798b001a1`, including the new explicit certificates and
context in §4. The new §§7–8 (the gluing theorem) and their §0 lines are **not** reviewed here. They are covered by the separate
review REVIEW_PERIOD_OPUSC.

**Fixes:**
* **F1 ✓.**
  * The §0 Result now states the union "unlisted (D≥11) **or** head-pass (D≥2)", says the two tests are incomparable, and calls
    the gain asymptotic.
  * The §1 Theorem carries the same union.
  * "If II fails" now reads "requires (1) **and** failure of the head test".
  * The p=1000033 scale sentence matches §C (21 and 15) and is labelled EVIDENCE.
  * The §0 claim "at 2521 both tests miss all nonzero periods" is correct. Nonzero periods exist only at D∈{1,2,11}. D=1 lies
    outside both domains; D=2 fails the head test and is below 11; D=11 is listed and fails the head test.
* **F2 ✓.** `K≥1/5` is now derived from `2≤f≤10K`, and its four uses are named. `2KL+1≤2.12KL` needs `KL≥8.4`, which holds
  because `K≥1/5` and `L≥44` give `KL≥8.8`.
* **F3 ✓.** The step from pairs to distinct primes now goes through the count of divisors of `p+1`. That count is `X^{o(1)}`,
  which leaves `≫X^{1−ε}` distinct primes.
* **F4 ✓.** The §4 hand computation is labelled as replayed, and the head-test domain D≥2 is stated. New certificates:
  * D=11: `(s,v,w)=(−1,−1,−16)` gives `Ls+1=−43` and `vp+w=−2537=−43·59`.
  * D=12: `(1,1,−22)` gives `Ls+1=49` and `vp+w=2499=49·51`.
  * Both satisfy every bound in (1), with K=1.302 and 1.094 respectively, and both have `w∤v`. I replayed this in exact
    integer arithmetic. It is consistent with §B, where D=11–17 are listed.
  * Wording nit (optional): "For D≥13 the preceding multiplier bound and §1 exclude nonzero periods at any unlisted tilt". The
    multiplier bound alone excludes **every** D≥13, listed or not, so "and §1" is superfluous.
* **F5 ✓.** The text now says "conjugation within Θ" and restricts to unlisted groups with D≥11.
* **F6 ✓.** It now says "F₀ is TWIST's group L; our L is a number".
* **Review line ✓.** It describes this report and its coverage accurately.

The mathematics of §§1–6 is unchanged apart from these insertions, so §§A–D above carry over.

**Final verdict on `798b001a1` §§0–6: ACCEPT.** No further fixes are required; the §4 wording nit is optional. Triage is
unchanged: BARRIER-SCOPED, with no STATUS delta. This verdict does not extend to §§7–8.
