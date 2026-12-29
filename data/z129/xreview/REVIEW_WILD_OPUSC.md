# REVIEW_WILD_OPUSC — independent hostile review (Opus, Claude lab) of z129 WILD §4 at `bb68117c0`

Reviewed: `git show bb68117c0:notes/z129/WILD.md`, together with the diff `f60bb55fe..bb68117c0`. The diff touches only
`notes/z129/WILD.md`: the §0 additions and the new §4. It adds no scripts or data. Author: Astra. Reviewer: Opus, the other lab.
Sources consulted: z113 TRYHARD NF1 (normal form), z126 WILD §7 (the sieve template), FRONTIER §2.1 (★).

**Verdict: ACCEPT-WITH-FIXES.** All fixes are wording, citation or scope fixes. I found no mathematical error in §4.
**Triage:** BARRIER-SCOPED is right. It belongs in a single FRONTIER §6 line at most. **STATUS delta:** none (agree).
**No CLAIMED proof or disproof of ES**, and nothing is overclaimed about ES itself.

## 1. Coverage

* Checked line by line by hand:
  * the §0 additions, the §4 theorem and the "for instance" consequence;
  * every congruence in §4.1, the common-factor lemma, and all eight "nonzero polynomial" claims;
  * the exact-alignment case for both (1) and (4), and the NF1 identification of (4) with Type I and Type II;
  * the §4.2 lower semilinear sieve (dimension, level, the f(s) asymptotics near s=1) and the parity/size tail bound;
  * the multiplicity (2^J) extension.
* Replayed numerically, with small bounded scripts (Appendix; ulimit 2 GB, under 90 s each, one process, mktemp scratch):
  * the exact price 55 and the shape of its minimizers;
  * Type I/II solutions at labels r|m, and at all r<2000 for one p;
  * a control showing that the support condition is necessary;
  * the J=1 and J=2 multiplicity examples.
* **Not checked:**
  * No numerical certification of the sieve population bound or the tail, which are asymptotic.
  * No reproof of Bombieri–Vinogradov or Iwaniec's semilinear sieve. I checked only the cited form of f(s).
  * No reproof of z113 NF1; I took it as PROVED there and spot-checked it algebraically.
  * §§1–3 were not re-reviewed. They are unchanged by this diff.
  * I did not test whether (5) is sharp.

## 2. Line-by-line findings (substance)

**4.1 congruences.** p≡1 (3360), p≡8 (11), p≡−1 (19) and m=(p+55)/8 give the following:
* m≡3 (4), since p+55≡24 (32). m≡2 (5) and m≡1 (11), as claimed. Also m≡1 (3), m≡2 (19), and **7|m always**, since p+55≡0 (7).
  The note handles this correctly ("3,7 have positive sign"): (−20/7)=+1.
* m≡7 (20), so λ(m)=+1. Here λ=(−20/·) has positive classes {1,3,7,9} mod 20.
* χ(m)=(m/p)=(55/p)(2/p)=(p/5)(p/11)=(1/5)(8/11)=−1. This agrees with the note's Jacobi form (−55/m)=(−1)(−1)(−1)=−1.
* (m+1,55)=1 holds. ✓
* ★: (★) at Q=19, since 19|p+1 and C=5. Equivalently, (4) has r=19, (x,y,d)=(1,1,5). ✓

**Common-factor lemma.** Suppose D|Ax−By and D|4dxy−L₀. Multiplying the second relation by A gives D|4dBy²−AL₀;
multiplying it by B gives D|4dAx²−BL₀. Both are right.
* If Ax≠By, then Ax≥D or By≥D.
* In the case x≫D, the *y*-polynomial is the one to use. If it is nonzero, D≪dy², so D³≪dy²·x²≤(dxy)².
* The constants are explicit. For (1) at D=m, every case contradicts m³≲4.2·10⁴(m+1)² once m≳4.2·10⁴, so "large m" is harmless.
* Composite D is fine. ✓

**Zero-polynomial audit.** All eight polynomials are nonzero, as the note says:
* (1), first direction, (A,B)=(h,55), L₀=1:
  * 220dy²−h≠0 by size (h≤55<220);
  * 4dhx²−55 is odd.
* (1), second direction, (1,55h):
  * 220dhy²−1 is odd;
  * 4dx²−55h≠0 **because d,x | m+1 and (m+1,55)=1**. *Parity alone does not suffice* (h=44 would need dx²=605). The note's
    "by parity and (m+1,55)=1" is correct but should name coprimality as the operative reason.
* (4) with L₀=1: 220dy²−1 and 4dx²−55 are both odd.
* (4) with L₀=−55, using p≡−55 mod D: 220dy²+55 and 4dx²+3025 are both positive.

