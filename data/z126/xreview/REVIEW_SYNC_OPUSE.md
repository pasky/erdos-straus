# Hostile review E of z126 SYNC at `bd3e7ac86` (Opus 5.5, cross-lab review of Astra work)

**Object:** `git show bd3e7ac86:notes/z126/SYNC.md`. The focus is the new §5 (diff `4f98cb681..bd3e7ac86`) and its §0 extension block. I also re-read §§1–3 as applied. The dependencies are CONTROL §§4–5 (`notes/z126/CONTROL.md` at `bd3e7ac86`, identical to `fbb2b057f`) and FREEFORM §§11–12 incl. (14) (`notes/z123/FREEFORM.md`). I also used THREE §8, SWITCH §§1–2, EISEN (5) and SPLICE §8. The scripts and data in `0e4154644..bd3e7ac86` were outside the SYNC chain; I only re-ran `scripts/z126_control.py`.

**Verdict: ACCEPT-WITH-FIXES.**
* **What holds.** The mathematics of §5 is correct relative to its stated inputs. I found no counterexample and no gap that a short edit cannot close.
* **No CLAIMED proof.** No claimed proof or disproof of ES, and nothing that needed escalating.
* **Fixes.** The required fixes are mainly about **triage and form**:
  * the "candidate HEADLINE" label is too strong;
  * the proposed STATUS clause would stack a second multiplicity clause instead of replacing the old one;
  * the bare multiplicity part is a routine corollary of FREEFORM (14) that the note does not acknowledge.
* **Parity.** One substantive step, the parity at mixed ends `i≠k`, is correct but justified roundabout. I give a two-line replacement.

**Triage:** RECORD-minor at most. Concretely, *replace* the stale `≫p^(19/23)` multiplicity clause of the STATUS odd-winding row. Do not add a clause, and this is not HEADLINE. §§1–3 stay NULL (structural supply). No ES relevance: the note itself says that multiplicity does not select a window.

## 1. What §5 claims and how

* **Claim.** Take `0<η<ε<1/2`, a large prime `p≡1 (4)` and any ends `i=(u,s)`, `k=(v,t)` in the small-window pool I. Then there are at least `2^(p^η)` directed O-returns with these ends at one odd winding `ν≪p^ε` (ν depends on i,k). They have no internal O **or** E visit under any retiming, and they all pass through one negative Fricke midpoint M. When `i=k` the returns can be taken symmetric. As a variant, if E visits are allowed, the winding can be taken common to all i,k.
* **Mechanism.**
  1. Count the ordinary negative midpoints, using Duke and Siegel.
  2. Find a loop R at M whose words do not commute with those of L.
  3. Use the equal-switch blocks `Z₀=LLRL` and `Z₁=LRLL`, and take `m=⌈p^η⌉` free choices among them.
  4. Form the returns `(P_iZ)(P_kZ)*`.
  5. Exclude O by run lengths. Exclude E by a leg/star/colour argument together with the run bound (1).

## 2. Line-by-line audit of §5

**(a) Count of ordinary midpoints. Correct.**
* FREEFORM §12 counts exactly h matrices (two per negative class, half of the classes negative). For fixed α, its Duke argument keeps all but `O(α)h` of them as **ordinary cells of the chosen hierarchy**: they are clear of sandwiches and of the marked balls.
* SYNC §1 already fixes that hierarchy jointly with the CONTROL §4 arms, so every retained N is a legitimate endpoint for (14) from and to M.
* Siegel gives `h(−4p)≫_δ p^(1/2−δ)`. The class-number formula is only the usual bridge from `L(1,χ)`.
* The pigeonhole needs `p^(1/2−δ)≫p^(2δ)`, i.e. `δ<1/6`. This is implied by `δ<1/8`.

