# Hostile review C: z126 SYNC at `bd3e7ac86`, mainly the new §5 and its §0 (Opus 5.5, cross-lab on Astra work)

**Verdict: ACCEPT-WITH-FIXES** for the mathematics of §5 (and the §§1–3 edits since `0e4154644`). **Triage: REJECT the
proposed "candidate HEADLINE"; recommend NULL (corollary of §§1–3) and STATUS delta: none.** I found no mathematical error.
This is not a CLAIMED proof of ES or of any family. It does not address winding one, Type II or any ES window, and the note
says so.

The main substantive objection concerns significance, not correctness. For fixed ends (i,k), **all `2^m` returns of §5
traverse the same downstairs edge multiset**: the m blocks each consist of three copies of L and one copy of R. So the
returns visit the same cells and the same edges, the same number of times, and differ only in the order in which the copies
of L and R are read. The exponential count is a rearrangement count. It creates no new turn, label, anchor or edge
support. Any cut, flow or relative-homology certificate (EISEN §§10,13, SWITCH §4) evaluates all `2^m` returns identically.
It therefore does not strengthen, in any useful sense, the STATUS clause "`≫p^(19/23)` prefix-free g words". That clause
counts paths with distinct anchor labels and edge-disjoint middles (FREEFORM §11).

## 0. Coverage

* **Read:**
  * `git show bd3e7ac86:notes/z126/SYNC.md` in full;
  * `git diff 0e4154644..bd3e7ac86 -- notes/z126/SYNC.md`, which comprises `4f98cb681` (§§0–3 fixes answering reviews A/B)
    and `bd3e7ac86` (§0 extension block, §5);
  * **no scripts or data** belong to this lane commit. The other files in that range (CONTROL, MIX, SKEW, TIES, WILD3 and
    their reviews) come from merges and were not reviewed here.
* **Inputs read for this review:**
  * SWITCH §§1–2, including the portal lemma;
  * THREE §8;
  * EISEN §§5,6,8,13;
  * FREEFORM §§11–13, including (14), "Generic negative midpoints" and the multiplicity paragraph;
  * SPLICE §8 (prefix-freeness);
  * CONTROL §§0–1 (the `E_ij` cut entries);
  * prior reviews A (`REVIEW_SYNC_OPUS.md`) and B (`REVIEW_SYNC_OPUSB.md`);
  * the STATUS odd-winding row (lines 84–85).
* **Not checked:**
  * FREEFORM (14) and the §12 hierarchy internals;
  * Duke;
  * the Siegel and class-number count beyond its statement;
  * CONTROL §4 arm geometry, including the new sentence on "undoing the left S" and the merger accounting behind (1). I
    take (1) from reviews A/B/CONTROL-B;
  * EISEN §13 σ as a graph automorphism, beyond reading it;
  * any numerical instance of the asymptotic construction. It is ineffective, and none is possible at feasible p.

## 1. Line-by-line check of §5

**Choice of δ.** `δ<min(ε/3, ε−η, 1/8)`. I checked every use:
* `2δ<ε` for the common-cost variant;
* `η+δ<ε<1/2` for both the winding bound and the `o(√p)` short-portion bound;
* `1/2−δ>2δ` (δ<1/6), so that the midpoint count beats the prefix-length pairs. That pair count is `O(p^(8ξ)log²p)≤p^(2δ)`,
  since (14) gives `≪p^(4ξ)log p` letters with `4ξ<δ`. ✓

**Many midpoints N.** The proof of FREEFORM §12 leaves all but `O(αh)` of the h matrices (16) ordinary in the hierarchy
fixed in §1 (two per negative class, h/2 negative classes). Siegel gives `h(−4p)≫_δ p^(1/2−δ)`. ✓
* Distinct matrices are distinct downstairs cells, because `Y⁻¹DX` is Θ-invariant (`γ`: X→γX, Y→DγD⁻¹Y). Conversely, equal
  relative matrices give a Θ-element `X′X⁻¹`. ✓
* *Remark:* Siegel is avoidable. Only `>p^(2δ)` stage-zero ordinary cells are needed, not midpoints. For example the
  §11 strong anchors work after including their witnesses in `J_*`, as FREEFORM §12 permits. This is optional (O1).