**Alignment cases.**
* In (1), ha=55c with a,c | m+1 coprime to 55 forces 55|h. So h=55 and a=c, which pays, because 8m=p+55.
  The reverse direction would need 55|a, which is impossible.
* (1) allows non-coprime a,c, and the argument never needs coprimality. ✓ So the exact minimum is 55, and the minimizers are
  exactly (h,dir,a,c)=(55,1,a,a) with a²|C. This is replayed in A1.
* In (4), x=55y with (x,y)=1 gives (x,y)=(55,1), so r|p+55 and r=220d−L≡−L (220).
  * r is odd, so r|m.
  * Both −1 and −p are ≡19 (20), since p≡1 (20). So λ(r)=−1, which contradicts the support condition. ✓
  * Coprimality is not essential here: gcd(r,y)|L handles general y, except for a Type I corner with p|y, which is
    irrelevant.
* The control in A2 shows that **the support condition is genuinely needed**. At p=3279361, m has λ-negative factors 157 and
  373, and r=1099=7·157 | m, 1099≡−1 (220), is a Type II payment with (x,y,d)=(55,1,5).

**NF1 identification.** I checked (4) against z113 NF1 (Q≡−1 or −p mod 4ac, with a,c coprime):
* Type II: b=(py+x)/r gives 4/p=1/(bdx)+1/(pdxy)+1/(pbdy). This matches the §1 denominators abd, pacd, pbcd with a=x, c=y.
* Type I: b=(py+x)/r gives 4/p=1/(bdx)+1/(pbdy)+1/(dxy). ✓
* "Every actual Type I or II payment" is therefore covered, relative to NF1 (PROVED in z113).

**"For instance" consequence.** Take r≤p^{3/2−δ} and gcd ≥ m p^{−δ/2}≍p^{1−δ/2}. This contradicts gcd≪p^{1−2δ/3}, since
2δ/3>δ/2. For r<p the bound is p^{2/3}<p^{1−δ/2}, because δ<1/2. ✓

**Multiplicity.** W is the product of J primes ≡1 (220), and p≡−55 (W), so W|m.
* For t|W, m/t≡m (220). This gives ≡3 (4), the same (−55/·) Jacobi value, and (m/t+1,55)=1.
* p≡−55 (m/t), so the price is again exactly 55.
* gcd(r,m/t)≤gcd(r,m).
* The primes of W are λ-positive and are not sifted. ✓ This is replayed for J=1 (W=661) and J=2 (W=661·881).
* "Above 19" is redundant, since the least prime ≡1 (220) is 661. This is harmless.

**4.2 semilinear sieve (half-dimensional asymptotics).**
* Density: g(l)=1/(l−1) on the λ-negative primes l∤M. This is valid because d is coprime to M⊇{5,11}, so −55 is a unit and
  each d fixes one reduced class.
* Dimension: κ=1/2 by Mertens in progressions mod 20. The λ-negative primes dividing M (11 and 19) do not divide m. ✓
* Level: Bombieri–Vinogradov with moduli Md≤X^{1/2−η/2}. ✓
* s=(1−η)/(1−2η)=1+η+O(η²).
* The lower function is f(s)=√(e^γ/(πs))∫₁^s dt/√(t(t−1))=2√(e^γ/(πs))·asinh√(s−1) on [1,3]. It is ≈2√(e^γ/π)·√η.
* V(z)≍(log X)^{−1/2}, uniformly as η→0. So the main term is ≫√η X/(log X)^{3/2}, with o(1) as X→∞ for fixed η. ✓

**4.2 tail.**
* z³>m ⇔ η<1/6. λ(m)=1 forces an even number of λ-negative factors above z, so 0 or 2. ✓
* m=wut with w<X^{2η}/4. ✓
* The two-dimensional upper sieve on t and 8wut−55 has the singular factor ∏_{l|110wu}(1+C/l):
  * at l|wu, at 2 and at l∈{5,11}, there is only one forbidden class;
  * the remainder Σ_{d≤X^{.1}}2^{ω(d)} is ≪X^{.1+o(1)}, which is far below X/(wu log²X), since X/(wu)≥z. ✓
* Σ_u 1/u over (z,√X] is O(η), and Σ_w (weights)/w is ≪(η log X)^{1/2}. The tail is therefore O(η^{3/2}X/(log X)^{3/2}),
  and η is chosen small. ✓
* Two omissions, both negligible: the case u=t (square), which costs ≪Σ_{u>z}X/u²≪X^{1/2+η}, and an ordering convention u≤t.
  They should be stated (fix F5).