**(b) R is nonempty on both tapes. Correct, but the reason should be spelled out.**
* `N≠M` forces at least one letter on the path `M→N`.
* For a loop at M with f word x and original g word y, the relative matrix gives `y^(−1)Mx=±M`, so `y=±MxM^(−1)`. If one tape is empty, so is the other.
* The note says "by the conjugacy relation of §1", which is right but compressed.

**(c) Non-commutation by counting. Correct.**
* If `f(R)` commutes with `f(L)` in the free monoid, both are powers of one primitive word. Then `f(R)`, and hence the f word of its `M→N` prefix, is a prefix of `f(L)^∞`.
* Conjugation by M transfers commutation to the g words, inside the free group `⟨A,B⟩`, into which the free monoid embeds.
* So the `M→N` connector would be determined by its two lengths, each `≪p^(4ξ)log p`. Then `N=y^(−1)Mx` would be determined as well. Distinct midpoints are distinct cells.
* This leaves `O(p^(2δ))` possibilities for `≫p^(1/2−δ)` cells, a contradiction.
* Conversely, non-commuting f words give non-commuting matrices, so the g words do not commute either. Correct.

**(d) Blocks. Correct.**
* On each tape: `llrl=lrll` ⇔ (cancel the left l) `lrl=rll` ⇔ (cancel the right l) `lr=rl`. So the two blocks have distinct words on each tape.
* The lengths are equal.
* The internal joins `L|L, L|R, R|L` occur once each in both blocks.
* L and R are nonempty with fixed end letters, so each tape's switch count does not depend on the block string.
* m blocks cost `O(p^(η+δ))` letters. Since `δ<ε−η`, this is `o(p^ε)` switches and `o(√p)` letters.

**(e) Same sheet, fixed switch count, distinct and prefix-free words. Correct.**
* Every `P_i` ends on one chosen lift of M, by choosing the target lift in (14) before L.
* Z changes the sheet by the same amount for every block string, since both blocks contain 3 L and 1 R.
* `w((P_iZ)(P_kZ)*)` is fixed for given i,k, independently of Z.
* On the f tape, Z occupies fixed positions, so distinct choices give distinct words of equal length. These are prefix-free trivially; SPLICE §8 is not needed. The same holds on g.

**(f) Odd parity at `i≠k`. Correct; the justification can be simplified (Fix 2).**
* **Switch counting alone does not decide it.** It gives `w_ik=(w_ii+w_kk)/2`, hence `ν_ik=(ν_ii+ν_kk)/2`, which is odd iff `ν_ii≡ν_kk (mod 4)`. That is not automatic, so a sheet argument really is needed.
* **The note's justification is valid.** It argues that star preserves triviality of the character. That is true, because χ is a quadratic character of a diagonal residue and Fricke interchanges and inverts the diagonal residues.
* **A direct justification is shorter.** Write `X_i, Y_i` for the f and original g words of `P_iZ`. Then:
  * `DX_i=Y_iM` and `DX_k=Y_kM` (up to sign), since both end at the relative matrix M;
  * `γ_ik=X_iY_kᵀ`, as in THREE §8 ("`γ=XYᵀ` by the reversed words"). The f word of the star path does not depend on what precedes it;
  * hence `γ_ikγ_kk^(−1)=X_iX_k^(−1)=±D^(−1)Y_iY_k^(−1)D`. This lies in `Γ(2)∩Γ₀(p)`, because it is integral with upper-right entry `≡0 mod p`.
* **Conclusion.** χ is multiplicative there, so `χ(γ_ik)=χ(X_iX_k^(−1))χ(γ_kk)`. By EISEN (5), `ν_ik≡ν_kk (mod 2)` iff `P_iZ` and `P_kZ` end on the same χ-sheet, which they do by construction. THREE §8 gives `ν_kk` odd. No statement about star and the cover is needed.