**Non-commutation.** Suppose `R_f L_f=L_f R_f` in the free monoid. Then `R_f` is a prefix of `L_f^n R_f=R_f L_f^n` for every n,
hence a prefix of `L_f^∞`. ✓
* *Transfer to g.* Loops at the same downstairs cell satisfy `Y=MXM⁻¹`, also across the χ-sheet change, since the sheet is
  not the matrix sign. So commuting f matrices give commuting g matrices. In the free group these are powers of a common
  element. Both are nonempty positive words in `A⁻¹,B⁻¹`, so the conjugator `t` in `c=t c′ t⁻¹` must be empty (otherwise a
  letter and its inverse would both occur). They are therefore powers of a common positive word, and `R_g` is a prefix of
  `L_g^∞`. ✓
* The two prefix lengths at N then determine `X_pre,Y_pre`, and hence `N=Y_pre⁻¹ M X_pre` with its 1-mod-4 lift. That
  bounds the number of N by the number of pairs: contradiction. ✓
* The reverse transfer (g non-commuting ⇐ f non-commuting) holds by the same conjugacy. ✓
* `N≠M` gives a nonempty path, so neither word is trivial (X=I ⇔ Y=I). ✓

**Blocks.** `Z₀=LLRL`, `Z₁=LRLL`.
* Equality as words reduces, by left and right cancellation of L, to `LR=RL`. ✓
* The lengths are equal. ✓
* `w(XY)=w(X)+w(Y)+[last X≠first Y]`, and both blocks use the joins L|L, L|R, R|L once each. ✓
* Block boundaries are always L|L. Hence every one of the `2^m` concatenations has the same switch count on each tape, and
  the block sequence is read injectively at fixed positions. ✓ (Replayed on random words, §3 below.)
* **Both blocks have the same multiset of sub-loops**, which is the deflation stated at the top.

**Common sheet and Fricke parity.** The note's argument is correct:
* two paths to the same signed lift differ by a trivial-character element;
* χ is invariant under Fricke conjugation on Θ: `WγW⁻¹=[d,−c/p;−pb,a]`, and `(a|p)=(d|p)` since `ad≡1`;
* so W descends to the χ-cover.

A direct proof is simpler and should replace or precede it (F4). Write `X_i` for the f element of `P_iZ` and
`Y_i=D X_i M⁻¹`. THREE §8 gives the f element of `(P_iZ)(P_kZ)*` as `γ_ik=X_iY_kᵀ`. Then

    γ_ik = (X_i X_k⁻¹) · γ_kk,

with `X_iX_k⁻¹∈Θ`, of trivial character exactly when the two ends are on the same sheet, and `χ(γ_kk)=−1` by negativity of
M. So ν is odd for all i,k with no reference to star on the cover.
* *Corollary worth stating:* paths O→M ending on the same sheet with fixed boundary letters have switch counts congruent
  mod 8. The average `(ν_ii+ν_kk)/2` is therefore odd. This is not automatic from switch counts alone, which is why the
  sheet choice matters. The note implicitly needs and has this.
