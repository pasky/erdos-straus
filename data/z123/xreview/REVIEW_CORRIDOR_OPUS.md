# Hostile cross-model review: `notes/z123/CORRIDOR.md` §§1–5

Reviewer: Claude Opus (side agent z123-rcorridor). The author is Astra.
Pins: **545fa55ee** (§§1–4, first version) and **b5e0be5dd** (adds §5 and §0 edits; supersedes 545fa55ee). The verdict below is on **b5e0be5dd**. The §§1–4 text is unchanged between the two pins except for §0.
Scope of this review: §0 and §§1–5. §6, if one is added later, is **not** reviewed here; a separate reviewer covers it.

## Verdict

**ACCEPT-WITH-FIXES.** I found no mathematical error in §§1–5. Every deduction listed under "Checked" was re-derived by hand, and the §3 and §5 algebra was also replayed independently (see Replay). The required fixes concern form, scope wording and triage. None of them changes a theorem.

**Triage.**
* §§1–4 are **NULL**: structural infrastructure for the cheap-mark corridor, recorded in a WAVES line only.
* §5 is **BARRIER-SCOPED**. It is a no-go for one loan construction, so it gets one FRONTIER §6 line, merged with the THREE §9 touch-theorem line because the root cause is the same. The note's §0 currently says `Triage: NULL`, which undersells §5.
* **STATUS delta:** none. Label PROVED (rel. the cited inputs) is appropriate.
* No ES claim and no CLAIMED proof. No major flaw.

## Checked line by line (hand)

**§1, matches and the mark rule.**
* **Proper matches.** Suppose C's f word is a proper prefix of P's f word. Then P makes an internal projected O visit. The SWITCH §2 portal lemma retimes it to an actual O visit, which splits off a cheaper odd return. Now suppose instead that P's f word is a proper prefix of C's. Retime C at that projected O visit, so C=C₁C₂ with f(C₁)=f(P). By injectivity of f, γ_{C₁}=γ_P, so ν(C)=r+ν(C₂)>r. Correct.
* **Mark rule.** I re-derived it. Write δ=ν(C₁)−ν(P₁).
  * If δ is even, C₁P₂ is odd and so ≥r. Then P₁C₂ costs ν(C)−δ<r, which is a donor with z≤a.
  * If δ is odd, P₁C₂ is odd, so δ≤ν(C)−r<0. Then C₁P₂ is an even donor with z≥b.
  * Edges go the same way, keeping the shared edge.
  * **Converse:** for z≤a(C), the f and g tiles at z coincide for P and C, so feasibility on P is the same as feasibility on C.
* **Disjointness** is LOAN §2's D P⁻¹ C, of odd cost ν(C)+ν(D)−r<r.
* **One unmarked interval per retiming.** Write s for the last index in L and u for the first in U. Then the unmarked edges are exactly s+1…u, which is nonempty. Correct.
* **(1):** both directions verified.

**§2, test points, order rule and switch rule.**
* **Exit intervals.** I verified that A sends (0,1)∪(−∞,−1) into (0,1) and B sends it into (−∞,−1). A⁻¹ sends (−1,0)∪(1,∞) into (−1,0) and B⁻¹ sends it into (1,∞).
* **Strict sides.** It follows that S lies strictly on the initial side of every traversal and T strictly on the terminal side. The g tape uses H(1)=1/p and H(−1)=−1/p, again positive and negative inputs.
* **Cut counts.** An a-cut on a given side counts exactly the f and g slit endpoints of P on that arc before T_C. The reasons are nested exit intervals and the disjointness of the closed exit slits of one tile. So cuts on one side form a chain, as claimed.
* **rev identity.** I checked rev(F)=J F⁻¹ J and the resulting identification of the side of S_D.
* **a-cuts before b-cuts.** If S_D preceded T_C on a side, then b≤a, which §1 excludes. That exclusion also covers the case S_D=T_C. Note that both points are cusps, so they can coincide a priori.
* **Switch rule.** After the rotation z↦−1/z, which preserves orientation, the increasing order from the incoming point is continuation then switch on f. On g the order is reversed by H, since det H=−p. So the switch rule follows. The same-side corollary at shared coordinates follows too.