**(g) No internal O. Correct.**
* Unlike §3, §5 has no σ-copies. On the return, the f tape is `A^u B^(b_i) [short] B^(c_k) A^t` and the g tape is `A^s B^(c_i) [short] B^(b_k) A^v`.
* All non-exterior A material totals `O(p^(η+δ))=o(√p)`, using `η+δ<ε<1/2`.
* An internal O split needs a merged internal A-run of length `>√p/2`, from `4rt>p` at the second return's `(1,1)` cut. No such run exists.
* The argument works on words, so it covers every retiming and every formal split.

**(h) No internal E. Correct, and this is the genuinely new ingredient.**
* **Shape of the leg.** By the SWITCH §2 portal rules, the leg ℓ from E to O starts with B on both normalized tapes and contains A. `ℓℓ*` is then an E-return, since star fixes both O and E (`diag(1,p)` is transpose-fixed).
* **Colour exchange.** σ maps `ℓℓ*` to an O-return whose first runs are `A^r, A^t`. I checked that `SBS^(−1)=A`. CONTROL §1 positivity of `E₁₁` then gives `4rt>p`.
* **Location of the cut.** The E cut lies inside a merged B-run on each tape: legs `O→E` end in B and legs `E→O` start in B. Hence on at least one tape the B-run containing the cut has length `>√p/2`. That run is one of the four protected second runs.
* **Exclusion on that run.** The one-tape projected E test (lower-right entry `≡0`) after `A^uB^w` requires `dw≡s (mod p)`. Since `(s,d)=1` and `d≥3`, this forces `w≥(s+p)/d`. This exceeds bound (1) by `≥(11/12)p/d≫√p`. The reversed runs reduce to forward runs by starring the whole return.
* **Hypotheses check.** I verified that the hypotheses used (`(s,d)=(s,p)=1`, `p∤d`, `d≥3`) hold for every element of I.

**(i) Common-cost variant `(H_iZ)(H_kZ)*`. Correct.**
* The switch count is constant over all i,k, so the oddness at `k=i` transfers to every pair directly. This needs no sheet argument.
* Z adds only short A material. The protected σ-copy runs of §3 are unchanged, and Z begins and ends with L, which contains both letters, so they cannot merge past it.

**(j) Size remark.** "At most `4ν+2` runs, each `≤p`": this is consistent with the no-wrap rule of SWITCH §1. The phrase "close only in a logarithmic sense" is accurate but cryptic. The upper bound is `exp(O(p^ε log p))` against the lower bound `exp(p^η log 2)`.

## 3. §§1–3 and the dependencies as applied (hostile re-read)

* **FREEFORM §12 midpoint step.** SYNC needs the *intermediate* conclusion: M and `σM` are ordinary cells in the shared hierarchy, not merely `r_M≤p^ε`. The proof of §12 does supply this. Points to note:
  * the order of constants in SYNC §1 is consistent with both FREEFORM §12 and CONTROL §4: α, then B, then a joint `J_*`, then θ, then ℒ, then the neighbourhood removal and `r₀`, then `T₀`/`c`, then `p₀`;
  * the "fewer than a third exceptional" intersection is valid;
  * `σM` is in fact the *other* matrix `Sx` of the same class (FREEFORM §12, "two per class"). The intersection argument does not need this.
* **CONTROL §4 arm.** I re-derived the numbers SYNC needs.
  * **Endpoint.** For `f=−a−T/(h+i₀t)`: `Re f=−a−Th/(h²+t²)`, so `2k=a+T/h+O(1)`, and `Im f≍L`. Also `g=b+h+i₀t=2l−ω+i₀t`.
  * **Lattice rows.** I re-derived the row formula `V₂=(a−2k)V₁−v√T` from `xy−dz=p`. A bounded row with `V₁→0` forces `w+v(2l−ω)=O(1/√T)` with `v=o(√T)`, which bad approximation of ω excludes. So the no-vertical-row clearance holds as stated.
  * **Run bound (1).** With `a=2s/d`, `b=2u/d` and `h>2`: `b_run≤s/d+p/(4d²)+O(p^δ)` and `c_run≤u/d+O(p^δ)`. The merger term is the (14) letter count.
  * **Prescription.** With prescription `(2u),(2s)`, CONTROL §1 gives `E₁₁=4us−p=d`, `x=2s`, `y=2u`, `z=1`, so `xy−dz=p`.
  * **Letter conversion.** The original g run `B^(−l)` becomes `A^(−l)` after S, which is a normalized B run (`JAJ=B^(−1)`).
  * **Not re-proved.** The g-side uniform clearance via bad approximation, and the compactness and limit argument.
