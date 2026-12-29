# REVIEW_INTERSECT_OPUSD — hostile cross-lab review of z131 INTERSECT at `23d29bcd8`

Reviewer: Claude Opus (Pi side agent z131-rintersectd). Author: Astra (GPT). Internal review only, not refereed.
Object: `git show 23d29bcd8:notes/z131/INTERSECT.md`. The lane diff `a0563abc2..23d29bcd8` adds only this note: 155 lines, no
scripts, no data. Primary source: Hughes arXiv:2612.15815v1, local `h.txt`, §§4–8 (ll. 1418–2280) and Lemma 35 (l. 2449).
Inputs read: WIDE `643c46606` §§2, 7 in full. I also glanced at the §7 verdict lines of the WIDE reviews F–I, and at the
post-pin fix `92b2e8b0c`, but only to judge the REGISTER issue (§2 below).

**Verdict: ACCEPT-WITH-FIXES**, provided the §3 correction is applied. It is applied in `92b2e8b0c`, which I checked.
* **What is wrong.** At the pin, §3 contains a genuine but local error, the one REGISTER found. I confirmed it by hand and
  by an exact replay. The stated one-point probability is false, and the proof of (4) rests on it.
* **What survives.** The conclusion (4) still holds, with 15 exceptional classes in place of 9. Nothing downstream changes:
  not the `12/r` hit bound, not (5), (7), (8), and not §§4–5.
* **The rest.** I found no other mathematical error in §§2–5. The remaining risks are inherited: unrefereed Hughes, GRH, and
  the WIDE adaptation. There are also parameter-regime and form issues; see §4.
* **Alerts.** There is no CLAIMED proof and no major flaw, so I sent no alert.
* **Triage.** NULL for STATUS (a partial-transfer engine). STATUS delta none. I agree with both.

## 1. Coverage

**Checked by hand, line by line:**
* §1 statement and the application example: the identity `u(4bs−1)+(u−s)=s(4bu−1)`, the three marks `C=−u, 4suβ±−u`, and
  why `C=0` and `C=−ν` exclude exactly `1+64pg₀s²` and `1+64pg₀u²`.
* §2 reduction: the Cauchy square, `H=F F′−μ²`, the identification `t=mk, t′=m′k′` with Hughes's
  `P=(Dbm,s), Q=(Dar,k)` from (8.3), and the relation `b(t+ν)=a(t′+ν)` from `det(P,Q)=Dν(a−b)`.
* Every parameter inequality in the §2 bullets, at `J=e^{w^.8}`, `R=e^{w^.86}`, `K=w^.3`, `w₁=e^{w^.7}`, `U=L^300`.
* §3: the one-point counts, the total variation behind (4), and the affine congruences behind (5).
* §4.1: the frame-lift entries, the forward and backward Schur bookkeeping, (6), (7), and the loop/Cauchy truncation step.
* §4.2: the subset-inversion error and (8), the triangle inequality over paths, and the telescoping.
* §5: the log-size budget and the transfer of the majorant.

**Checked against Hughes:**
* (4.1)–(4.4), Lemma 25, (5.2)–(5.6), Lemma 26 and (6.1);
* (7.1)–(7.2) and Lemma 27;
* (8.1)–(8.12), Lemmas 31–32 and Lemma 35.

**Replayed.** Scratch `mktemp -d`, `uv`, `ulimit -v 1e6`, one process, under 10 s each. The scripts are uncommitted.
1. **One-point law.** For r∈{7,11,13,17}, with 60 random `(ν,D,a,b)` per r, I enumerated all `(P,Q)` with
   `det=Dν(a−b)≠0`.
   * The relation `b(t+ν)=a(t′+ν)` has 0 failures.
   * `P(t=C)` equals `(r−1)/(r(r+1))` exactly when `b(C+ν)≢aν`, and `(2r−1)/(r(r+1))` exactly when `b(C+ν)≡aν`.
   * There are 0 mismatches. The pin's value `r/(r²−1)` is neither.
2. **Fixed-field test behind (5).** For r∈{11,13}, with 300 random `(Q,W)`, `det(Q,W)=−ν`, every nonzero non-`(−ν)` mark and
   both tests, I counted the solutions `(h,a−b)` mod r. The maximum is exactly r, a single line. So every test is a
   nontrivial affine condition. ✓
3. **Total variation behind (4), corrected version.** r∈{29,31}, three random marks, all b for a fixed a. Off the
   corrected exceptional classes (13 here, ≤15), `r²·TV≤9`. On them, `r·TV≤5.7`. ✓

