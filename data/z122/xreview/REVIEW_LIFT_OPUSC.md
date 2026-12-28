# z122 LIFT R2 — independent hostile review (Opus), §§8–11 at `e47925dba`

Reviewer: Claude Opus (cross-lab review of Astra work). Scope: only the second-round additions, `git diff 6a366d505..e47925dba -- notes/z122/LIFT.md`
(the commit touches only that note; no scripts or data were added). That is the §0 R2 result, label and scope lines, §8 (Theorem F, its
sharpness example, the eighth-root reduction), §9 (Theorem G, §§9.1–9.2), §10 (realization) and §11 (screens and gap). I took §§1–7 as
stated in their earlier reviews (`REVIEW_LIFT_OPUS.md`, `…OPUSP.md`, `…OPUSB.md`) and checked only the interfaces with them.

**Verdict: ACCEPT-WITH-FIXES.** The fixes are all about form and clarity. I found no mathematical error. Nothing here is a claimed proof of
ES, and the note does not claim one.

**Triage:** I agree with BARRIER-SCOPED / METHOD-CX, with `STATUS delta: none`. F is a pointwise rounding lemma for a method. G is a
realizability construction: "higher saturation depth" on a selected pair of cycles is compatible with fully missing earlier rows, but F shows
that this depth is not intrinsic on the full list C. At most this deserves one merged FRONTIER §6 line, and nothing in STATUS.

## 1. Theorem F (§8): line-by-line check

* **Setting and the dyadic −1 claim.** If m=2^e is a witnessing denominator, the positive rational Z satisfies Z^m≡1 and (Z/k)=−1. Since
  k≡3 (4), the 2-part of (ℤ/k)^* has order 2. So Z has order dividing 2, and Z≡−1. ✔ The criterion "lift fails ⇔ some vector in the
  saturation has odd bit sum" is standard, by a complement of the primitive lattice. ✔
* **The E labels and their bounds.** A label of 2-exponent 1 is 2u with u odd and u|x, so it divides 2x. ✔ For the midpoint of two labels of
  equal parity, a 2-exponent of 1 arises from the cases (1,1) or (0,2). Both give W|2x. ✔ A positive midpoint is either in C (2-exponent at
  least 2, odd exponents at most 2v) or of the form 2u with 2u≡1. So it stays in E. ✔ A negative midpoint with 4|W gives a Type I ratio
  p·a/b, where W/(4x)=a/b and ab|x, because every exponent of W/4 lies in [0,2v]. ✔ A negative midpoint with W≡2 (mod 4) gives (7). ✔
* **The Type II ratio √(U/V).** Its odd exponents are at most v_l(x). The 2-exponent difference is even and at most 2v₂+1, so the halved
  difference is at most v₂. Its residue is W/V≡−1. Both √(U/V) and √(V/U) are smaller than W=√(UV) when U,V>1. So the projections differ.
  ✔ Squaring the endpoints that lie in E∖C, namely (2u)²=4u²∈C, turns denominator 2 into denominator 4. ✔
* **Termination of the bisection.** If a basis is independent mod 2, some full-rank minor is odd, so [L^sat:L] is odd. The bits vanish on
  every column, because a positive residue has Legendre symbol +1. Hence they vanish on the saturation. This last fact is used but **not
  stated** (fix 2). At rank ≤2 the only F₂-dependences are a zero column or two equal columns. ✔ Replacing a column by a positive midpoint
  keeps the rational span, and therefore keeps the failure. It also halves every nonzero maximal minor. ✔
* **The three-direction marker case.** Every F₂-dependence has even weight because of the r-row. With at most 3 basis columns, such a
  dependence is a pair. ✔ The midpoint of two C columns keeps the marker and has 2-exponent at least 2. ✔ The Type II ratio has r-exponent
  0, so ab | x/r^{v_r}, and k ≤ a+b ≤ ab+1 gives (10). ✔
* **Consistency with §6.1.** None of the three §6.1 columns shares an odd row with all the others: b₁₂ hits columns 1 and 2, b₂₃ hits
  columns 2 and 3. That is required, since otherwise F would contradict the §6.1 miss. ✔