* **CONTROL §5.** Only the setup is used: d, x, y, z as above, and the A-run argument for no internal O. The `231961` example replays (§4).

## 4. Independent replays

One process, under 1 GB, under 90 s. Scratch: `/tmp/rsync_opuse.okFeL8/replay.py`.

1. **Leg inequality (new §5 ingredient), finite test in σ-form.**
   * **What was tested.** The claim that every directed leg `O→E` with first powers `r` (on f) and `t` (on normalized g) has `4rt>p`. This is the σ-image of the note's `E→O` claim.
   * **Method.** Enumerate f words W (starting A, ending B, positive) with `p | W₂₂`. Set `V=±J D W D′⁻¹ J` and decompose it in the Sanov basis by a reduction algorithm. That algorithm was self-tested on 2,000 random words. Keep W only when V is a positive word starting A and ending B.
   * **Coverage.** `p=13, 17, 29, 37` with ≤4 runs and powers up to 13/17/20/16. `p=41, 101` with 2 runs and all powers up to p. `p=113` with 4 runs and powers ≤10. `p=61` with 6 runs and powers ≤5.
   * **Result.** 868 directed legs, **0 violations**. The minimum of `4rt/p` is `(p+3)/p` in every case, so the bound is attained with the least admissible offset 3.
2. **The `p=231961`, `e=27` example.** p is prime and `≡1 (4)`. The divisors of `X=57997` are `{1,59,983,57997}`, with residues `{1,5,11}` mod 27, and `p≡4 (27)`. No ordered pair passes `u+w≡0` or `u+pw≡0` mod 27.
3. **`scripts/z126_control.py` as documented** (`ulimit -v 680000`, `timeout 12`): exit 0 and `ok`.
4. **Hand checks.** These items were checked by hand and not numerically:
   * the free-monoid lemma behind (d);
   * the identities `SBS^(−1)=A` and `JAJ=B^(−1)`;
   * `A^uB^w=[1,−2w;2u,1−4uw]`;
   * the parity identity in 2(f).

   The projected-E arithmetic was replayed at scale by review B, so I did not repeat it.

## 5. Repository priority and redundancy of the no-portal claim

* **Search.** I ran `git grep` for "both portals", "no internal (O|E)", "projected E", "first return" and "exponentially many" across `notes/`.
* **Earlier no-internal-portal results.** These are explicit low-degree donors:
  * COST §§4–5: degree-two donors at `p≡9 (16)`, "No internal portal";
  * SWITCH §2: the portal lemma, with at most one projected E at the minimum;
  * SYNC §§1–3: no internal O only.
* **Finding.** I found no earlier statement of many returns avoiding *both* portals at prescribed ends. For the repository, the specific no-portal claim of §5 is new, as a combination.
* **Redundancy (should be acknowledged).** The **bare** multiplicity, without prescribed ends and without the portal condition, follows from FREEFORM §§11–12 by the same block trick, with no Duke, Siegel or CONTROL input. The construction:
  1. Take a forward strong anchor X. There are `≫p^(a)` distinct anchor cells, all usable in (14) by FREEFORM §12. This is far more than `p^(2δ)`.
  2. Get a loop R at X that does not commute with another loop, by the counting argument of 2(c).
  3. Insert `Z∈{Z₀,Z₁}^m` at X.
  4. Exit via (14) to a backward anchor whose lift leads to `O₋`.

  This gives `≥2^(p^η)` prefix-free words at one common odd winding `≪p^ε`.
