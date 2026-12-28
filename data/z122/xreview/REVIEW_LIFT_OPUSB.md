# REVIEW_LIFT_OPUSB — hostile cross-lab review of `notes/z122/LIFT.md` §§6–7

Reviewer: Claude Opus (side-agent z122-rliftb), reviewing Astra-authored work.
Scope: **§6 and §7 only**, plus the parts of §§0–1 they use (projection (1), flow lemma, §0 label, scope and triage
lines). §§1–4 have separate reviewers and were not re-reviewed. I read Theorem A only as an input to §7.

Pins:
* §6: `b457328c1..0be2ef082` ("round two positive projected directions; realize a sharp three-cycle miss").
* §7: `0be2ef082..527dbfd62` ("test short positive circuits at all forced pivots on square-prefix primes").
* Final pin reviewed: **`43984d2b8`**, including `527dbfd62..43984d2b8` (`01aeed4e1`, `43984d2b8`). The deltas there
  that touch §§6–7 are: the Liu credit in the line after (7); the §7 wording "primes above 7 of W … absorbing 840 into
  the constant"; "rank split as in Liu I §9.3"; and the rewritten **Bridge** paragraph, now labelled Assessment. All
  are rechecked below.

**Verdict on `43984d2b8` (§§6–7): ACCEPT-WITH-FIXES.** No CLAIMED proof of ES, and no major flaw. Theorem D, the rank-one
criterion (7), the §6.1 rank-three miss (rel. GRH, PNT, ET Prop. 1.7) and Theorem E (rel. GRH, BT, sieve, Mertens) are
correct as far as I can check. The fixes are about precision, wording and credit, not about the mathematics.

Triage: Theorem D is a METHOD lemma (a pointwise sufficient criterion; its rank-one case recovers classical shapes).
§6.1 is METHOD-CX: rank three cannot replace rank two. Theorem E is BARRIER-SCOPED (bounded-length words at forced
pivots, for a constructed GRH population). Bridge is an Assessment. **STATUS delta: none** (agrees with the note).
These items belong at most in a FRONTIER §6 line.

---

## 1. §6, Theorem D, checked line by line

Setup: p prime with p≡1 (4), x even, k=4x−p assumed prime. The positive columns are `A≡1 (k)`, `4|A`, `A/4 | x²`.
* *Equivalence with (6):* `A=4x a/b` with `ab|x`. ✔. Given `A/4|x²`, the exponents `e_r−v_r∈[−v_r,v_r]` produce `ab|x`.
* *Obstruction ⇔ an odd vector in the saturation:* the Smith/dual-basis argument is correct. If all `w∈L_sat` have even
  bit sum, put `h=Σ c_i w_i*` with `c_i=0` on the saturated part and `c_i=b·w_i` elsewhere. Then `h−b∈2ℤⁿ`. ✔
* *Euler step:* Q=∏r^{w_r} is a unit mod k but not necessarily ±1. Raising it to the power (k−1)/2 gives (Q/k)=−1. ✔
* *Fractional parts:* `A{z} = Az − A⌊z⌋` is integral, its residue is unchanged because the columns have residue 1, and it
  is nonnegative because the entries are ≥0. ✔ Negation is allowed because (−1)^{−1}=−1. Then
  `Σ{z_i}+Σ{−z_i}≤2`, so the sum can be made ≤1. λ>0 because W=1 is not −1. ✔
* *Valuation window:* `v₂(A)∈[2,2v₂+2]` and `v_r(A)∈[0,2v_r]`, which give the displayed bounds on W. ✔
  * If v₂(W)≥2, then W/4 divides x² and the Type I ratio is p a/b with p a/b ≡ W ≡ −1. ✔
  * If v₂(W)=1, then λ≤1/2, so W|x and this is Type II. ✔ (x even is used here.)
* *Rank one:* λ≤1/2 gives W=2u with u|x and k|2u+1. ✔
  * The converse uses the column A=(2u)², whose primitive vector v(2u) has bit sum (2u/k)=(−1/k)=−1.
  * **This uses k≡3 (4)**, which is implicit from p≡1 (4) in §1 but is not stated in §6 (F1).
  * The payment split (II if v is even, I if u is even) and the agreement with (2) exactly when both are even are
    correct (I checked the Type I residue p/(2v)≡2u≡−1 by hand).

