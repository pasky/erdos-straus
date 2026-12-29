# REVIEW_STAR_OPUS — independent hostile review of z132 STAR at `a667c1ed1`

Reviewer: Claude Opus (cross-lab; the author was Astra). Scope: `git show a667c1ed1:notes/z132/STAR.md`. The diff
`471e59584..a667c1ed1` touches only this note: no scripts or data were added. Inputs were read at `471e59584`:
`notes/z131/{THREE,INTERSECT,SIDESTEP,REACH}.md`. I also consulted Hughes v1 (`.../campaign-z131/h.txt`) at
Lemma 35 and (8.8)–(8.9).

**Verdict: ACCEPT-WITH-FIXES (minor; form and exposition).** I found no mathematical flaw in the new deductions at the
level of rigour of their z131 sources. There is no CLAIMED proof of ES, and the note makes none. The triage NULL / STATUS
delta none is correct.

## 1. What STAR claims (restated)

A deterministic selector is fixed in advance. It reads g, the M-lists of c and `F_g(c)`, and the pilot sets
`{r∈M₀: r|n_j}` for **all** `j∈𝒮`, where `M₀=M∩[L^{10⁹},exp(L^.28)]`. At each label it keeps at least a fraction
`L^−.035` of the pilot-compatible subset indices e. Under the THREE inputs, THREE's three-arrow conclusion then still
holds with a **kept** e at the final label. With "keep all" this recovers THREE. The proof has three parts:
* §2: INTERSECT (9) with `A₀≈4L^.68` marks per prime on `M₀` (and `A₁=exp(w^.90)` on `M₁`);
* §3: the bilinear interface, which puts both selector decisions in `α_{m″}(C,W)`;
* §4: Chebyshev with the pointwise model bound (2) `D_s ≥ L^{−.035−o(1)} D_s^*`. This spends exactly the `.07`
  allowance that SIDESTEP (SM)/(1) had reserved but SIDESTEP §7 did not use (§7 gives `L^−100` per pair).

## 2. Line-by-line checks

### §2 — the INTERSECT §§6–10 adaptation (priority)

* **§7 star bounds.** The filter family (`exp(o(R_*))` filters, with large primes replaced by a reduction at one
  prime) and the vertex deletions do not depend on the marks. ✔
* **§8, upper zeros.** For `r|Q₁` a hit is `b(C+ν)=aν`, which gives A ratio filters per prime and `O(L)` primes, so the
  cost is `O(LA·L^{−10⁸})`. ✔
* **§8, fixed-`l_r` tests.** These stay nontrivial for any mark `C≠0`: the j-coefficient is C when `v′≡0`. So the
  fixed-digit degree is `≤(2A+1)L^{−10⁸}`. ✔
* **§8, local mean comparison.** I replayed it exactly (§3e below). Shear law versus the independent law, with A marks
  and a shared W, gives TV `≤3(A²/r²+[coinc]·A/r+1/r²)`. This has the shape STAR asserts: `O(A²/r²)` off at most `A²`
  ratio classes, `O(A/r)` on them.
* **Row/column sum.** It is `≲L·A₀²L^{−10⁹}+A₀³·2w·L^{−10⁸}=L^{2.04−10⁸+o(1)}`. ✔
* **W-conditional law.** The variation is `O(A/r²)` per prime. Against the raw mass `xYL⁴` this is negligible. ✔
* **Trace order and degree budgets.** `R_*=⌈exp(w^.86)⌉` (INTERSECT §1, SIDESTEP §5). Then
  `B₀=10⁹R_*wA₀=L^{.68+o(1)}` and `B₁=L^{o(1)}`, so `B₀+B₁≤L^.69` eventually. ✔
* **(11).** The first bound becomes `LwA+(B₀+B₁)δ` and the second `(B₀+B₁)δ`, with `δ=O(A L^{−10⁸})`. The compressed
  norm is `≈(L^{1.68}·L^{.69}·L^{.68−10⁸})^{1/2}`. ✔
* **Two-group truncation.** The error `Z₀+Z₁+Z₀Z₁` holds. Erasing group-0 observations leaves `N₁` unchanged, so
  `sup|E₁f|≤Z₁` survives inside `E₀`.
* **Tail bound.** The path probability sum is `2R_*(2A+1)·2w≤12R_*wA`. With `B_i=10⁹R_*wA_i` the exponent of
  `4(9/1000)^{B}e^{48000R_*wA}` is `≈−4.7·10⁹R_*wA≤−10⁷R_*w` (§3b). ✔
* **§10 cost.** The cost is `O(B₀L^.28+B₁L/exp(w^.98))=O(L^{.96+o(1)})=o(L)` against the integral-shear window `x^.2`
  (`log x≈.05L`). ✔ The cut at `exp(L^.28)` is forced by `.68+.28<1`, so the choice is natural. The claim that §10 needs
  only an elementary CRT average of `l≤x^.2`, with no new large modulus in Hughes Lemma 35 (error
  `AB S² min(A,B)^{−1/100}`), is correct. In §7, Lemma 35 sees only the mark-independent filters.

### §3 — the interface

* The class `t≡su/j−u` is exactly `r|4cj−1` (replayed, 0 mismatches in 20,000 cases). It avoids `0` and `−ν=s−u` for
  `j≠s,u` (since `r>S`). Distinct j give distinct classes.
