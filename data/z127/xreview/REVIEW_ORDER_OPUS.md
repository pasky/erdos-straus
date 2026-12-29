# Hostile cross-model review: z127 ORDER §§0–1 (early checkpoint)

Reviewer: Opus 5.5 (Claude), side agent z127-rorder. Target: `notes/z127/ORDER.md` at `15512fde2` (62 lines; the diff
`446540a69..15512fde2` contains only this note, with no scripts or data). Author lane: Astra (GPT). Scope of this review:
§0 and §1 in full. Later extensions are not in this commit and are not reviewed.

**Verdict: ACCEPT-WITH-FIXES.** I checked the theorem line by line and found it correct. All fixes concern labels, scope,
terminology and glosses that are missing in the proof. None changes the theorem. I found no CLAIMED proof of ES and no
major flaw. Triage NULL (structural) and STATUS delta none are both appropriate.

## 1. What §1 claims, and what depends on what

* **(T1), any cost.** On one positive return (F,G) with `HF=GH`, two letter cuts (arbitrary prefix lengths, i.e. formal,
  not necessarily physical) with the same exact chart `N=g⁻¹Hf` are coordinatewise ordered. **No minimality, sheet, χ,
  primality or `p≡1 (4)` is used.** The inputs are only `K(F)=p k(G)`, `K(G)=p k(F)` (the matrix equation), TILT §1
  positivity of the complete-run rectangle (the ratio argument, not the SWITCH `p∤d` clause), the TILT rotation dictionary,
  and elementary continuant algebra.
* **(T2), at the unrestricted least odd winding r.** On each minimum return, two distinct cuts with the same chart lie on
  opposite sheets. "Sign" here means **sheet**, with agreement iff `χ(f₁f₂⁻¹)=+1`; it does not mean the ±N matrix sign.
  T2 depends on T1, which removes incomparable pairs. It also depends on CURL §1, both for the strict angle on formal
  charts and well defined across formal grid squares and for period = 2πν, on SPLICE (1)/EISEN (5) for parity, and on
  **unrestricted** minimality. The deleted output can be any based return, so T2 fails for symmetric, centered or
  otherwise restricted minima. F4 states this correctly.

## 2. Line-by-line check of the proof

**Charts and sign.** For `f,g∈⟨A,B⟩` (diagonals ≡1 mod 4, off-diagonals even), `(g⁻¹Hf)₁₂=αF₂₂+βpF₁₂≡1 (4)`. So N and −N
are never both charts, and projective equality implies exact equality. ✓ (Replay: no ±N pair among 5.5·10⁷ cuts.)

**Recombination.** Let the cuts be `(i,j),(k,l)` with `i<k`, `j>l`, write `F=f_iXF′`, `G=g_lYG′`, and let N be the chart at
the meet. The corners have charts `NX` and `Y⁻¹N`, so (1) holds. Exchanging continuations gives `(f_iXXF′, g_lG′)` and
`(f_iF′, g_lYYG′)`. Both satisfy `HF=GH`. Neither output has an empty tape: an empty tape forces the other to be the
identity, which is impossible for a nonempty positive word. By SPLICE §1 normalization each output is mixed and runs
from A to A. ✓

**`K(F)=pk(G)`.** `HF=GH` gives `F₂₁=pG₁₂` and `G₂₁=pF₁₂`, which is the claim. ✓

**Duplication.** A pure block lengthens one run. A mixed block `X₁X₂` inserts the list `X₂X₁` at an internal gap, and
alternation is preserved because the endpoint letters match. For the interior continuant k, an internal gap of the full
list is an internal gap or an end gap of the interior list, or it extends an omitted exterior run. In every case k does
not decrease. ✓ (2·10⁵ random trials, 0 violations.)

**Insertion gain.** `K(x,2,y)−K(x,y)=(K(x)−K(x⁻))(K(y)−K(⁻y))=K(x)K(y)(1−u)(1−v)`. ✓ The ratios stay below 1 for
digits ≥2. With real endpoints greater than 1 the same holds: `r_j=1/(c_j−r_{j−1})<1` inductively. ✓

**Deletion converse.**
* With a missing flank, or flanks of different letters, re-inserting X only inserts digits or raises old ones, so K strictly
  decreases on deletion. ✓
* With flanks of the same letter, write `L=a−u`, `R=b−v` (both >1). The deleted word gives `L+R` and the original gives
  `K(L+e,S,R+h)`.