**§3, forks.**
* **Previous letters at z.** Two incomparable a-cuts lie on opposite sides. At the meet z, each coordinate comes from a different side. So the switch indicators of P at z agree: both "no switch" in the inside case, both "switch" in the switching case. At w they are the opposite.
* **Arc images.** The f arc from A/A to B/A that avoids the incoming point maps into (0,1) on g, because M is a circle homeomorphism carrying the incoming point to the incoming point. It contains [1,∞] (inside case) or [−1,0] (switching case).
* **Inside case, (2).** I re-derived (2) from three facts: M(∞)∈(0,1), M⁻¹(∞)∈(0,1), and the incoming point landing in (−1,0), which forces b>0. M(1)<1 then gives c>a+b+d.
  * x<d/c and x>1/(2k), because x∈A^k((−∞,−1))=(1/(2k),1/(2k−1)).
  * c>(2k−1)d+(2l−1)(a+(2k−1)b), from 0<M(x_P)<1/(2l−1) with x_P<1/(2k−1). This uses that P's run of A's from z is exactly k.
  * Both arms mixed is impossible, since (2k−1)/(2k)+(2l−1)/(2l)≥1.
* **Switching case, (3).** Re-derived as follows:
  * b<min(a,d) and c>b+|a−d| come from M and M⁻¹ at 0 and −1.
  * c<a+d−b comes from the incoming point in (1,∞).
  * The A/B point lies in ((b+d)/(a+c), d/c).
  * For both arms mixed, adding the cross-multiplied inequalities gives c>a+d+3b, which contradicts the upper bound when k,l≥2.
  * The A/A point lies in (1/(2k), b/a), and A/A precedes A/B because A/B is the right donor.
  * 0<2kb−a<b. The identity (2kb−a)(2lb−d)−p = b(4klb−2kd−2la+c)>0 gives p<(…)(…)<b².

**§4.**
* "Separate coverage" has no index (1) on either tape. Two single corners would then give b≤a, so at least one boundary is a two-corner antichain.
* **Same kind.** Under rev, the left/right convention is preserved and maxima become minima. So the f-max a-cut and the f-min b-cut lie on the same side, as do the g ones. The order rule gives ≤, and absence of (1) gives equality.
* **Switch pattern at w.** At w, P switches on both tapes in the inside case and on neither in the switching case.
* **Different kinds.** Strict overlap holds by the same-side corollary. Correct.

**§5 (b5e0be5dd).**
* **Hypotheses.** I checked them against the true slopes of P:
  * The touch lies strictly inside an f A-run, so letters a_f and a_f+1 of P are A. This gives I,I′>1.
  * The switch rule needs only proper matches, not minimality. So P switches on g at a_g and at b_g, and the block is a full A-run. This gives B A^l | A^j B, hence J∈(2l−1,2l) and J′∈(2j−1,2j). Both use the strict B pre-images (1,∞) and (−∞,−1).
  * The g initial test point is −1/p, not −1. The slope recursion only needs it to be negative, so that is fine.
* **Same relative matrix.** The relative matrix M computed from the target's words equals P's at the center. The target prefixes are Θ-translates F_D F_P⁻¹·(P prefix) and G_D G_P⁻¹·(P prefix), and G_P G_D⁻¹ H F_D F_P⁻¹ = H.
* **Shape.** The 8-run count (f_runs+g_runs−4=4, with f≥3 and g≥5) gives the shape. There is no free reduction, because of the B's on both sides on g and the merged B's on f.
* **(5).** Verified from M(−1/I)=−1/J and M(1/I′)=1/J′.
* **(7).** Verified using S≤(q+1)/4, Z≤(q′+1)/4 and q=b+2iu, q′=b−2i′u. The numerators are positive by V<J<2l and −V<J′<2j.
* **(8).** Verified by expanding R=IJ−UJ−VI and R=I′J′+UJ′+VI′.
* **The chain to the contradiction.** Each step checks:
  * l=j=1 (so m=2), since 2δ<1.
  * |3U−V|<2δ.
  * R>1+|U+V|, and R≤1+δ from the sum of the two lines of (7).
  * |U|<3δ/4 and |V|<5δ/4 (from 4V=3(U+V)−(3U−V)).
* **Constants.** All recomputed:
  * Cauchy gives (1.98406+1.96317)²/32 = 0.4868.
  * AM–GM plus convexity gives se+s′e′≥1/32.
  * The total is 0.5181 > 16/31 = 0.5161 > 4/7 − 1/16 = 0.5089.
  * The loss for i≥2 is 17/32. The loss for n≥2 or h≥2 is ≥(1−2|U|)/8>1/16.
  * n=h=1 and i=i′=1 give v=−5u, hence 4|U|<δ, b>31, and 2δ≤33/64<16/31.

## Replay (independent; exact arithmetic; uv, `ulimit -v` 2–3 GB, one process, each run under 10 min)

1. **Symbolic check of §5 (4) and (6)** (sympy). p is a free parameter, and x,t,w are solved rationally from HF=GH with G=A^S B^n A^(−m) B^h A^Z. All of the following hold identically:
   * d=pn−qx=q′w−ph, q′−q=4td, E=W+4md, x=nE+d, w=hW−d;
   * tE=mq′+S+Z and tW=mq+S+Z, for general m;
   * at M=−(A^S B^n A^(−j))⁻¹ H A^x B^i: u=−2d, b=q+4id=q′−4i′d, c=E−4jd, v=−2(S−ic+jq), i′c=Z+lq′−v/2, det M=−p.

   **Only the displayed orientation was checked.** The tape-exchanged version is taken on H-symmetry.