**Independent replay R1** (my own code in `/tmp/rv/thmD.py`, not committed per instructions; Python and exact rational
arithmetic, saturation by integer kernel via unimodular column reduction, completion test by divisor residues S∩(−S)).
Coverage: all primes p≡1 (4) below 4000, all even x in (p/4,3p/4] with k=4x−p prime, **34 331 cases**.
* 697 cases have a lift failure. Each one has a completion. 463 of them have full column rank ≤2.
* **0** cases have a failure without a completion, so no rank-≥3 miss occurs at this scale. This is consistent with
  §6.1 needing k^{400}-size primes.
* For every obstructing subfamily of ≤2 columns (searched among the first 60 columns), I ran the **proof's own rounding**:
  odd saturated vector → ×(k−1)/2 → fractional parts → W. In 697/697 cases it produced W≡−1 with the claimed Type I or
  Type II divisibility, 0 failures.
* A single column obstructs ⇔ (7) holds: 0 mismatches in 34 331 cases.

The replay confirms the stronger statement that the proof actually gives: **any obstructing subfamily of rank ≤2
suffices**. The full family does not need rank ≤2 (F1).

**Application paragraph.** I rederived `p=kj(2v)−k−2v` with kj=2u+1. I replayed the near-miss identities and the partner
involution numerically (R4: 300 random primes in [10⁵,10⁶] with p≡1 (4), 40 values of D each, 0 failures). The checks
were:
* k, j, c, t are integral and x=Dt;
* `(pj+1)/4=D(tj−c)`;
* 4Dc≡−1 (mod k);
* c<min(k,j) holds identically;
* D'=(pj+1)/(4D) satisfies 1≤D'<p and D'≡(4D)^{−1} (mod p);
* the map is an involution;
* the Legendre symbol (·/p) is preserved.

Two points need fixing:
* **López remark (F2).** As written, "(2) implies the López Type A criterion (so cannot be forced at
  193,2521,66529)" is true for (2), since d=4m|x and d≡−1 is the window form. But it reads as if it covered (7), and it
  does not. My replay R5 finds that (7) fires at all three López exceptions:
  * 193: x=50, k=7 (prime), u=10, v=5, Type I;
  * 2521: x=652, k=87=3·29;
  * 66529: x=16646, 16666, 17038 with k=55, 135, 1623, all composite.

  So Theorem D's rank-one case reaches beyond Type A at 193 with a prime pivot. This is a small positive point and
  should be said.
* **Credit (F2).** At u even, (7) is the ET Remark 2.5 / Bello-Hernández–Benito–Fernández Type I a=1 shape p=cef−c−f
  with (c,e,f)=(2v,j,k). (2) is its 4|c part, which §1 already credits. At v even, (7) is López Type A. The rank-one
  description is therefore classical, and the text should say so next to (7).

## 2. §6.1, rank-three miss

**Table algebra, replayed exhaustively (R2, `/tmp/rv/sharp61.py`).**
* All three column products are 1 on the labels.
* The half-sum (3,1,1,1,1,1,2,2,2,3) is integral and has sign −1.
* The labels use 21 occurrences of the six ordinary primes, as stated.
* Digit-0 box [−1,1]^{10}: **0** labelled products equal to −1 over ℚ.
* Digit-1 box (2-row in [2,4], odd rows in [0,2]): **0** such products.
* Sanity check: enlarging the digit-0 box to [−2,2] gives 6 hits, so the box is tight.

The hand argument (all 2z_i odd via the b-rows; then a c-row is violated at digit 0 and the d-row at digit 1) matches.

**Size reduction.** Both sides are at most k^{.42+.015+o(1)}. An exact identity then forces σN=−D, hence N=D=1, so the
product is −1 over ℚ. ✔ The tail primes are odd (T is odd) and below k^{.005}, so they are disjoint from 2 and from the
B,C,E primes in [k^{.01},2k^{.01}]. Unique factorization therefore kills the tail. The note leaves this step implicit;
it is fine.

**Classes.** p≡8R−k (mod 16R) gives x=2RT with T odd. p≡1 (8) together with k≡7 (8) is consistent. All classes are
reduced. ✔
* (p/k)=−1 is what guarantees k∤p and hence k∤x. It is worth one clause, because otherwise the condition looks
  decorative.
* Total modulus O(k^{37}) at P=k^{400}: the GRH per-class error k·√P·log² is ≪ P/(R log P). ✔
* "Soluble elsewhere by 11|p+1": the window k=11 has the trivial Type I ratio p≡−1 (mod 11). I replayed this on all
  114 primes p≡1 (840), p≡10 (11) below 3·10⁶; all are soluble with a window ≤11.
* Calling these p "hard primes" means the Mordell class only, since they are ES-soluble. Say so (F5).