* `K(L+2,2,R)−(L+R)=2(L+1)(R−1)` ✓. `K(L,4,R)−(L+R)=4LR−2(L+R)>0` ✓. Hence `e=h=0` and every digit of S equals 2, so S
  has odd length (it starts and ends opposite the flanking letter). ✓
* Replay: 141,835 admissible deletions, 739 nondecreasing, all of the stated shape.

**Applying the converse.** Output 1 gives `K(g_lG′)=pk(F₁)≥pk(F)=K(G)`, so deleting Y does not decrease K. The other output
handles X. Hence both blocks are odd alternating unit blocks with flanks present on both sides, and all three cuts are
complete-run cuts. ✓

**Gloss owed (fix R3).** Flanks on both sides force `i,l≥1` and `k≤n`, `j≤m`. So the meet and both corners lie inside
TILT's positive rectangle, and `x=E_{i−1,l}>0` and `z>0` (`E_{0,l}=K(b₁..b_l)>0`). At the base the value would be `x=0`,
so "since x>0" needs this sentence.

**Rotations.** `S⁻¹BS=A` and `S⁻¹AS=B`, so the conjugated blocks start with A.
* The alternating product of length l is `(−1)^((l−1)/2)[l,l−1;l+1,l]`. Checked for l≤15. ✓
* Trace gives equal lengths and identical signs. ✓
* `Sᵛ E N S^(1−u)≃[y,z;d,x]` is TILT's convention. Since `S⁻¹ES⁻¹=E`, the conclusion `S⁻ᵛNSᵘ≃[−x,d;−z,y]` holds for both
  values of v. I checked this by hand, and the replay found 0 mismatches over 642,832 complete-run cuts with `i,j≥1` at
  p=13 and 29.
* Intertwining gives `(l−1)z=(l+1)d` (entries 11 and 22) and `(l−1)x=(l−1)y` (entry 12), with `y=x` from entry 21. Then
  `d>0` forces `l>1`. ✓ (An exhaustive small grid search found no other solution.)
* `x²=p+dz>d²(l+1)/(l−1)>d²(l+1)²/l²`. ✓
* l digits equal to 2 give `d_t=d+t(d−x)` by the continuant recurrence, so `E_{k,l}=(l+1)d−lx<0`. This contradicts
  positivity at the complete-run corner `(k,l)`, which lies inside the rectangle by R3. ✓

