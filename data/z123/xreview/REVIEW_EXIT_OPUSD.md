# Hostile cross-lab review — z123 EXIT §10 (Opus, review D)

Reviewed: `notes/z123/EXIT.md` at `c460303a6`. The audit covers **§10 only** and the §0 lines changed in
`cf24bb35c..c460303a6` (the Scope line and the new "Extension" line). §§1–9 were audited separately and are used here only
as interfaces.
Upstream pins, as interfaces only: FREEFORM §§6–11 at `23be3f5bf` (= `f6bac4fde` plus the ordering fix to §8 item 3 and §10:
`R≥2 log K_i+1` before `σ_i`, retention `c_iμ/2`), STRIP at `82ff013d9`, REDUCE at `e30616671` §§7–9, MINWIND §8.1–8.3.
Reviewer: Claude Opus (other lab than the Astra author). No changes were made to the work.

**Verdict: ACCEPT-WITH-FIXES**, as a **CONDITIONAL** result. I found no CLAIMED proof of ES, no major flaw and no
mislabeled scope. §10 is a correct conditional corollary: *if* the FREEFORM round-2 hierarchy argument (6)/(11)–(13) holds
as written, then it transfers to the four-sheet cover `Θ₀`, and EXIT §7's balanced `p^(1/4)` anchors are admissible inputs
to it. The fixes below are about pinning and precision. None changes the statement.

## 1. The deduction, line by line

Write `A` for the anchor count and fix `ε>0`.

1. **Lower bounds** (not conditional). (11) gives `L₀≥2⌈√(p+3)⌉+4r−2≥2√p`, and §3 gives `4t≥2√(p+3)−2`, so
   `t≥√p/2−1/2`. Both hold for every odd O return, respectively every T return, so they apply to the minima under either
   parity option. ✓
2. **Arms.** The §7 Variant uses `u−√p/2∈[p^(1/4),2p^(1/4)]`, `s=⌈p/(4u)⌉`, the f prefix `A^u B^N` and the g prefix
   `B^(−s)`. Then `u+s=f(u)+(1−{p/4u})`, and `f(u)−√p=(u−√p/2)²/u∈[2,8]+o(1)`. Each arm therefore has `√p+O(1)` letters
   (`+N`, fixed) and one switch. The image of the phase f has length `≈6`, so it contains whole translated phase intervals.
   Since `f′≍p^(−1/4)`, there are `≫p^(1/4)` anchors. Replayed numerically (§3 below). ✓
3. **Middle.** FREEFORM §11 needs only `A≫p^a` for some fixed `a>0`. I checked why: the errors in FREEFORM (6) and (13)
   are purely **relative** (`H(Q_{i+1}+P_i)`, `(Q_{i+1}+P_i)/H`, `p^(4ξ)P_i`), plus an `O(1)` common-slit term that
   needs only `A→∞`. Unlike FLOW's `E′=p^(1+ε)/A₀³`, which forced `δ=1/3` in EXIT §8, nothing compares A with a power of
   p. Hence `A≍p^(1/4)` suffices. The residual-distance cuts contain `≥A−k` forward anchors, through unused zero-cost
   attachments, and exclude `≥A−k` backward ones. So (12) applies with `Q_i≥Q₀≫A` (Q_i is monotone in i because the
   constraints relax), and the middle has `O_ξ(p^(4ξ) log p)` actual directed edges, i.e. letters. FREEFORM counts edges,
   not switches, in §11; this is what makes a *length* conclusion possible. ✓
4. **Assembly.** `L≤(u₁+s₁)+(u₂+s₂)+2N+O(p^(4ξ)log p)+O(1)=2√p+O_ε(p^ε)` for `4ξ<ε`. The odd χ sheet gives odd winding.
   The even e sheet gives an even f length, since e mod 2 is the f-letter parity, and then an even g length by §1. So (2)
   applies, and `4t=L−s≤L` gives `t_min≤√p/2+O_ε(p^ε)` with t odd by §6. ✓ The pure-g-run extension argument of §8 is
   not needed for §10, because no exterior-exponent claim is made there. Correct.
5. **Winding corollary.** From (11), `4r≤L₀−2⌈√(p+3)⌉+2≪_ε p^ε` for every odd O length minimizer under either parity. ✓
   "No bounded winding follows" is correct.

**Quantifiers (η/ε).** The order of choices is:

* ε;
* `ξ<ε/4`;
* the strong comparison length l, the finite set `B_l`, N, the irrational β₀, an initial interval `I₀∋β₀`, η (short
  row), R (row cutoff) and the strong comparison compact K₀;
* the FREEFORM hierarchy (`K_i`, `R_i≥2log K_i+1`, `D₁`, `J`, `J′`) and the marked list ℒ;
* the projection of ℒ added to MINWIND condition 2, then shrunken radii, then (re-)fixing the condition-3 threshold, then
  shrinking `I₁⊂I₀`;
* `σ₀,ρ₀`, then the rest of FREEFORM's chain;
* p large.

None of these is circular. K₀ depends on η and R (MINWIND §8.3), not on condition 2. ℒ depends on the K's, not on σ or
on the anchors. Shrinking I only removes anchors, so K₀ still covers them. The `23be3f5bf` ordering fix is compatible: its
`c₀=F(R₀)−F(R₀−1)` depends only on K₀, which is chosen first. All constants depend on ε through ξ and the hierarchy, so
`O_ε` is right. **Ineffective**, which §10 should say (F4).

**Orientation.** Reflection is conjugation by `diag(−1,1)` followed by reversal. It fixes the top-left entry, hence χ,
and negates e, hence keeps its parity. So the backward arm is a directed path that can be lifted to end at the target lift.
The FREEFORM source is the forward list and the sink the backward list, as required. The forward and backward lists need
to be disjoint only in the cover; EXIT's base-disjoint sublists are stronger. ✓

**Marker clearance.**

* The point `Γ(2)DX/√p` is independent of the Θ₀-lift, because `DθD⁻¹∈Γ(2)` for `θ∈Γ(2)∩Γ₀(p)`.
* Unmarked clearance implies marked clearance, since the projection is a local isometry.
* ℒ is a **finite** set: its orbits are finite.
* The limit lattices `ℤ²M_β` form a 1-parameter family over `β∈I`. They are **rational for rational β**, so "neither
  limit is rational" holds only at β₀. The argument is still correct: the distance at β₀ to the finitely many
  bounded-step images of ℒ is positive, and continuity then gives a small I₁.

  The bounded-step images of `ℤ²M_{β₀}` are irrational because they are `SL₂(ℤ)` right translates, and the only rational
  row direction `(1,∓2N)` avoids `B_l` by the choice of N. ✓ The wording needs fixing (F2).

**Four-sheet cover — all modifications.**

* Θ₀ is the kernel of `Θ→{±1}²`, so it is normal in Θ, and the deck group is the Klein group. The image is the full
  Klein group: χ is onto and B has `χ=+1` with e odd. I replayed the character checks (§3).
* Γ(4p) is contained in Θ₀, so §6's Selberg gap covers the FREEFORM §7 per-stage walks. These need only the mean-zero norm
  of the lazy walk on lifted labels. The lattice tests are sheet-blind.
* The circulation μ, its zero divergence, the phase pairing, ports, high arcs, STRIP §§1–5 and REDUCE §§7–9 are all
  local. STRIP explicitly works "in a fixed lift of the cell". I grepped both pins for global sheet, row-line or counting
  inputs and found none. They therefore lift with the same constants, and the total mass is at most 4×O(p).
* FREEFORM bounded multiplicity: at most eight incidences per cell and boundedly many cells per tile. Both are unchanged.
* **Cycle repetition** (FREEFORM §9, hyperbolic case with both off-diagonals 0). The base state and the period words
  repeat exactly, so each period applies the same deck element d. Since `d²=1`, the lifted state recurs after at most two
  periods. The phase permutation is a bijection on finitely many lifted directed edges, so the recurrence closes the phase
  cycle, and the cycle lies inside the block. EXIT's "at most four lifts occur" is correct, but this deduction should be
  written out (F3).
* The parabolic case and block recording use base states (center, port) only. ✓

**α near 1/4.** The displacement `p^(1/4)` is exactly the balance point. A displacement `p^α` with `α<1/4` gives an image
of f of length `o(1)`, so the phase coverage fails. `α>1/4` loses the `O(1)` arm error. At `α=1/4` the image is
`[2,8]+o(1)`, which contains about 5 full phase passes, each with `≍λp^(1/4)` integers. The replay confirms the
`p^(1/4)` scaling. The anchor exponent 1/4 is harmless for FREEFORM, by item 3 above. ✓

## 2. Required fixes (by location)

* **F1 (§0 "Extension" line and §10 heading).** Re-pin FREEFORM to `23be3f5bf` instead of `f6bac4fde`. Optionally note
  that the order "R before `σ₀`" is compatible with §10's anchor clearance, because R depends only on K₀.