**Not checked:**
* Hughes's proofs beyond the cited pages: Lemmas 29–30 and 33–34, and the major-arc lemmas, which INTERSECT does not use
  for the masked difference.
* WIDE §2.3 and §7's major arcs, beyond re-deriving their size conditions at the new parameters (§3 below).
* CORREL, the z84 GRH formalization report, and all downstream users (MANY, SIDESTEP, REACH, REGISTER).
* Effective constants.

## 2. The REGISTER point (§3, "Local estimates"): confirmed, local, now fixed

**The pin's claim.** "At any specified nonzero value the probability for t is `r/(r²−1)`", hence "both are `1/r+O(1/r²)`".
The claim then derives (4) from this, with simultaneous hits confined to 9 classes of b.

**The correct count.** Fix `δ=Dν(a−b)≢0`. Then `(P,Q)` is uniform among the `r(r²−1)` pairs of determinant δ. For `t=C≠0`
one needs `P₁≠0` and `Q₂=CDb/P₁`. The determinant condition then reads `P₂Q₁=CDb−δ=D[b(C+ν)−aν]`.
* If the right side is nonzero, there are `(r−1)²` solutions, so the probability is `(r−1)/(r(r+1))=1/r+O(1/r²)`.
* If it vanishes, i.e. `t′=0`, the `P₂=0` slice adds `r(r−1)`. There are then `(r−1)(2r−1)` solutions, and the
  probability is `≈2/r`.
* Symmetrically, `t′=C′` has a doubled probability when `bν≡a(C′+ν)`, i.e. `t=0`.

**Why it matters.** On these 6 extra classes of b the marginal of t, or of t′, is off by `≍1/r`. The pin's "TV is
`O(1/r²)` outside the 9 simultaneous-hit classes" is therefore **false**, and its proof of (4) is invalid as written.

**Consequences, checked one by one:**
* **(4).** It holds with the exceptional set `{b(C+ν)≡a(C′+ν): C,C′∈marks∪{0}, at least one a mark}`. That is `≤4·4−1=15`
  classes, each a single class mod r because `C+ν≢0` and `ν≢0`. The Schur weight of the exceptional b is still
  `≪2^K(1/r+1/Y)`, so the right side of (4) is unchanged. Replay 3 confirms this.
* **The `12/r` hit bound.** It survives, because each of the six tests has probability `≤(2r−1)/(r(r+1))<2/r`. It is
  used in §4.1 (the 48/r), in the extra-set bound `O(L^96 B L^{−10⁹})` and in §4.2 (the 12j/r), and all of these stand.
* **(5).** Unaffected, since it is a deterministic count at fixed `g_r` (replay 2).
* **The degenerate case `r|a−b`.** The probability is `1/(r+1)`, as the note says. ✓

**The fix in `92b2e8b0c`.** It rewrites §3 with exactly this count and the 15-class set, and notes that zero is not a mark,
so (5) and `12/r` are unchanged. I checked the new text and it is correct.
* **Residual nit.** The new text says the exceptional probability is "only bounded by 2/r". The exact value
  `(2r−1)/(r(r+1))` is worth stating, because the strict inequality `<2/r` is what keeps the `12/r` constant.

## 3. Substance: the main deductions

**(a) Parameter regime (§2 bullets).** This is a **new** regime. WIDE §2 and §7 were reviewed at
`J≈l^.05, R≈l^.3, w₁≈l^.05, U=e^{w^{5/4}}`. INTERSECT uses `J=e^{w^.8}, R=e^{w^.86}, w₁=e^{w^.7}, U=L^300`. So the WIDE
reviews do **not** cover INTERSECT's unweighted `Q_Y≪xYU^{−210}`, and only the §2 bullets carry it. I re-derived each of
the following. ✓ throughout.
* **Scales.** `log Y∈[e^{w^.7},e^{w^.75}]`, and `log d₀≪JK e^{w^.7+O(w^.3)}≤J e^{w^.75}`.
* **Lists.** `(J+1)^K=e^{w^{1.1}}`, which is `f^{o(1)}` and `≫U, R`.
* **Dirty sectors.** `B_*^K=e^{O(w^{1.16})}=f^{o(1)}`. Hughes's `ε=B_*(J+1)^{−K}+B_*^Kf^{−1/4}` is `≈e^{−w^{1.1}+w^.86}`.
* **Hölder step.** `(log(d₀Y)+KJw)/R→0`, as needed for `(max#_j)^{1/(2R)}≪1` in (8.11).
* **Goodness.** `(J+1)^KY^{−1/2}` and the `w_{i*}/6` cutoff, with spacing 16 = 8c.
* **Primitivity.** It holds because the k are primes `>x^{1/(2w²)}>Y`.
* **WIDE (7) at the new scale.** The exponent `j(2H log U+K log j+O(K))` with `j≍L/e^{w^.7}` is
  `O(L w^{1.3}e^{−w^.7})=o(L/w²)`.
