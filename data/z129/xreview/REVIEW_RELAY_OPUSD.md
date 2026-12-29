# REVIEW_RELAY_OPUSD — independent hostile cross-lab review of z129 RELAY at `f684a1d91`

Reviewer: Claude Opus (Pi side agent z129-rrelayd). Author lab: Astra (GPT). Object: `notes/z129/RELAY.md` at `f684a1d91`.
The diff `a25cbebb2..f684a1d91` touches only that note (+51/−2 lines: the §0 lines for §4 and the new §4). No scripts or data were added.
Priority as instructed: §4 in full, plus every earlier estimate that §4 uses.

**Verdict: ACCEPT-WITH-FIXES for §4 (supply and sharpness).** I found no mathematical gap in §4. All the required fixes
concern labels, triage, notation and pointers. Triage: **RECORD candidate, not HEADLINE** (§6). §§0–3 claims that §4 does
not use (the CHARGE minimality and the adaptive continuation) were **not** audited (§7). No CLAIMED proof of ES is made or
implied.

## 1. Coverage

* **Hand-checked line by line:**
  * the §4 admissibility necessity;
  * the existence of F, F₂;
  * the identity (5) and the sorting x<y<z;
  * Type II;
  * the A,D,B,J encoding and the exact valuations at every l∈S;
  * every local case (l|J, l|B, the "otherwise" case, l=2, l=3, the g‑restrictions);
  * the disjointness of successful indices at fixed r;
  * the mean bounds (4) in the §4 form, including the harmonic sums, BT, the BV error with the Cauchy/four‑s moment
    and the extra BJP lifts;
  * the §3 first‑request moment, Markov and the interval transfer;
  * the parameter bookkeeping (J·Y/L³ = U^{−η}, L·J = U^{1−η});
  * the union over prescriptions;
  * the sharpness (ET Thm 1.1 plus Markov, SCARCITY §2's τ‑bound, the PNT prime count);
  * the in‑probability conclusion.
* **Earlier estimates rechecked as used by §4:**
  * §2: the g/a/s harmonic lower bounds, the squarefree progression count, the BT upper bound, the Mertens product,
    T(q) and the Cauchy step, the V⁴ moment, BV through partial summation;
  * §3: the centered 2J moment of independent Bernoulli sums, the Markov step and the transfer error Z^{O(J)}/H.
* **Cited inputs I took on trust:**
  * The z128 SCARCITY §2 statement: outside O(X/log^A X) primes every p‑free slot x≤Cp has τ(x)≤log^{B′}X. This was
    read at the commit. It was reviewed there (A–I); I did not re-audit the z80 EXTREME second moment.
  * The theorem number of ET Thm 1.1. The repository quotes it as `N log²N ≪ Σ_p f(p) ≪ N log²N log log N`
    (`reviews/agent-reports/AGENT_REPORT_O114.md`).
  * Standard BV and BT.
* **Numerical replays.** These were run in a scratch `mktemp -d` directory, with uv, ulimit −v 2 GB, one process and
  under 170 s each. They check the algebra and the local logic only, not the asymptotics:
  1. **Admissibility necessity.** I enumerated every ES solution (divisor method, both types) for
     p ∈ {10009, 10037, 12101, 13001, 20011, 20023}: 497 triples in total, exact Fraction check. **0** sorted triples
     violate admissibility at l∈{2,3,5,7}. Nearly all admissible columns with exponents ≤2 are already met at this
     tiny scale. The misses have small heights, for example (1,1,1) at 3 for p=10037. That is consistent with an
     asymptotic statement and is no falsifier.
  2. **Construction (5)–(6) end to end.**
     * Setup: 195 random admissible prescriptions on random S⊂{2,3,5,7} with exponents ≤2, including l=2, l=3,
       three-equal columns and overlapping A.
     * Method: random g,a,s satisfying the coprimality rules, r prime ≡ −1/s mod b₀ satisfying the J‑tests, p mod BP
       satisfying the B‑tests, and p prime >10¹⁴ found in the CRT progression with p ≡ −4Gd² mod m.
     * Checks: the identity, x<y<z, Type II and the **exact** valuations.
     * Results: all **195 realized**, **0 wrong valuations**, and **0 successes violating the g‑restriction**. The last
       confirms that the restriction at l|B, l∤2A, and at 3∤ADBJ is necessary as well as sufficient.

## 2. §4 — admissibility, the object and the identity (checked)

* **Necessity of admissibility.** Multiply 4/p = Σ1/x_i by l^{e}. Terms of valuation e are l‑units and the others vanish
  mod l. The left side is ≡0 mod l when e>0, and at l=2 also when e=0 (4/p). So the number of unit terms is ≠1. At 2 a
  sum of n odd units is ≡n mod 2, so n=2, and e=0 at 2 (n=3) is excluded automatically. Correct.
* **Existence of F, F₂.** This holds by finiteness of the solution set, plus the existence of an unmet column (1,1,0) at
  any prime above all denominators. Fine.
* **Identity (5).** Cm = pj+d ⇔ (4GdC−p)j = C+d ⇔ 4/p = 1/(GdC) + 1/(pGdj) + 1/(pGCj). C is integral ⇔ p ≡ −4Gd² mod m
  (since 4Gdj ≡ 1). Further:
  * x<y ⇔ C<pj, which holds since m≥3;
  * y<z ⇔ d<C, which holds since C ≈ p/(4Gd) and p>Z^100;
  * x<p, so p∤x, while p|y and p|z. This is Type II in the ET sense.
  * k ≡ −p (mod 4) is correct; no k≡3 (4) is needed. §4 genuinely applies to all odd primes.
* **Valuations.** g, a and s are coprime to 6P and m=sr is a unit at P, so v_l(C)=v_l(pj+d). This gives
  (v(A)+v(D)+v(B), v(A)+v(D)+v(J), v(A)+v(B)+v(J)). Since D, B and J are pairwise coprime, the slots 12, 13 and 23
  carry the excess respectively. Every admissible column (e,e,f), (e,f,e), (f,e,e), (e,e,e) is encoded, with (e,e,e)
  excluded at 2 by admissibility. Since ∏l^{e_l} = ADBJ ≤ height and P ≤ height, a height ≤Y gives ADBJ ≤ Y and P ≤ Y.
  Correct.

## 3. §4 — local counts (checked case by case)

* **j‑lifting.** r ↦ r+b₀t gives j ↦ j+st, and s is a unit at l, so the lift is uniform. All lifts of r are units if
  l|b₀; otherwise r is a unit iff b₀j−1 is a unit. Correct.
* **l^e‖J.** The available classes mod l^{e+1} number l^{e+1} when l|b₀, or l^e(l−1) otherwise. The good classes number
  l−1, and b₀j−1 ≡ −1 is automatically a unit. pj+d is a unit because v_l(d)=0 (D is coprime to J, a is coprime to P).
  The fraction is (1−1/l)/l^e or 1/l^e. Correct.
* **l^e‖B.** There are l−1 good classes mod l^{e+1}, and j is automatically a unit. When l∤b₀, i.e. l∤2A (because
  l∤D,g,a), the good class j ≡ −d/p mod l gives b₀j−1 ≡ −(p+4Gd²)/p. So the g‑restriction p+4Gd² ≢ 0 (l) is exactly
  what is needed: m=sr must be a unit at l. Since 4Ad² is an l‑unit, this omits one unit g‑class. Correct and
  necessary (replay 2).
* **Otherwise.** j must avoid 0, −d/p and (if l∤b₀) 1/b₀.
  * l≥5: at most 3 bad classes. (Phrasing: "≥1−3/l of all classes"; of the available classes it is ≥(l−3)/(l−1).
    Harmless.)
  * l=3 with 3|b₀: at most two bad classes.
  * l=3 with 3∤b₀: this is exactly 3∤ADBJ, the same case as the second g‑bullet. The coincidence −d/p ≡ 1/b₀ ⇔
    p+4Gd² ≡ 0 (3) is verified.
  * l=2: 2|b₀ always, and admissibility forces 2|D, so odd j gives pj+d odd.
  * When l|D, pj+d ≡ pj and only j≡0 is bad.

  All correct.
* **g harmonic sum.** The class mod s, the extra classes at l|B (l∤2A) and at 3, and squarefreeness and coprimality
  through inclusion–exclusion give a main term ≍ V/(s·∏classes)·∏(1−1/l). The error is O(√V τ(N)). The main term
  dominates since V ≥ Z^{.01}, s·P ≤ Z^{.002+o(1)} and √V ≥ Z^{.005}. The surviving fraction is ≥∏_{odd l|P}(1−1/(l−1)),
  which is ≫(log L)^{−O(1)}. Correct; the extra ½ in the note is slack.
* **Mean bounds.** Λ ≍ L³/(ADBJ) up to (log L)^{±B} with B absolute, uniform in the digits (units for the lower bound;
  p a unit mod P imposed for the upper bound) and uniform in the prescription. The BV error:
  * q = 4AgDa·BJP ≤ Z^{.05} (well under Z for primes up to Z²);
  * T(q) gains at most BJP ≤ L⁶ lifts per base class;
  * ga = q/(4ADBJP) is fixed, so the τ‑multiplicity bound holds;
  * the V⁴ moment is unchanged (s is coprime to ADa);
  * so Σ T(q)E(q) ≪_A L^{−A}, against a main term ≫ U^{(3−α)/4−o(1)}.

  Correct.

## 4. §4 via §3 — probability step (checked)

* **Disjointness at fixed r.** 4AgD²a² ≤ Z^{.07} < r, so the residue recovers it. Dividing by
  4AD² leaves ga². Its squarefree part is g, because g is squarefree and coprime to a. Then a is determined, and s
  (≡ −1/r mod 4Gd, with s<4Gd) is determined. So the count at each r is Bernoulli, and private events at distinct
  r>Z are independent of each other and of the small digits under uniform integer CRT sampling. The small tests have
  period dividing sBP.
* **Moment.** E|N−Λ|^{2J} ≤ [C₀(JΛ_max+J²)]^J holds (Bernstein tail, then integration). Markov at b: J·Λ_max/b² ≤
  J·Y·(log L)^{3B}/L³ = U^{−η}(log L)^{3B} → 0, and J²/b² is smaller still. So the bound is ≤ e^{−3J}.
* **Transfer.** There are (#indices)^{2J} = Z^{O(J)} products, each of period Z^{O(J)}. With L·J = U^{1−η} = o(log H)
  the error is H^{o(1)}. The prime p > Z^{100} gives unit digits, and the discarded p ≤ Z^{100} = H^{o(1)} are
  negligible. The union over the U^{O(1)} prescriptions (A,D,B,J,P) is absorbed.
* **Conclusion.** The §0 count O(H exp(−U^{(3−α)/4−η})) holds for all odd primes in any window of length H, at any
  height position. Correct.
* **Dependence on CHARGE.** §4 uses none: it uses only the h=1 identity, §2 and the first-request part of §3. The claim
  "no dependence on CHARGE" is **confirmed**.

## 5. Sharpness (checked)

* By ET Thm 1.1 the average of f(p) over primes in (X,2X] is ≪V³log V. Markov then gives f(p) ≤ V^{3+ε/4} off
  o(π(X)) primes.
* The least x ≤ 3p/4 is p‑free. SCARCITY §2 (second claim, C=1) gives τ(x) ≤ V^{B′} off O(X/V^A) primes, so
  ω(x) ≤ B′log₂V = O(log V).
* The incidences (solution, prime l|x) number ≤ V^{3+ε/4}·O(log V). This is less than the ≫V^{3+ε/2}/log V primes in
  (V^{3+ε/2}, 2V^{3+ε/2}].
* So some column (1,1,0) at some l in that range is unmet. It is admissible with height l, which gives
  F ≤ 2V^{3+ε/2} ≤ V^{3+ε}.
* Also F₂ ≤ F, and the lower bound with H=X has an exceptional proportion exp(−V^c)·V = o(1). So both ratios → 3 in
  probability. Correct.
* Note that the cruder bound ω(x) ≪ V/log V would **not** suffice: it gives V⁴ incidences. The τ‑moment input is
  essential and is correctly cited.

## 6. Critique, triage and the STATUS delta

* **Triage: downgrade "HEADLINE candidate" to "RECORD candidate".**
  * The upper half is the solution count (ET) combined with a divisor-scarcity bound.
  * The lower half is a careful but standard BV/private-prime almost-all construction on the classical Type II
    parametrization, run uniformly over local data.
  * The theorem is new as far as I know and sharp (the exponent 3 matches ET). But it is a statement about the local
    statistics of the solution sets at almost all p. It says nothing about the ES exceptional set or about pointwise
    ES.
  * By the AGENTS STATUS test it is at most a compact 2‑line §1D item. Promotion also requires a **priority check**,
    which has not been done ("No priority claim" is not a check). The gate needs one cross‑lab review (this one);
    a second is advisable because the label rests on unreviewed §§2–3.
* **The STATUS delta text is accurate as written.** It needs a label and a pointer:
  "PROVED rel. BV, BT, Mertens, ET Thm 1.1, z128 SCARCITY §2; ineffective; in probability".
* **The screens are fine for §4.** The construction is the h=1 case of (1); at an odd square (−p/m) = −1 for
  m ≡ 3 (4), so F1 holds; and the claim is made at primes only. But the table does not mention §4 explicitly.

## 7. Not checked

* §0 and §1's minimality ("exact minimum h against all credits, hence no ES at this x"), which rests on CHARGE §3.
  **CHARGE.md is absent at `f684a1d91`**: commit `8c30c331b` is on branch `side-agent/z129-charge` and is not an
  ancestor. So the link is dangling until that branch merges.
* §3's adaptive continuation (the events A_i, the enlarged list, the conditional independence after excluding r_i).
* The z80 EXTREME second moment and the side remarks on z120 ARTIN §7 (16).
* The `4A/p` remark on es‑mn‑short‑note: trivially true by scaling 4A/p to 4/p. Its source theorem was not checked.
* No numerical test of any asymptotic rate.

## 8. Required fixes (by location)

1. **§0 Label (§4):** add "ineffective" (it inherits from BV), and note that §§2–3 are internally reviewed only here.
2. **§0 Triage:** "HEADLINE candidate (§4)" → "RECORD candidate (§4), cross‑review owed / priority unchecked". Add the
   label and pointer to the STATUS delta (§6).
3. **§0 Result (§4) / Theorem:** say "an exceptional **count** of the §0 size, for all odd primes". The §0 set is
   defined for p ≡ 1 (4) and is not literally the same set.
4. **§4, the letter J:** rename the arithmetic 23‑slot factor (for example to E). "Section 3's moment … with ADBJ≤Y"
   currently uses J in both senses in one sentence.
5. **§0 Label (§§0–3):** the CHARGE link is dangling at this commit. Either merge or pin CHARGE first, or mark §§0–3
   "rel. unmerged CHARGE".
6. **§4 "otherwise" bullet:** "at least 1−3/l of the available classes" → "of all classes (≥(l−3)/(l−1) of the
   available ones)".
7. **Screens:** add one line saying that the F1–F4 screens cover §4 as the h=1 case for all odd primes.

Optional: state explicitly that the constant B in (4) is uniform over all prescriptions (it is, by the argument).