* **The eighth-root reduction.** At a simple odd prime, α−3β≡0 (mod 8) with 0≤α,β≤2 forces α=β=0. ✔ W=(AB)^{1/4} is integral, since its
  4th power is an integer and W is rational. Its 2-exponent is at least 2, because exponent 1 would need α₂=β₂=2, and then α₂−3β₂=−4.
  Then RB is negative. ✔

**Independent census (replayed).** I wrote my own script, without the note's code. For every prime p≡1 (4) with p<9000, every even x in
(p/4,3p/4] and every prime k=4x−p, I enumerated C. I tested lift failure on every single column and every pair, using the 2-primary part of
L^sat/L (via the gcd of the maximal minors). I also tested every marker sublist of size ≤3, for every prime and every odd value.

* 6828 (p,x) cases with C≠∅.
* 1626 cases where a sublist of rank ≤2 fails. Every one of them satisfies "(7) or both types with different projections". In every one,
  the full C contains a sublist of size ≤2 with witnessing denominator 2. Denominator 4 was never needed at this scale.
* 955 instances of a failing marker sublist (counted per prime and odd value). Every one has Type I, a Type II ratio free of r, and (10).
* No violations.

**The sharpness example (replayed).** p=130751638369249, k=3623 and the cofactors 3, 3617, 12619, 11 are prime by my own trial division.
I confirmed p≡289 (840) and (p/k)=−1. C is exactly {V, U²}. The note's assert block passes. (7) and (2) are empty. There is exactly one
completion of each type: Type II 3617/6, and Type I 3p/(2·11·3617), whose projection is W=√(UV)=2²·3³·3617·12619≡−1. No denominator 2
exists: the c-row and 2-row force j even, and then α_U is positive. So "depth ≤4, sharp" holds on the full list. ✔

## 2. Theorem G (§§9–10)

* **§9.1 algebra.** I derived the following by hand and confirmed them in an exponent model for n=2,4,8,16:
  * A=2^{2n}a^{4n}e^m f^s and B=2^{2n}b^{4n}e^s f^m;
  * A^m/B^s=R^{4n};
  * A,B | 4x₀², and A≡B≡1.

  **Depth 4n on the pair.** The e- and f-rows give d | j(s²−m²) and d | i(s²−m²). In lowest terms this means d | 4n, so d is a power of 2.
  If d>1, then i+j is even, and the R+S exponent −2n(i+j)/d is even for every d<4n. Brute force over d≤4n confirms that the minimum is
  exactly 4n. ✔
* **§9.2, the lists (11).** The exponent vector (h, h−nδ, h+nδ, i, j) is correct. In the Type II box, h is odd, so δ=±1, and with h=1,3,…,n−1
  this gives n ratios. In the Type I box, h≥n|δ| forces δ=±1, and h=n+1,…,2n−1 gives n projections. Every Type II ratio has mixed signs. A
  (7) candidate would need h≤v₂(x)+1=n, and no list element satisfies that. All of this is confirmed in the model for n≤16. At n=2 the
  output matches F's chain (W=R²B, then RB=2³ab⁵e²f) with the first Type I entry, and R^{−1} with the first Type II entry. ✔
* **§10.1, choosing the octuples.** The character-sum bookkeeping checks out:
  * the single-target main term is ≍k^{5/3}/log⁸k, against an error of k^{4/3+o(1)};
  * the case "one principal value" gives N⁷√Y log²k/k, which yields k^{−1/6};
  * the case "none principal" gives k^{−1/3}.

  The union bound over O_n(k^{2η}) tails, with η=1/(400n²), is o(1). In the size count, 8n+4n(n+2)≤12n² holds for n≥2. Each side is at
  most k^{0.12+o(1)}<k/2, so a match forces equality over ℚ. The tail is coprime to a₀ and b₀ because c,d≤k^η<a₀,b₀. ✔
