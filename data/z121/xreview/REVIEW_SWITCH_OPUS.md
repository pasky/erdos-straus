# Cross-lab hostile review: z121 `notes/z121/SWITCH.md` (Opus)

Reviewer: Claude Opus (side agent z121-rswitch), 2026-12-28. Author: Astra lane.
Pins reviewed: `5c0e15143` (initial), `c35e9857a` (adds §6), **`e3a5e287b` (final, the subject of the verdict)**.
Diffs read: `11bdbc0f9..5c0e15143` (note + `scripts/z121_switch.py`), `5c0e15143..c35e9857a`, `c35e9857a..e3a5e287b`.
The script is unchanged after `5c0e15143`. Inputs read: `EISEN` §§5,6,8,10,13; `MINWIND` §1; `WINDSEMI` §§2,5; `FLOW` §§1,14–18.

## Verdict: ACCEPT-WITH-FIXES (at `e3a5e287b`)

Scope accepted: these are scoped statements about one signed-switch/loan mechanism and one "retain a turn" descent rule. They are
not results about ES. I found no claim of ES, Type II, or eventual ES, and the note makes none. Triage **BARRIER-SCOPED** and
`STATUS delta: none` are right. At most one FRONTIER §6 line belongs here, merged with the FLOW §§14–18 one-orbit/restoration
root cause. Nothing should go into STATUS.

## What each part is, and its status

* **§1–2 (tests I, II).** Test I `U=bar(V)` ⇔ `e=f, e|u+r, e|v+s`. This is exactly WINDSEMI §2 (3), the six-run opposite-letter
  Type I decode, in signed-axis language. Test II ⇔ EISEN Thm 6.1 three-run form. Both are **re-encodings**, and the note says
  so honestly ("exactly WINDSEMI §2 (3)"; "Not all Type I solutions are claimed"). The new content is the geometric realization:
  the whole g word lies on the omitted f diagonal of tile `A^uQ`.
  * Checked by hand: the label dynamics; no-wrap at ±H via the common A/B exits (`c+d≡0`, `d−c≡0`); the formula
    `Y_u=[[p,−2v],[2u,−e]]`; the rounding `x=nearest(v/e)`, `z=nearest(u/e)` (from `p/(4u)=v/e−1/(4ue)`, where v/e is never a
    half-integer); `U₁₂,U₂₁,U₂₂`; `e≡3 (4)`; the claim that the I conditions are the centered-representative equalities;
    necessity of `z=−w` in II; and "all Type II words occur" (the case where v and s are both positive is excluded because a ν=1
    return cannot visit E, by MINWIND §1 cost ≥1 per O→E leg).
  * Checked by reading only: the pQ-meets-only-`B^jQ` geometry (correct).
  * **Not independently replayed:** the sign-pattern argument of the **portal lemma**. This underpins "no two whole forward
    gaps". It is plausible, and the conclusion I actually needed (no E visit at ν=1) also follows from MINWIND.
* **§3 (3361 example).** Independently replayed with a separate engine: my own reduced-word routine plus Rademacher Φ via
  Dedekind sums and EISEN (5).
  * Both inputs are winding-3 returns. Their g words are exactly the listed ones.
  * The signed I walk `A⁹B¹⁷³⁸A¹³` has **ν=1**, and its reduced g word is
    `B⁻⁹³ A B A B⁻¹ A⁻² B A⁻¹ B⁻¹ A⁻¹ B⁻⁶⁵`, matching (3).
  * Also checked: `e=f=11`, the Type I denominators summing to 4/p, and the four FLOW §15 orbit tests all failing.
  * This is a legitimate CERTIFIED illustration at a prime with r=1. It does not bear on a minimum r>1, and the note says so.
* **§4 (majority cut theorem, final form).** Checked line by line; **correct**.
  * `m≥2` when `r>1`.
  * Subtracting m on the O exits leaves no negative circuits.
  * `d(O₋)=D₀=r−m`, and a minimum odd P has a single O departure.
  * On T, backward σ minus forward σ is at least `r−1`.
  * Each occurrence of P lends at most its δ-drop. The total drop is 2D₀, which gives the conclusions for `r<2m−1` and for two
    disjoint loans.
  * The `2D₀` half-integer cuts give the strict majority, using `r−1>D₀ ⇔ m>1`.
  * Contiguous loans contain both central cuts. The `2k−1` marked cuts are right: every gap has at most D₀/k unmarked cuts.
  * In the case `D₀=0`, σ vanishes on both sheets.
  * The ν=1 computation for (3) via Ω is independently confirmed numerically at 3361 (above).
  * The "number of reversed blocks = number of sign blocks of U" remark is right. At 3361, U=ABAB⁻¹ gives two blocks, so the
    single-stretch clause does not cover the §3 walk, and the note now says so.
  * The earlier `5c0e15143` version had a packing bound `⌊2r/(r−1)⌋` that was missing the hypothesis that the walks borrow only
    from P, plus a muddled "even by minimality". Both are superseded and fixed by the "different occurrence of P" hypothesis.