* **Major-arc band saving.** `f^{−1/4}=e^{−e^{w^.7}/4}` beats every `L^{O(1)}`.
* **Clean Lemma 26 bound.** It needs `Y≫T²=L^{6·10⁵}`, and `Y≥f` gives this.

**The onset is galactic.** `ε^{1/2}≈e^{−w^{1.1}/2}` must beat `U^{−950}=e^{−285000w}`, which needs `w^{0.1}>5.7·10⁵`,
i.e. `log log p ≳ 10^{57}`. The masked bound needs `w ≳ 10^{43}`. The note's "no effective onset" is accurate, but it
should state this order of magnitude (fix F3).

**(b) Reduction (§2).** Subtracting `μ²Q_Y` leaves a **raw-only** sum with kernel times H. This is exact algebra: both
squares share the raw equation, and the shared-prime and `t=0` parts are absolute. The H mask is a function of positions
and lists via (3) on every raw edge. At arithmetic states `∏G|P₁`, so `t=mk` holds exactly. The design `C(C+ν)≠0` is
**essential**, not cosmetic:
* `t≡0` iff `r|m` or `r|k′`, which depends on the coefficients α and β;
* `t≡−ν` iff `t′≡−ν` iff `r|h`, which is a simultaneous hit at every b;
* so with `C=0`, (5) collapses (at a fixed input with `Q₂≡0`, every output hits);
* and with `C=−ν`, the TV in (4) is `≍1/r` at every b, so (4) sums to `≍w`.

The INTERSECT engine therefore **cannot** carry marks at 0 or −ν, which is the extension REGISTER is attempting. Any
downstream proof needing such marks needs a new idea, not a patch (fix F5).

**(c) The clean sector (§4.1).** I checked the frame-lift entries directly:
* `⟨g′|h|g⟩=h(g)δ`;
* `⟨0|h|g⟩=|G|^{−1/2}h(g)`;
* `⟨0|h|0⟩=𝔼h`;
* `ι M ι*` reproduces `QhQ`, `PhQ` and the rest, so compression to degree ≤B cannot increase the norm. ✓

**Forward Schur.** On `I=J₁∩active(input)` the input point is fixed. Retain or release then costs net weight 1, which with
the subset coefficient gives `4^{|I|}`. On `J₁∖I` the cost is `≤48/r`. Since the `g_r` are independent and the hit bound
`12/r` is uniform over edges, these combine multiplicatively with (5) on I. This gives (7):
* the `L^96` is `∏(1+48/r)≤e^{96w}`;
* the `i=1` term is `B·24·L^{−10⁹+96+o(1)}`;
* the `Y^{−.1}` part needs `T₁log(24B)=O(w^{1.86})=o(log Y)`. ✓

**Three-part split.** Part 1 is J₁ meeting the active input. Part 2 is the rest of J₁ meeting the active output. Part 3 is
the remainder.
* In parts 1 and 2 one direction is `≪L^{−10⁸}`.
* The other direction is `O(L^96)`, plus a term of type (7) when J₁ also meets the opposite active set. I checked that this
  term does not spoil the `O(L^96)`.
* Part 3 is the mean over J₁ disjoint from the common active set. Restoring the J₁ that meet it costs
  `O(L^{96}BL^{−10⁹})`.

**Truncation.** The error (6) is correct: `binom(H,j)≤binom(H,T₁)binom(T₁,j)` for `j≤T₁≤H`. I also derived the sharper
`1+2^{T₁}binom(H,T₁)`. The `1+3^{T₁}` factor is cheap against
`(96w)^{T₁}/T₁!≈(96e/10⁶)^{10⁶w}`. The loop/Cauchy device with reciprocal weight ratios is the standard weighted-Schur
form. ✓