* Z has a fixed sheet effect (three L's and one R in each block, χ multiplicative), so the choice of Z does not change the
  sheet. ✓

**No internal O.** I checked the four steps:
* The cut lies strictly inside a non-exterior A-run on each tape (both pieces start and end with A and contain B; CONTROL
  §1).
* `E₁₁=4rt−p>0` (CONTROL §1, undoubled powers) forces `max(r,t)>√p/2`.
* In `(P_iZ)(P_kZ)*` the only long A-runs are the four exterior ones. P has long first runs A and long second runs B.
  Everything else totals `O(p^δ)+O(p^(η+δ))=o(√p)` letters, and mergers across seams are included in that total.
* The argument uses only the words, so it covers every retiming. ✓

No projected-run protection is needed here, unlike §3.

**No internal E.** I checked the following:
* A leg Λ from an internal E to the final O starts with B on both normalized tapes. This is the colour exchange of the
  SWITCH §2 rules, and it holds even if Λ contains further E visits.
* Λ contains A and is nonempty on each tape (EISEN §13 integrality).
* `ΛΛ*` is an E-return, because star fixes E (`diag(1,p)ᵀ`). σ maps it to an O-return whose first A-powers are Λ's first
  B-powers. So `4β_fβ_g>p`.
* The E cut lies inside a B-run of the full return on each tape (the incoming leg ends B). So some B-run of length
  `>√p/2` sits at the cut on one tape. It can only be the second run of `P_i` or the penultimate run, coming from `P_k`.
* On that tape the prefix is `A^uB^v` with `v≤b`. Projected E needs `dv≡s`, hence `v≥(s+p)/d`, which is beyond (1) by
  `(p/d)(1−1/(4d))≫√p`; on g use `dv≡u`.
* The penultimate case follows by starring the whole return (E is star-fixed). An actual E is projected on both tapes, so
  failure on one tape suffices. ✓
* *Remark:* by the SWITCH portal lemma (projected visits retime to actual ones), "no actual O/E under any retiming" is
  **equivalent** to "no projected O or E on either tape". The note could say so (O3).

**Common-cost variant `(H_iZ)(H_kZ)*`.** All switch counts are equal, and the pair k=i is odd by THREE §8, so all are odd. §3's
protected-run argument is unaffected by `o(√p)` extra short letters. The winding is `≪p^(2δ)+p^(η+δ)≪p^ε`. ✓

**Starts, finishes and symmetry.** The f tape starts `A^u`. It ends `rev(g(P_k))`, which ends `A^t`. The g tape starts `A^s` and
ends `A^v`. The same Z in both halves gives `F=rev G` at i=k. ✓

**Prefix-freeness.** This is automatic twice over: the words have equal lengths for fixed (i,k), and SPLICE §8 holds at any
common winding. The note admits both. Listing it in the Theorem adds nothing (F3).

**"Trivial upper bound" sentence.** The upper bound `p^(4ν+2)` checks: at most 4ν+2 runs, each of length ≤p. The phrase "close
only in a logarithmic sense" is inaccurate. The ratio of the logarithms is `p^(η−ε)/log p→0`, so the bounds are close only at
the double-logarithmic scale as η→ε. Relative to the construction's own winding, `ν≥m/4` and `ν≪m p^δ`, so the count is
`2^(ν p^(−O(δ)))` against `p^(4ν+2)` (F5).

## 2. §§1–3 edits from `4f98cb681` (responses to A R2–R5, B)

* **R2.** The order of choices is now explicit, and α is chosen before the compact. ✓
* **R3.** The sheet versus −M clarification and the reason L is nonempty are present. ✓
* **R4 identities.** I checked these by hand and by script:
  * `(SWS⁻¹)₁₁=W₂₂` ✓;
  * `rev(W)=JWᵀJ` (`JAᵀJ=A`, `JBᵀJ=B`), with lower-left entry unchanged ✓;
  * `(WV)₂₁≡W₂₁V₁₁` when `W₂₂≡0` ✓;
  * the prefix of an upper-triangular-mod-p word is upper triangular iff its complementary suffix is ✓;
  * `(s,p)=1` ✓.
* **R5.** The whole-return star argument is present. ✓
* **Not checked.** The new sentence "undoing the left S … conjugates `B^(−l)` to `A^(−l)`, hence to B in the normalized
  second tape" is CONTROL §4 geometry. I did not verify it (see §0).

## 3. Replay (one process, under 2 GB, under 90 s, scratch from `mktemp -d`, not committed)

`(ulimit -v 2000000; timeout 90 uv run --offline --no-project --with sympy python chk.py)` finished with exit 0 in a few
seconds. It checked:
* **Matrix identities.** `SAS⁻¹=B`, `SBS⁻¹=A`, `(SWS⁻¹)₁₁=W₂₂`, `JAᵀJ=A` and `JBᵀJ=B`.
* **Parity at p = 1009, 3361, 10009.** I built a negative M by THREE §8's recipe: `(−11,6;6,−95)`, `(−11,4;4,−307)` and
  `(−7,6;6,−1435)`. I took 40 random F-words X with `Y=DXM⁻¹` integral, which were checked to lie in Γ(2) with determinant
  one. For all 1600 ordered pairs per prime:
  * `γ_ik=X_iY_kᵀ∈Γ₀(p)`;
  * `χ(γ_ii)=−1`;
  * `χ(γ_ik)=−χ(X_iX_k⁻¹)`;
  * `χ(Wγ⁻¹W⁻¹)=χ(γ)`.

  There were 0 failures. This confirms the sheet and parity logic algebraically. It is not a path-level test: the random
  words are not directed returns.
* **Blocks.** For 3000 random pairs of words (2852 non-commuting): `Z₀=Z₁` iff the pair commutes, the switch counts and
  lengths are equal, and for m=5 all 32 block strings are distinct with equal switch counts. A commuting witness gave
  `Z₀=Z₁`.
* **`4rt>p` on SWITCH §3's actual 3361 returns.** `4·9·94=3384`, `4·13·66=3432`, both greater than 3361.

## 4. Falsifiers and stress points tried

* **Equal switch counts across blocks.** A merger at L|R seams cannot change the count: it depends only on the boundary
  letters. ✓
* **Commuting L, R.** This is excluded by the counting argument, which needs `h≫p^(2δ)`. ✓
* **Sheet drift.** Z has a fixed sheet. ✓
* **Parity at i≠k.** This needs the common incoming lift, which is supplied. ✓
* **Cuts in exterior runs or at seams.** Excluded. ✓
* **Multiple E visits.** Handled by the leg to the final O. ✓
* **The case where only one tape has a long run.** Suffices. ✓
* **The long run is penultimate.** Handled by star. ✓
* **M a portal.** It is not: it is negative and `U,K≪√p`. ✓

No failure found.

## 5. Labels, scope, STATUS gate

* **Label.** PROVED rel. the §0 inputs plus the class-number formula and Siegel is correct, and ineffective. It is internal
  only. Siegel is optional (O1).
* **Scope.** "Repetition elsewhere allowed; no simplicity, minimality, edge-disjointness" is correct but **insufficient**.
  The identical-edge-multiset fact must be stated (F2).
* **STATUS gate.** Would a strong number theorist reading only STATUS be misled, or miss something important, without this
  item? **No.** With the proposed clause "≥`2^(p^η)` first returns avoiding both portals" placed next to "`≫p^(19/23)`
  prefix-free g words", a reader would likely be **misled** into reading the former as a vast improvement. The
  `p^(19/23)` measures label and anchor diversity; the `2^(p^η)` measures reorderings of one fixed multiset.
* **Not a record.** Raw multiplicity at a common winding was never a bottleneck. The note itself says this does not select
  a window and does not improve disjoint middles.
* **Recommendation.**
  * Triage NULL (structural corollary of §§1–3), WAVES line only.
  * STATUS delta: **none**.
  * Optionally, one FRONTIER §6 line: "raw path multiplicity at a fixed odd winding, even avoiding both portals, is free by
    rearranging two non-commuting short loops (`notes/z126/SYNC.md` §5). Multiplicity hypotheses must count labels or
    supports." Whether to also annotate the existing STATUS clause (what `p^(19/23)` counts) is the orchestrator's call.

## 6. Required fixes (by location)

* **F1 (§0, Triage / STATUS delta).** Replace "§5 candidate HEADLINE" with NULL, and the candidate STATUS clause with
  "none", for the reasons in §5 above.
* **F2 (§0 Scope (extension), §5 intro and Theorem).** State explicitly: for fixed (i,k), all `2^m` returns share the same
  downstairs edge multiset (3m copies of L, m copies of R, the fixed arms). They differ only in order and give no new
  turns, labels, anchors or cut/flow classes. Change "strengthens the plain multiplicity statement" to "exceeds the raw
  count, not the label diversity of FREEFORM §11".
* **F3 (§5 Theorem).** Mark prefix-freeness as automatic (equal lengths, SPLICE §8) or drop it from the Theorem.
* **F4 (§5, "Prescribed ends, no portals", parity).** Add the one-line identity `γ_ik=(X_iX_k⁻¹)γ_kk` as the proof. Keep the
  Fricke-cover remark as a secondary argument. Clarify that Fricke interchanges the two diagonal entries, which are
  mutually inverse mod p.
* **F5 (§5, second paragraph).** Replace "close to the trivial upper bound only in a logarithmic sense" with the
  double-logarithmic statement, or with the comparison against the construction's own winding, `2^(ν p^(−O(δ)))` against
  `p^(4ν+2)`.
* **F6 (§0 form).** Merge the two Result/Label/Scope sets into one §0 block, or put the extension after the main block and
  tag it "§5". "the §0 inputs below" currently points forward. Update Review to cite this file, state that the
  `4f98cb681` §§1–3 edits were covered here except the CONTROL §4 sentence, and remove "Review of §5 owed".

## 7. Optional

* **O1.** Avoid Siegel: draw R through any `>p^(2δ)` stage-zero ordinary cells (for example the §11 anchors).
* **O2.** Fix notation clashes:
  * m (blocks) against the hierarchy's m;
  * R (loop) against the Farey R;
  * Z (block string) against EISEN's surface Z;
  * η against EISEN §13's η.
* **O3.** State the equivalence with "no projected O/E on either tape" (SWITCH portal lemma).
* **O4.** Cite CONTROL §1 `E₁₁` for `4rt>p` at both uses.