**Large tail.** For a fixed table choice and the smaller variable, the larger variable lies in ≤2 unit classes mod k
(the square root at digit 1). The divisor count `≪N log N (k^{−.005}+log N/k)` is right. Compared with ≫P/(R log P)
primes, the loss is `O(log²k · k^{−.005})→0`. T determines p. ✔ Hits that use extra copies of planted primes inside T fall
into the large-tail case automatically, so no disjointness assumption is needed. ✔

**Realization by cycles.** The checks:
* Edge ratios Ur/V lie in (1/2,2).
* Closure in both size and residue holds.
* Ur,V ≤ k^{84}.
* The number of s is ≫p/k^{86}=p^{.785}, which beats ET's p^{3/5+o(1)} successful denominators.

All ✔. M≤4k^{72} is loose: the true maximum is 4k^{40}. Harmless.

**"Not a counterexample to BUDGET §2B": I verified this explicitly.** At budgets v=1 on the planted primes and v₂=1, the
union F of the three cycles has d(F)=3. Rows with occurrence total ≥v+2=3 are row 2 (6), d (6) and c₁₂, c₁₃, c₂₃ (4
each): five rows, which is not <3. So (5) fails as it must. Any T that enlarged the budgets enough to restore (5) would
have to hit by §2B, and such T are simply not among the survivors; there is no contradiction. One sentence stating the
count would make this checkable (F5).

## 3. §7, Theorem E

**Small and large k.** No k≤T is forced: the Jacobi symbol is multiplicative, and p is a square mod every prime ≤T (via
840 for 3, 5, 7). ✔ For k>e^T, the Theorem A count `X K^{−δ/2}(log X)^{O(1)}` with K=e^T beats ρX/log X, where
ρ=e^{−O(T/log T)}. ✔ Note that the *statement* of Theorem A (an exceptional set O(X/log^B X)) would **not** suffice,
since ρ is smaller than any power of log. The proof's raw count is what is used, which the note correctly cites as "the
pair bound". Words of length ≤L lie in Λ_{2L} because |e_r+b·v_r(4x)| ≤ L+L·v_r(4x) ≤ 2L·v_r(4x). ✔

**Middle range, case h≥X^{.1}.**
* The BT modulus 4g·W·k is at most X^{.9+o(1)}. ✔
* At letters r≤7 the cost is 1 rather than 1/r, since p mod r is fixed by 840. This is absorbed into O(1/r). ✔
* At 7<r≤T the loss is twofold. ✔
* **CRT wording (rechecked as requested).** At q|(k,W) with q>7 the relative cost of pinning is 2/φ(q^e). At q∈{3,5,7}
  it is (q−1)/φ(q^e), a constant factor ≤6 on three primes. So "O(2^{ω(k)}/φ(k)) even at primes dividing W, by CRT" is
  correct with an absolute constant. ✔
* The new "primes above 7 of W … absorbing 840 into the constant" in the t-count is also correct: allowing every class
  at 2, 3, 5, 7 loses at most φ(840).
* The companion phrase in case h<X^{.1}, "pinning t mod k … O(2^{ω(k)}/k)", is only true up to an extra factor
  ∏_{q|k}q/(q−1)≤k/φ(k). That factor is Q^{o(1)} and harmless, but the displayed factor should be
  O(C^{ω(k)}/φ(k)) (F6).

**Middle range, case h<X^{.1}.**
* t ≥ g^{1/(2L)} ≥ X^{.4/L}. ✔
* u=hg/t does not depend on t, and the interval for t has length ≍t. ✔
* The allowed t-class fraction is ≪ρ·2^{ω((u,W))}. ✔
* The two-dimensional upper-bound sieve in progressions of step Wk=X^{o(1)} with length ≥X^{.3/L} gives the J²/log²X
  bound and hence (9). ✔
* Cauchy for h: Σ4^{ω((h,W))}/h ≪ log X (log T)³. ✔
* Independence: the substituted monomials evaluate to the projected words, so any elimination is a nonzero power
  product of two independent rationals and is ≠1 for every counted assignment, whatever the coincidences among primes
  of h and the letters. The note's sentence is right.

**Rank split.** I rederived the per-dyad saving:
* rank two: Q·Q^{−3/2+o(1)}; if one of the pinned variables is h, Q^{−1/2}·Q^{−1};
* rank one: Q^{o(1)} choices of k times Q^{−1/2+o(1)};
* rank zero: Q^{o(1)}·(Q^{−δ}+log Q/Q).