**Scope and labels.**
* PROVED is appropriate *relative to* BV and Iwaniec's semilinear sieve, plus NF1.
* "Review: none" is accurate for the reviewed commit.
* §0 Scope says "(multiplicity fixed before p)". ✓
* "Silent on r much larger than p^{3/2}" is honest but understated. NF1 labels range up to ≍p². For example, Type II with
  b=d=1 and a=(p+1)/4 gives c=a+1 and r≈p²/4. So (5) is vacuous on the top quarter (in log scale) of the label range, which
  is exactly where 4acd is ≍p², i.e. large-c solutions. See fix F6.

## 3. Form findings / required fixes (by location)

* **F1 §0 "Result (§4)".** "…must satisfy gcd(m,r) ≪ (p+r)^(2/3) with their common multiple m" is hard to parse. Suggested
  wording: "…the 2^J levels m/t (t|W) all divide one level m, and every NF1 Type I/II label r satisfies gcd(r,m) ≪
  (r+L)^{2/3} ≤ (p+r)^{2/3}."
* **F2 §4 Theorem.**
  * Add "for all sufficiently large X".
  * Replace "in the range of §1" with "signed in the sense of §1 (m≡3 mod 4, χ(m)=−1)". §1 attaches no range except the
    m≤T of its own theorem, which is irrelevant here.
* **F3 §4.1, sentence 4.** "In particular (m+1,55)=1" is a non sequitur after the χ computation. It follows from m≡2 (5) and
  m≡1 (11).
* **F4 §4.1, second-direction polynomial.** Name the operative reason: d,x | m+1, which is coprime to 55. Parity alone fails,
  e.g. at h=44.
  * Optional: the lemma could say explicitly "use the polynomial in the *other* coordinate".
  * Optional: an explicit threshold (m≳4.2·10⁴) would replace "large".
* **F5 §4.2.**
  * Cite the primary sources: Iwaniec's semilinear sieve (Acta Arith. 1976 / Friedlander–Iwaniec, *Opera de Cribro*, ch. 14)
    and BV. At present the proof leans on "as in the cited proof" (z126 WILD §7, itself a campaign note).
  * Mention the u=t and u≤t conventions.
* **F6 Scope.** State that NF1 labels extend to ≍p², so the unbounded window is r∈(p^{3/2},p²], not just "much larger".
* **F7.** Update the F1–F4 screen table to say it also covers §4 (prime p only; the "/8" in m does not engage F2).
  After review, update the Review line to point to this file.

No fix changes a statement's truth or its label.

## 4. Debate / challenge (non-blocking)

* **What it refutes.** It refutes the specific descent heuristic "retain a large common factor of a cheap level". It does
  not refute descent from cofactors b, which the note's own open "Remaining question" raises.
* **How deep it is.** The mechanism is shallow:
  * rigidity (a 2/3-power common-factor bound) for every r, plus
  * one character condition that kills the single aligned family x=55y.
  
  Before FRONTIER promotion, the orchestrator should check whether this is already subsumed under the FRONTIER B2/§6 lines on
  prescribed-divisor payments. If it is, merge it as METHOD-CX rather than adding a new line.
* **The ≪√η constant** is fine, but the population is far from explicit. That matters only if someone wants a finite
  witness; A2 already supplies many.

## Appendix: replays (scratch `/tmp/opusc_wild.v9Zq`, `uv run --offline --no-project python`, `ulimit -v 2000000`)

The scripts use Miller–Rabin, Pollard rho, the Jacobi symbol, a brute-force price over all splits ac|C in both directions,
and an NF1 enumerator over all coprime x,y,d with 4dxy=r+L.

* **A1.** The progression is p≡470401 (mod 702240).
  * Over the first 57 progression primes (p≤1.1·10⁸), the 50 that were priced (25 with m fully λ-positive and 25 controls)
    all had **min price 55**. Every minimizer had the form (55, first direction, a=c).
  * Every scanned p satisfied m≡3 (4), m≡2 (5), m≡1 (11), 7|m and (m/p)=(−55/m)=−1.
  * This confirms that the minimum part does not use λ.
* **A2.**
  * For the 25 λ-positive p, I tested every divisor r|m (where gcd=r) for Type II and Type I:
    * there was no aligned solution;
    * the largest such r was 463, a Type I label at p=82632481 with r≪p^{2/3}=1.9·10⁵;
    * the maximum of r³/(r+L)² was 45.
  * Control p=3279361: Type II r=1099 | m with (55,1,5). The condition is necessary.
* **A3.** At p=15919681, all r<2000 give 106 Type I and 28 Type II solutions, none aligned. The maximum gcd(r,m)³/(r+L)² is
  0.024.
* **A4.** Multiplicity:
  * W=661: p=8104320001, 8568500641, 14602848961, 15531210241.
  * W=661·881: p=4650374900641, 5877204332161.
  * For every t|W, m/t≡3 (4), (m/t / p)=−1 and the price is exactly 55 with the same minimizer shape.