* **F2 (§10 "Anchor clearance").**
  * Replace "Neither limit is rational up to scaling…" by: "At β₀ neither limit, nor any bounded right translate of one, is
    rational up to scaling. Since the excluded set is finite, a fixed shrunken I keeps the whole family `ℤ²M_β` (and its
    reflection) away from it, although rational β in I give rational lattices."
  * Add that MINWIND's condition-3 threshold is re-fixed **after** condition 2 is augmented (MINWIND §8.1 requires this
    order), and that the anchors still pass it.
* **F3 (§10 "Four-sheet interface").** Spell out the cycle closure: same period words, hence the same deck element,
  `d²=1`, and injectivity of the phase permutation. Also state that the deck action is well defined because Θ₀ ⊲ Θ.
* **F4 (§10 statement).**
  * Add "ineffective".
  * Add one sentence explaining why `p^(1/4)` anchors suffice: the FREEFORM (6) and (13) errors are relative, with no
    analogue of FLOW's `E′`.
  * Optionally record an explicit consequence: conditional on the FREEFORM hierarchy, this route gives FREEFORM part 1
    (`r≪_ε p^ε`) with explicit anchors and **no pressure input for the anchor supply**. The text already says "independently
    of any pressure estimate for the size of these lists". FREEFORM's multiplicity claim still needs the pressure.
* **F5 (§0 Triage / STATUS delta).** State that §10 is CONDITIONAL and is **not** proposed for STATUS until FREEFORM round 2
  (and its STRIP and REDUCE inputs) pass review. If they do, §10 would replace the `p^(1/6+η)` error in the proposed row by
  `p^ε`, with a CONDITIONAL label until then.

**Triage:** for §10, CONDITIONAL RECORD-candidate (a pointwise length error in the winding relaxation). It needs no STATUS
row now. Its falsifiers would have to come from upstream (FREEFORM (6), (13)), not from the interface.

## 3. Replay (independent; uv, `ulimit -v 2000000`, `timeout 90`, one process, under 5 s)

The script is reproduced below. I ran it from `/tmp`, because only this file is committed. The test used `N=1`,
`β₀=−0.4+√2/1000` and `|β−β₀|<0.02`.

| p | hits | hits/p^(1/4) | u+s−√p | ‖M/√p−M_β‖ |
|---|---|---|---|---|
| 1000000000061 | 19 | .0190 | [3,8] | 4.7e−3 |
| 100000000000097 | 63 | .0199 | [3,8] | 1.5e−3 |
| 10000000000000061 | 193 | .0193 | [3,8] | 4.7e−4 |

* The hit count scales as `p^(1/4)`, and the matrix deviation scales as `p^(−1/4)`.
* The exact identity `B^s D A^u B^N=[p−4us, −2N(p−4us)−2s; 2u, 1−4uN]` holds with determinant p.
* The f labels are distinct, checked as projective bottom rows mod p.
* At `β*=−2N/(1+4N²)`, `M_β(i)=0.2i`, which lies on the imaginary axis.
* On 12,000 products of random Θ elements at p=13, χ and e mod 2 are homomorphisms, and the image of (χ,e) is all of
  `{±1}×ℤ/2`.

```python
# (abridged core) for p≡1(4) prime: for u in [√p/2+p^¼, √p/2+2p^¼]: s=ceil(p/4u); β=(p−4us)/√p;
# count |β−β0|<λ; record u+s−√p; check exact product B^s D A^u B^N; check distinct (2u:(1−4uN)) mod p.
# chi=Legendre(top-left mod p), e=(b+c)/2 mod 2 on random words in A^{±1},B^{±1} with c≡0 (p): check multiplicativity.
```

## 4. Not checked

* FREEFORM §§6–11 internally: the hierarchy (6), the phase-block dynamics, the taper, the volume accounting and the
  flow-distance lemma.
* STRIP §§1–5 and REDUCE §§7–9 internally. I checked only that they are lift-local.
* MINWIND §8 internals, and §6's transfer from Selberg to the Schreier gap.
* EXIT §§1–9.
* Any actual minima at specific p.

No external priority check. The result is ES-relevant only as a relaxation: it is not ES, eventual ES, or a bounded or
unit winding.

## S1 recheck — EXIT §10 at `5a76b0bf0`, FREEFORM through `74733553e`, REDUCE and STRIP on main