* There is no overlap with the c-class (`−u`). There is none with the F-roots either, by the `1+64pgj²` exclusion
  (`j≤S≤L`).
* The class count `≤|𝒮|+3≤A₀`.
* The s-pilots are a function of `m″` (k is Z-rough and `Z>exp(L^.28)`). The u-pilots are `W∩M₀`; the other labels'
  pilots are in C. So both keep-decisions are bounded functions of `(m″,C,W)`, and (9) allows arbitrary F with that
  dependence. ✔
* The mean term is handled correctly. At fixed `(W,C)` the coefficient is product-form, so Jensen plus SIDESTEP (4)
  applies. Without Jensen, `E_C[α_mξ_a]` would not be product-form. The γ caveat is right.

### §4 — paying for the adaptive choice

* **Pilot cut.** The cut at `⌈L^.70⌉` beats the hit mass `O(wL^.68)`, and `(3eμ/T)^T` is tiny.
* **Transfer log cost.** It is `L^.98+w^{1.5}log Z=o(L)`. ✔
* **(2).** Incompatible e vanish in both the starred and unstarred versions. A compatible e has remaining (late, band,
  upper) probability `2^{−.72w+o(w)}`, uniform in e by the GRH halving. So keeping a fraction `L^−.035` gives (2)
  pointwise. ✔
* **Chebyshev chain.** It is correct: (4) gives `∑I_s a_*`, starred (3) gives `∑D^*`, then (2), then (3) twice at
  threshold `SaL^{−.035}`. The result is `πL^{.07}/(Sa)`.
* **Saving.** I replayed the minimisation over `v∈[.2,100]`: the minimum `.416853` is at `v=.5`. It equals THREE's
  value and is `>.405`. ✔
* **Diagonal.** `|E_s|≪w²A_s^*`, and the cost per s is `π(a+a²)`. ✔
* **Off-diagonal covariance.** It is `O(1/S)D_s^*D_u^*` given the conditioning data. Both selectors are functions of
  that data. ✔

### §5 — the moment-model obstruction

It is correct. Distinct nonzero forms over `F₂` are pairwise independent unbiased bits. All of them vanish at `y=0`,
which has probability `2^{−⌈log₂(T+1)⌉}≥1/(2(T+1))`. I replayed it exhaustively for `T<40`. The scope ("moment model
only") is appropriate.

## 3. Replays (`/tmp` mktemp scratch, uv, `ulimit -v 1e6`, <90 s, one process)

* (a) The saving minimum is `0.4168528` at `v=0.5`.
* (b) The tail exponent check holds for `A∈{1,10,10³}`.
* (c) The §5 construction: pairwise independence, unbiasedness and the all-wrong bound hold for every `T<40`.
* (d) The label-class identity and the avoidance of `0,−ν` hold (20,000 random cases).
* (e) Exact rational TV of shear versus independent observation law for `r∈{101,211}`, `A∈{1,3,8}`, random
  ν, marks and ρ: the ratio to `A²/r²+[coinc]A/r+1/r²` is at most `2.99`.

## 4. What was not checked

* I did not reprove Hughes internals, SIDESTEP (4) (major arcs, GRH), or the INTERSECT §7 moment bound itself.
* I did not check the z131 inputs beyond the interfaces used.
* There was no asymptotic-scale numerics; the result is vacuous anyway.
* I did not re-derive SIDESTEP §2 (2) at the split pilot/late counts beyond order of magnitude (Poisson heuristics).
* I did not check the MESH/MANY/COVER/CHARGE chain, beyond confirming that STAR leaves it unchanged.

## 5. Required fixes, by location

1. **§0 Label.** "CONDITIONAL on … the adaptations in §§2–4 below" makes the result conditional on its own proof. Write
   instead: CONDITIONAL on THREE §0 inputs, with §§2–4 new proposed adaptations (unreviewed before this review). Update
   `Review:` to cite this file.
2. **§1 / §3 notation.** THREE writes `(bs,c)→(cj,z)`. STAR writes `(bu,c)→(cs,z)` and then reuses u as the second
   label in §3. Rename one of them, or add an explicit warning.
3. **§2 (A₁ on M₁).** It is unused: §3 adds marks only on `M₀`, and `M₁` keeps at most 3. Either set `A₁=3`, or label
   the `exp(w^.90)` statement as an unused aside, to avoid extra claim surface.
4. **§2 (local comparison).** State the two counts: at most A coincidences per ratio class, and at most `A²` classes
   per prime, each a filter of the §7 family. Without them the `O(A/r)` charge looks unexplained.
5. **§4 (transfer cost).** Add the small-prime (`≤S`, `e^{O(S)}`) and squared moduli to the log-cost list. This is
   harmless.
6. **§4 (2).** Say explicitly that "uniformly" includes conditioning on the c,F registers: late hits avoid the
   register primes at cost `O(w L^{−10⁹})`. Also say that the exact counts `m₀`, `⌊w⌋−m₀` cost only `poly(w)`.

**Triage:** NULL, WAVES line only. §5 could at most merge into a FRONTIER §6 line on pairwise/moment tails. It is not a
new BARRIER-BROAD.