**(d) The degree bound (§4.2), (8).**
* `𝔼4000^N=∏(1+3999·P_r)≤e^{3999·12·2R·2w}≤e^{192000Rw}`.
* `(9/1000)^B=e^{−4.71·10⁸Rw}`, so the product is `≤L^{−4.6·10⁸R}≤L^{−10⁷R}`. ✓
* **Triangle inequality.** At a fixed endpoint and fixed old lines, the new-space vector is `Σ_p c_p H_p`. Its component
  above B is at most `Σ|c_p|·(𝔼Maj_p²)^{1/2}`, and `Σ|c_p|` is the absolute word. The absolute word is `O(1)^R`:
  * the clean absolute raw Schur bound is absolute (Lemma 27, raw, `I=∅`);
  * the `4^K` dirty terms are tiny.
* **Telescoping.** It needs `‖A_H‖=O(1)`. This holds because the blocks are multiplication operators of norm ≤1 and the
  block Schur test applies. ✓

**(e) Transfer (§5).**
* The decomposition `∏H_e=poly+err` with `|err|≤Maj` is a pointwise identity in g, so it transfers termwise.
* The joint modulus, the number of residue classes (`≤∏r³`) and the number of subsets (`≤max𝓛^B`) all have log
  `O(B L e^{−w^.98})=o(L/w²)`, since `w^.86−w^.98→−∞` faster than any `log w`.
* Lemma 35's error `S²min(A,B)^{−1/100}` with `min≥x^{1/(2w²)}` absorbs this.
* The model majorant costs `≤L^{−5·10⁶R}` times the absolute model trace `⟨u,(|A||A|*)^R u⟩≤O(1)^{2R}`. ✓

**(f) Final assembly.**
* A moment of `L^{−8000R}` gives `≪d₀YxL^{−3400}` in (8.11).
* The difference is `≪xYL^{−1000}`, so `|T_Y|≪xL^{−500}` and (1) holds with room to spare. ✓

**Possible gaps (none fatal, all expository).**
* **G1.** The backward analogue of (5) is asserted as "identical" and not written. I checked the algebra with z fixed and
  z′ varying: it gives the same affine nontriviality, by the symmetric case split.
* **G2.** In §4.1, "geometric mean … negligible" leaves implicit that the opposite-direction bound for part 1 includes the
  (7)-type terms with J₁ meeting the active output. They are small, so this is harmless, but it should be said.
* **G3.** The "absolute word" in §4.2 is in line variables before Lemma 25, while its `O(1)` bound is proved in register
  form. The isometry of Lemma 25 bridges the two, but the note should say so in one sentence.

## 4. Form, labels, scope

* **F1 (mandatory, done in `92b2e8b0c`).** §3 one-point count and the 15 exceptional classes. Add the exact value
  `(2r−1)/(r(r+1))` (see §2).
* **F2.** In §0 Label, record the regime change. The unweighted `Q_Y` bound is **re-derived** at new parameters, not
  inherited from WIDE's reviewed regime. Cite the WIDE §7 reviews (F–I) as covering only `J≈l^.05` etc. Change Review:
  none to cite this file. "Cross-review owed" stays until a second reviewer agrees.
* **F3.** State the onset order: `log log p ≳ 10^{43}` for the mask and `≳10^{57}` for `Q_Y`. Any downstream "every
  sufficiently large p" inherits this.
* **F4.** In §0 Result, replace "block counts of primes dividing `b²+4pg₀`" by its actual scope:
  * only primes in `[L^{10⁹},exp(L/e^{w^.98})]` outside the bands;
  * at most three marks, each avoiding 0 and −ν;
  * the error is absolute, so (1) is vacuous once `μ≤L^{−200}`.
* **F5.** Add one line to "Limit": marks at 0 or −ν (r dividing m, k′ or h) are outside this method for structural
  reasons, as in §3(b) above. This is the precise boundary that matters for REGISTER, SIDESTEP and REACH.
* **F6.** Add a notation table for the overloaded symbols:
  * B: degree cutoff vs Hughes's `B=KR`;
  * Q: projection, position, `Q_Y`;
  * P: projection vs position;
  * b: band product vs arrival (flagged in the note);
  * I, J₁, R, U, as used in Hughes, WIDE and here.
* **F7.** Write G1–G3 out in one sentence each.
* **F1–F4 screens.** These are adequate, and the scope sentence ("not by itself a third strict drop … no ES result") is
  accurate. Nothing here supports a claim of three strict moves. INTERSECT supplies only a masked, unconditioned bilinear
  bound.

**Triage.** NULL for STATUS (an engine input), STATUS delta none. If a downstream note uses it for a RECORD, this engine
needs a second independent cross-lab (non-GPT) check of §4.1 at that time.