**Scope.** I re-read the EXIT diff `c460303a6..5a76b0bf0`, concentrating on §0 and §§6–7,10. I also read the FREEFORM diff
`23be3f5bf..74733553e` for §§6–11, and grepped the STRIP and REDUCE diffs from my previous pins to main for any global,
sheet or count input. I did not redo any upstream proof and ran no new experiments.

**My earlier fixes.**

* F2, F3 and F4 are applied verbatim in §10:
  * F2: rational β is acknowledged, the argument uses continuity at β₀, the condition-3 threshold is re-fixed after
    condition 2 is augmented, and unmarked clearance implies marked clearance.
  * F3: Θ₀ is normal in Θ, the same deck element repeats, its square is the identity, and injectivity closes the cycle.
  * F4: "ineffective" is added, the relative errors are explained with no `E′` analogue, and the "no pressure for list
    size" remark is in.
* F5 is applied: §0 Triage says "§10 is a CONDITIONAL refinement only", and STATUS delta says "No §10 promotion before…".
* F1 is applied, but its target is now stale. §0 and §10 pin `23be3f5bf`, while the audited text is `3b026cbb4` and its
  successor `74733553e`.

**Interface against FREEFORM `74733553e`.** All my interface conditions are met.

* **Order of constants.** FREEFORM §7's new "Order of constants" step 3 does exactly what EXIT's anchor clearance needs.
  It adds the projection of ℒ to condition 2, then re-fixes the condition-3 separation without changing K₀, and **only
  then** fixes `σ₀,ρ₀`. EXIT's extra interval shrinkages happen within that step. They only remove anchors, so the strong
  comparison weight lower bound over the smaller interval is still positive, and `σ₀` follows it.
* **Phase band.** FREEFORM's `R=2 log K_i+1` is never enlarged after `σ_i`, and its STRIP cutoff `J′` is fixed before the
  rational tests. Neither depends on the anchors.
* **Common slits.** The common-slit additive term is now absent ("no additive error, even at a minority of size one").
  This only helps the `p^(1/4)` supply.
* **Path extraction.** §11 now keeps half the paths by Markov. EXIT needs only existence (`k=0`), so this is immaterial.
* **Four-sheet cover.** FREEFORM §9's hyperbolic case still says "at most two signed lifts". EXIT's four-sheet paragraph
  supplies the needed replacement, so nothing new is needed. FREEFORM §12 itself records compatibility with EXIT §10 when
  the hierarchy is run afresh on the four-sheet cover with its own expansion input. That is what EXIT does: the mean-zero
  norm is on the full label set, here `Θ₀\Γ` via §6's Selberg gap.
* **STRIP and REDUCE corrections.** These are explicitly per lifted cell and per actual sheet. Examples: STRIP's "at most
  16 cusp pairs for a general lifted cell", and REDUCE's "an occurrence is still at an actual cell in its actual sheet"
  on the marked quotient. Neither introduces a global count, a connectivity input or a χ-specific input. They therefore
  lift to Θ₀ unchanged.

**Label.** The §10 deduction from the named inputs is complete. Labelling it **PROVED rel. FREEFORM §§6–11 and its STRIP,
REDUCE, UNWIND, MINWIND and EISEN inputs, plus EXIT §§6–7 and §6's congruence gap (Selberg); ineffective** is correct, with
two conditions:

1. **Pins.** Pin FREEFORM at `74733553e` (or the exact audited hash, noting the `74733553e` constant-order change).
   Pin STRIP and REDUCE at their corrected hashes on main, `c7b12967e` and `01f93cf9c` or later, instead of
   `82ff013d9` and `e30616671`.
2. **Timing.** FREEFORM `74733553e` still reads "Label (round 2): **CLAIMED pending audit**". A PROVED-rel label on EXIT §10
   is appropriate **only in the same export commit** in which the orchestrator upgrades FREEFORM §§6–11 to PROVED-rel after
   its dual audits. If FREEFORM stays CLAIMED, §10 must stay CONDITIONAL. Every master-file quote must carry "rel. FREEFORM
   §§6–11 (z123), ineffective, not uniform in ε, not bounded winding, Type II or ES".

**Optional.** In EXIT §10 "Anchor clearance", add "(before `σ₀,ρ₀`, FREEFORM §7 step 3)" after "shrink the fixed interval
again".

**S1 verdict: ACCEPT.** The interface is fully met. The only remaining change is to re-pin, and the PROVED-rel upgrade
should be made together with FREEFORM's own label change.