**T2.** For ordered distinct cuts the segment's angle increment equals the winding difference, `2π(r−r′)`, between the
return and its deleted version. The deleted version is either empty or an actual based return, so CURL periods apply.
This is consistent because each letter step's increment depends only on chart and letter. The increment is strictly
positive (CURL's cross product is algebraic for any det ±p chart). The parity is χ by SPLICE (1), via
`F_del F⁻¹=f₁f₂⁻¹∈Θ`. If the sheets agree, `r′` is odd and `0<r′<r`, or the deleted version is empty and `r` is even;
both are impossible. This also covers the base/end pair: same chart H, opposite sheets because `χ(F)=−1`. ✓

**Edge cases tested.**
* **Terminal runs.** A block touching the end of a tape loses a flank, so K strictly decreases and the case is excluded.
* **Base.** A meet at (0,0) is excluded by the flanks, and (0,0)/(end,end) are ordered.
* **Cuts inside runs.** All letter cuts were tested, and the proof forces complete-run cuts.
* **Ambiguous lift.** ±N is settled mod 4. The sheet is extra data that T1 does not need, and only T2 uses it.

## 3. Independent replay (EVIDENCE; my own Python, exact integers)

The scripts used a fresh `mktemp -d`, `ulimit -v 2000000`, one process, and every run under 90 s.

**Enumeration.** I enumerated returns by taking F's run lists, with the last A run solved mod p from `F₂₁≡0`, setting
`G=[F₂₂,F₂₁/p;pF₁₂,F₁₁]`, and decoding G by its negative continued fraction into an A-to-A word with even digits (verified
by re-multiplying). As a positive control, the Opus C p=13 return from TIES §9 is found.

| p (F runs ≤, F sum ≤) | returns |
|---|---|
| 5 (7,12), 13 (7,30), 17 (5,40) | 4,664 |
| 29 (5,60), 37 (5,74), 41 (5,70), 53…101 (3, 2p) | 20,512 |
| composites 9, 21, 25, 45, 4545 (partial: skips non-unit P₂₂) | 2,900 |

These returns have windings 1 to 50 and give about 5.5·10⁷ letter cuts in total.

**Results.**
* **No incomparable equal-chart pair** in any return. There are more than 2.9·10⁵ ordered repeated-chart pairs in the first block alone.
* **No ±N pair.**
* **No repeated chart other than base/end on any winding-1 return** (114 such returns).
* All 12,883 ordered exchanges replayed as actual returns.
* T1 also holds in the sample at odd squares and composites, as the proof predicts.

**Not checked.**
* There is no χ implementation, so T2's sheet statement was not replayed at r≥3.
* T2 has **no nontrivial numerical test at all**. At r=1 it is automatic: a repeated pair has circuit winding w=1 and the
  deleted part is empty, so the pair is base/end. No prime with unrestricted odd minimum ≥3 is known.
* The enumeration is bounded, not complete.
* I did not re-audit EISEN, CURL, SPLICE (1) or TILT positivity beyond the numerical positivity check above. Priority was
  checked only by an in-repo grep: CORRIDOR, LOAN and TIES treat donors, physical cuts or symmetry images, and nothing
  found covers formal identity self-meetings.

## 4. Comparison with TIES §§9–10 and DIAMOND §7

* TIES §9 orders **image** meetings (ρ, star) at **physical** cuts. Its τ and star arguments need the physical entry bound
  `|b|,|c|<p`, and the p=13 Opus C return shows τ images at incomparable formal cuts. ORDER is the **identity** image only,
  and for it physicality is unnecessary. The note's sentence "there is no overlap or retiming condition here" is true but
  invites over-reading. The note should say explicitly that the formal extension does not transfer to τ (TIES §9's p=13
  example) and that ρ and star remain physical-only.
* DIAMOND §7 explicitly includes "two shifted cuts on one return" at a same-sheet meeting of minimizers. ORDER T2, with
  CURL for the ordered case, shows that this sub-case is **empty** at the minimum. This is not an error in DIAMOND, which
  just becomes vacuous there. A consistency remark in ORDER is enough, and no erratum is owed.

## 5. Required fixes

* **R1. §0 Label.** Add CURL §1 (strict formal angle, grid-square consistency, periods) and SPLICE (1) (parity) as inputs,
  for T2 only. Say that T1 uses only TILT §1 positivity and rotation, and the algebra.
* **R2. Terminology (§0 Result, Theorem).** Replace "signed charts" and "signs agree" by "sheet". Define the sheet of a
  single cut, for example as its lift in the χ double cover starting at O, so that it is not confused with the ±N sign
  that the same paragraph settles mod 4.
* **R3. Proof, "since x>0".** Add that both flanks present gives `i,l≥1` and `k≤n`, `j≤m`, so the meet and both corners
  are in TILT's positive rectangle. Note that x=0 at the base.
* **R4. Proof, "Both are positive returns".** Add one clause: neither output tape is empty, and the outputs are mixed A-to-A
  by SPLICE §1, which is exactly the hypothesis of the deletion calculation.
* **R5. Scope and screens F1/F3.** Say that T1 is modulus-free: it holds at odd squares and composites, including 4545,
  and was replayed at 9, 25 and 4545. Rewrite the F3 sentence ("would not exclude 4545's odd three without a formal one"),
  which is unparseable. Say that only T2 uses primality, via χ.
* **R6. Scope.** At r=1 T2 is automatic. Its content is only for an unrestricted odd minimum ≥3, which is equivalent to no
  winding-1 return, and no such prime is known or tested.
* **R7. Comparison.** Add the identity-only caveat of §4 (τ fails formally at p=13) and the DIAMOND §7 vacuity remark.
* **R8. Optional clarity.** In the insertion calculation, define u and v as `K(ℓ⁻⁻)/K(ℓ⁻)` and similarly on the right. Also
  define the real-endpoint continuant `K(L+e,S,R+h)` after dividing out `K(ℓ⁻)K(r⁻)`. The title advertises "least corner
  product" and "order of the arms", which §1 does not contain; either mark these as later sections or retitle.

**Triage.** NULL (structural), STATUS delta none: agreed. T1 is a clean, cost-free structural lemma for future descent
arguments. It does not force a second return, a winding-one return, Type I or ES. At most it earns a FRONTIER §3 mention
alongside TIES §9 once later sections use it. It is not a BARRIER.