This gives J^{O(1)}T^{−δ'} after summing dyads. ✔ The rule that the p or t count is applied for fixed other variables
keeps the Cramer pinning legitimate (each pinned variable is solved in terms of non-pinned ones). ✔

**Second bullet (moments).** The checks:
* μ≍log log X. ✔
* Disjoint (k,r) pairs are independent. ✔
* Same r with different k is incompatible. ✔
* Repeated-k pairs contribute O(1/T²). ✔
* k≡7 (8) makes x even. ✔
* r≡−1 (mod k) with r|x is a visible Type II hit. ✔
* GRH transfer: X^{.24} tests × WX^{.04} classes × √X log² is X^{.78+o(1)}. ✔
* Chebyshev, together with Markov on repeated k, gives ≫log log p *distinct* k with relative density one. Intersecting
  with the first bullet gives arbitrarily large p. ✔

**Observation (F6).** The middle-range counting covers **all** k>T, forced or not. Forcedness enters only for k≤T. The
theorem could say so, since the "every forced pivot" phrasing undersells it while the real content is "every k>T".

**Bridge (new in `43984d2b8`).**
* If D₁D₂ is a square, then D_i=s·u_i² with u_i|x. Moreover 4su₂²≡1, so (s/k)=1, and the character condition forces
  u₁/u₂≡−1: a visible Type II hit. ✔ Replayed in R1: 4572 instances, 0 failures.
* The eighth-power diagnostic forces a lift failure as stated. ✔

The paragraph is correctly labelled Assessment.

## 4. Required fixes (by location)

* **F1 (§6, Theorem D statement).**
  * State the assumptions explicitly: p≡1 (4), so k≡3 (4), and the converse in rank one uses (−1/k)=−1.
  * Replace "fix p, even x as in §1, and prime k" by "and assume k=4x−p is prime".
  * State the true, stronger form: *some subfamily of rank ≤2 already obstructing suffices*. This is what the proof uses,
    and it is what §6.1's rank-three miss is sharp against.
* **F2 (§6, Application and the line after (7)).**
  * Make explicit that the López Type A / {193, 2521, 66529} remark applies to (2) only.
  * Note that (7) fires at all three López exceptions (at 193 with the prime pivot x=50, k=7, u=10).
  * Credit (7) at u even as the ET Remark 2.5 / BBF a=1 shape with c=2v, and (7) at v even as López Type A.
* **F3 (§0 Label and Result).**
  * "§6 transfer elementary" should read "§6 Theorem D elementary".
  * The Result clause "three can fail" should carry its scope: constructed p, rel. GRH/PNT/ET. GRH as a "rel." input
    follows the campaign's z121 precedent (Lean-checked per LIT_SCOUT); I accept that convention but note that it is
    not a refereed published theorem.
* **F4 (§6, "Screens for D").** The first two sentences ("odd bit … on a unit row at an odd square with p treated as one
  block"; "the price 2λ … use four; eight instead charges three") are unintelligible to a reader. Rewrite them as precise
  falsifier screens or delete them.
* **F5 (§6.1).**
  * Say "Mordell-hard class p≡1 (840) (ES-soluble via k=11)".
  * Add the one-line count showing that BUDGET §2B's sparsity (5) fails: five rows ≥3 against d(F)=3.
  * Say that (p/k)=−1 is what ensures k∤x.
* **F6 (§7).**
  * The t-pinning factor should be O(C^{ω(k)}/φ(k)), not O(2^{ω(k)}/k) (harmless).
  * Optionally state that the counting proves rank ≤1 at every k>T, forced or not.
* **F7 (§0 Review line).** Record this review for the §6 and §7 pins (and the final pin `43984d2b8`).

## 5. Coverage and what was not checked

**Checked:**
* Theorem D and (7) proved by hand and replayed exhaustively at small scale (R1, 34 331 cases, p<4000).
* The §6.1 table exhaustively over the exponent boxes (R2).
* The k=11 solubility (R3, 114 primes).
* The near-miss and partner-involution identities (R4, 12 000 random tests).
* (7) at the López exceptions (R5).
* The Bridge identity (R1).
* All §6.1 and §7 analytic steps by hand, at the level of the bounds displayed.

All replays were single-process Python under `uv --offline`, `ulimit -v 2000000` and `timeout`, each well under 1 GB.
Scripts are in `/tmp/rv/` and were deliberately not committed (single-file write scope).

**Not checked:**
* The GRH, BT and upper-bound sieve inputs as applied (constants, uniformity) beyond plausibility.
* Elsholtz–Tao Prop. 1.7's exact statement.
* Theorem A's proof (separate reviewers).
* The flow lemma beyond its use as an interface.
* Liu I/II for possible anticipation of §§6–7. The note makes no priority claim, and the rank-one part (7) is classical
  per F2.
* No large instance of §6.1 or Theorem E was constructed (infeasible: k^{400}).