* **§5 (finite screen, EVIDENCE).** The author script was replayed (exit 0, 0.1 s, at most 0.9 GB). A reviewer engine reproduces
  the II start set `{1,5,25,29,34,170,841}` at 3361 with a fully general (m,b) loop. The I companions of (9,1027) are
  `(13,711)` and `(79,117)`. I did not reimplement the I start list beyond these.
* **§6 (hard-progression family).** Checked by reading: CRT reducedness (all gcds checked: `4n−1`, `3n−1`, `5n−2` and q against
  the (5) modulus); the sign condition as half of the units mod 4n−1; Siegel–Walfisz moduli `O(n³)=(log X)^{60}`; the `M≠1` logic
  via `B+B′=4A` and (6). I also checked:
  * The II elimination: Δ≥0; Δ=0 forces L=1 and 4|B; Δ>0 gives `L=kdΔ`, `δA=kbΔ`, hence `Δ=δ=1`, `B≡3 (4)`, `A≤(B+1)/4`. This
    kills rows 3 and 6 by size, rows 4 and 5 by `8n−3≡1 (4)`, row 2 by δ=−1, and every second choice.
  * The I elimination: identity (9), the coefficient split, and the positive cross terms.
  * §6.3: the singular cases (`60j≡41`; `25m≡k` with `5∤k`; `60ma≡1`) and the final count
    `τ(n)(q³+X log³X/(n²q))=o(X/(n² log X))`.

  Independent numerics, reviewer engine:
  * At n=2201 (the first admissible n; q=26407 prime), `p=7095388529041` satisfies (5), (6) and the sign condition.
  * The six-run matrix is `[[5,−6],[10n−4,−q]]`, w is integral, and `DPD⁻¹=Pᵀ` holds. The turn rows equal (7) exactly.
  * A direct full search finds **no** II payment from any of the 12 coordinates. The small one, h=n, was searched exhaustively
    using only the `E≡−p (4n)` bound.
  * There is **no** I companion for the three same-sign labels. The other three labels have opposite signs.

  This instance is consistent with the theorem. It is not required by it, because the theorem is asymptotic.

## Required fixes (form and scope; none changes a theorem)

1. **§0 Result.** State the hypotheses of the cut statement:
   * each backwards traversal reverses a *different* occurrence of P;
   * "strict majority" needs `r>m`, and for `r<2m−1` no T is financed at all.

   Also replace "hard primes" with "primes p≡1 (840)". These primes carry a ★ payment by construction (`p≡−1 (11)`), so they
   are not ES-hard. This is "hard" only in the residue-class sense.
2. **§3, new FLOW §18.2 sentence** ("the first of the two indicated events in (31) is necessary, hence the shortcut cannot exist
   there"). As written it is an unproved assertion. Either give the short argument (which (31) line blocks which interleaving of
   the new bridge) or label the sentence Assessment.
3. **§0 Label/Review.** Mark §3 as CERTIFIED (exact matrix identities, script). Mark the portal lemma's sign argument
   "reviewed by reading only". Update `Review:` to cite this file. The same applies to the `scripts/z121_switch.py` docstring if
   it is reused.
4. **§2 portal lemma (recommended, not blocking).** Add a small randomized finite check of the sign lemma: for a positive
   A-starting word `W₁∈Γ₀(p)` (resp. reaching E), with g prefix `B^iRB^j`, check that `DW₁D⁻¹` is negative. Alternatively
   restate "no two whole forward gaps" as resting on the lemma, which is reviewed by reading only.

## Not independently checked

* The portal lemma's sign/continuant argument and its "retimed simultaneously" claim (read only).
* The §2 "physical shortcut" paragraph on cutting at maximal free cancellation (read only, plausible).
* The F2 screen remark at 241.
* The full I start list at 3361 beyond the two labels above.
* The §6 asymptotic constants, other than by reading.

No dual-graph reconstruction was done. All replays were arithmetic, at most 0.9 GB, one process, and under 2 s each except one
replay that hit a reviewer-side loop bug and was rerun corrected.