* **§10.2, the earlier pivots.**
  * v_r(X_i)=1 and (X_i,x₀)=r both hold, including the parity of z when r=2.
  * The class mod 8r is reduced.
  * Excluding z that are multiples of packet primes is negligible.
  * The L-classes close because A≡B≡1.
  * The rows with L-exponent 0 are empty by magnitude, since 4r²k^{3η}=o(k).
  * L∤x and L∤X_{i′}, because the offsets differ by less than k, which is less than L.

  Implicitly, k≡i≡1 (mod 105) forces 105 | z. This is harmless but unstated (fix 6). ✔
* **§10.3, choosing p and the tails.**
  * The moduli are compatible: p≡1 (mod 8) and 4x₀≡0 (mod 8).
  * M ≤ k^{615n+19+o(1)} ≤ k^{650n}.
  * With the Legendre conditions the modulus is at most k^{751n}.
  * H is a unit modulo every part of Q, both for κ=k and for κ=i. I checked the cases r=2, n=2 and n≥4 separately.
  * Both cases of (12a) hold: Q·κ ≪ N^{1/3}.
  * The total cost is o(P/(M log P)), because (log k)²·k^{−η}→0.

  A possible L²|X_i can only add a factor L to the tail. Since L>k^η, that falls in the large-tail case. ✔

Analytic inputs that I did not audit: the Dirichlet GRH prime and character-sum bounds. The campaign treats these as Lean-checked and
unrefereed (z84 LIT_SCOUT §2). I could not build a concrete instance of G, because P=k^{10000n} is far out of reach. The G checks above are
algebraic and model-level only.

**Substance and framing.** G does not make the target row a miss: at x there are n completions of each type. It shows only that this
particular diagnostic (depth on a selected pair of cycles) can be realized with every displayed earlier row missing. Two points are
correctly stated in the note: the signs are programmed before p, and F still extracts depth ≤4 at the same x. The §11 gap paragraph is
honest. A reverse implication from missing earlier rows to the required label intersections at k is not supplied.

## 3. Required fixes, by location (all minor)

1. **§7 "Bridge" paragraph.** It still proposes "test whether a negative integral vector … can arise first with denominator ≥4" and the
   A/B³ eighth-root test as live diagnostics. Rewrite it, or add a pointer: on the full C, rank ≤2 failures already collapse to
   denominator ≤4 (§8 F), and the eighth-root instance collapses to denominator 2 (§8).
2. **§8, the proof of F, at "If the columns are independent mod 2…".** State explicitly that every E label has even bit sum, since it is
   positive with residue +1. The step depends on this.
3. **§8, the statement of F.** Say "rank ≤2 sublist **of C**". In the proof, "or one is 1 and the other…" should read "or one endpoint is
   the label 1 and the other…".
4. **§0, the R2 result line.** Write "on that pair first obstruct at any dyadic denominator 4n≥8". Also align the §9 heading
   ("arbitrary-depth") with "arbitrary dyadic depth".
5. **§0, the R2 label.** Name "Lean-checked Dirichlet GRH (unrefereed, z84 LIT_SCOUT §2)" explicitly, as STATUS does, instead of
   "Dirichlet GRH … as in §0". This is optional.
6. **§10.2.** Note that i≡k≡1 (105) forces 105 | z. This is optional.

None of these changes a result.

## 4. Coverage

**Checked:**
* every new deduction in §§8–10, line by line, against the proofs above;
* my own census of F (rank ≤2 and the marker case) at p<9000;
* the full replay of the §8 example, including the completion lists and the minimality of denominator 4;
* the §8 eighth-root argument;
* the G exponent algebra, the lists (11), the absence of (2) and (7), and minimum depth 4n, in the exponent model for n=2,4,8,16;
* the §10 size, modulus, valuation and unit checks by hand;
* the interface with §6.1 (no common odd marker, as F requires) and with Theorem D.

**Not checked:**
* the GRH-based analytic inputs themselves;
* any concrete instance of G;
* priority or literature for F and G;
* §§1–7 beyond these interfaces;
* the §11 F2 and F4 screens beyond a reading.