2. **Slope lower bounds of §5.1.** I tested 2·10⁵ random positive prefixes with up to 9 runs and start points −1 and −1/p. The checks were s(N+1)≥1 and e(N+1)≥1, with J∈(2l−1,2l). The minimum observed was 1.0588, consistent with the true bound 2/(2N+1).
3. **Exhaustive interval check of the §3 inside fork.** The search covered a,b,d<36 and c<108, with k,l≤3, about 3·10⁶ feasible configurations. It encoded only the point hypotheses (incoming point, A/A, A/B and B/A positions). Results:
   * the shape (2) held every time;
   * there were 64,893 mixed-X cases, with 0 violations of 2kd>c and d>(2l−1)(a+(2k−1)b);
   * 0 cases had both arms mixed.
4. **Exhaustive interval check of the §3 switching fork, both arms mixed.** The search covered a,d<40 with the (3) range, k,l≤4. It found 9,656 feasible configurations and 0 violations of min(k,l)=1 or p<(2kb−a)(2lb−d)<b². So the case is **not vacuous** at the interval level.
5. **§5 falsification search** (EVIDENCE only; the slope scan is on a numeric grid). I enumerated integer signed targets with S,Z<9, n,h≤3, m∈{2,3,4}, p prime ≡1 (4). This gave 238 solutions, with all splits i and j. **No split** admitted P-slopes that were even feasible: none for m≥3 and, in this range, none for m=2 either. So there is no counterexample, and the budget test was never exercised.

Not checked:
* the upstream inputs (EISEN, MINWIND, SPLICE, the SWITCH §2 portal lemma, LOAN §§1–3, WINDSEMI signed winding), which are taken as given;
* realizability of any configuration at an actual prime;
* the tape-exchanged §5 computations;
* §6 and anything after b5e0be5dd.

## Required fixes (by location)

1. **§0 Triage.** Split it: `NULL (§§1–4); BARRIER-SCOPED (§5, merge with the THREE §9 touch line in FRONTIER §6)`. Set `Review:` to this file once the fixes land.
2. **§0 Result, §5 sentence.** State the hypotheses exactly:
   * proper matches on both words and both tapes;
   * ν(C)+ν(D)=r+1;
   * the touch lies strictly inside an A-run of P on the touching tape, and the gap is an A-block on the actual normalized other tape.

   State the conclusion in two parts: m≥3 is excluded at **every** r, and m=2 forces r≥9. Also state what is not covered: a touch at a switch, B gaps, multi-run gaps, and no touch (strict overlap). Add that the n-dependence r≥8n+1 of THREE §9 is **not** recovered.
3. **§1 "Matches" paragraph.** Make the donor-side argument explicit: retime C at the projected O (portal lemma), split C=C₁C₂ with f(C₁)=f(P), so γ_{C₁}=γ_P and ν(C)>r.
4. **§1 mark-rule proof.** Say that the witnessing donor is the splice (P₁C₂ or C₁P₂), not C. Give the converse reason: for z≤a(C) the tiles at z coincide for P and C, so feasibility transfers.
5. **§3 first line ("All of [z,w] is physical by §1").** Cite LOAN §2 (the rectangle rule) directly. §1 only quotes it.
6. **§4 last paragraph (the r=3 remark).** Either specify which pairs give the loans (same-side a/b corners at an equality, with the borrowed interval on the uncovered tape only), or delete the sentence. As written, "extremal pairs on each covered tape … on the opposite tape" is unverifiable.
7. **§5 notation.**
   * The display labelled "(4)" collides with "its equations (4)" (LOAN's) in the same sentence. Renumber it, e.g. (4′).
   * Give the dictionary from LOAN (4): (u,v,R,q,j) → (x,t,q,q′,−m).
   * Flag the reuse of S (the §2 test point versus an exponent here), m (LOAN's minimum cost versus the block length here) and M.
8. **§5.1 (optional).** The induction actually gives 2/(2N+1). Stating it would add margin, but it is not needed.

## Assessment

§§1–2 cleanly upgrade LOAN §1's marks to exact cut sets, using at most four donors and a switch rule. This is useful bookkeeping and correct, but it forces no exit. §§3–4 are correct case analysis. The "different kinds" case and the one-sided antichain case stay open, as the note says. §5 is a correct asymmetric generalization of the THREE §9 exclusion (m=2, r≥9), with weaker n-dependence. It is strong evidence against short long-A-gap loans at a touch, but it does not supply loans and does not touch ES.