* **Consequence for STATUS.** The STATUS clause "`≫p^(19/23)` prefix-free g words at one common such odd winding" has been superseded since (14) landed. SYNC §5 should not present the multiplicity itself as the advance. The advance is:
  * prescribed small-window ends;
  * one common Fricke midpoint (with symmetry for matched ends);
  * **no internal O or E.**
* **External priority.** None claimed. Not checked, as instructed.

## 6. Required fixes, by location

1. **§0 Triage and STATUS delta (form, blocking for promotion).**
   * Replace "§5 candidate HEADLINE" by "RECORD-minor (replaces the multiplicity clause of the odd-winding row)".
   * Per AGENTS §3 ("replace the superseded row; never add a second…"), the STATUS delta must **replace** the existing `≫p^(19/23)` clause, not add one. Suggested text: "`for large p and 0<η<ε, ≥2^(p^η)` prefix-free words at one common odd winding `≪p^ε`, even at prescribed small-window ends with no internal O or E visit (`notes/z126/SYNC.md` §5, rel. CONTROL §4 and FREEFORM §12 incl. Duke/Siegel; ineffective)".
   * Keep "ineffective" and the CONTROL §4 dependency in the clause.
2. **§5 "Prescribed ends, no portals", parity sentence.** Replace the star/Fricke character sentence by the identity in 2(f): `γ_ikγ_kk^(−1)=X_iX_k^(−1)=±D^(−1)Y_iY_k^(−1)D∈Γ₀(p)`, so `χ(γ_ik)=χ(X_iX_k^(−1))χ(γ_kk)`. Also state that switch counting alone gives only `ν_ik=(ν_ii+ν_kk)/2`.
3. **§5 opening paragraph (redundancy).** Add one sentence:
   * the bare `2^(p^η)` multiplicity at a common odd winding already follows from FREEFORM (14) and §11 anchors by the same blocks, without Duke or Siegel;
   * the content of §5 is the prescribed ends, the common midpoint and the absence of portals.

   Optionally note that Siegel is only used to have more than `p^(2δ)` ordinary cells, and that the anchors would serve equally.
4. **§0 Result (extension).** Write "`≥2^(p^η)`" instead of "exponentially many". It is stretched-exponential, not exponential in p.
5. **§5 "Two short loops".** Spell out 2(b): `N≠M` gives at least one letter, then `y=±MxM^(−1)` gives both tapes. Spell out "in that hierarchy": the N are retained ordinary cells of the *same* hierarchy, so (14) applies at both ends.
6. **§0 Review line.** Record this review and keep "no new audit of FREEFORM (14), Duke, CONTROL §4 edits after `f6bf5b9ce`".
7. **Optional.** State the equivalent stronger form given by the SWITCH §2 portal lemma: the §5 returns have **no internal projected O or E on either tape**. The proof already shows this.

## 7. Coverage and what was not checked

* **Checked:**
  * SYNC §5 line by line, and the §0 extension;
  * the §§1–3 order of choices, the midpoint step and the use of CONTROL §4/(1) as applied;
  * the arm endpoint and row-lattice algebra of CONTROL §4;
  * the CONTROL §5 prescription data.

  Replays are in §4.
* **Read only, not re-proved:**
  * FREEFORM (14) and its hierarchy, and the Duke step;
  * the g-side bad-approximation clearance and the compactness limit in CONTROL §4;
  * EISEN (5) and §13 (σ is an automorphism);
  * SWITCH §2 portal-geometry details;
  * THREE §8 (`γ=XYᵀ`, negative diagonals).
* **Not checked:**
  * CONTROL §§2–3 and §§6–7;
  * the scripts `z126_skew.py`, `z126_ties.py` and the other z126 notes in the diff (MIX, SKEW, TIES, WILD3);
  * any finite realization of a §5 family. No effective constants exist, so none is possible at small p;
  * the CONTROL edits after `f6bf5b9ce` (only skimmed);
  * external priority.
