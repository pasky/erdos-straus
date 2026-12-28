# Hostile cross-lab review: z123 EXIT, second round (§§6–8) and update (§7 variant, §9)

Reviewer: Opus 5.5 (Claude), independent of the Astra author. Final verdict is on `cf24bb35c`.
Commits reviewed:
* `aabfde090..7c69e0378`: new §§6–8 and the §0 edits (asymptotic least letter length, T-portal bound);
* `7c69e0378..cf24bb35c`: the §7 "Variant for shorter middle bounds" paragraph, the new §9 (thin-interval arithmetic
  exclusion of exterior turn labels at almost all primes), and the §0 label, scope and triage edits.

These two diffs touch only `notes/z123/EXIT.md`; no scripts or data were added. I took §§1–5 as stated (earlier reports)
and checked only how §§6–9 use them. Inputs I took as stated and did not re-prove: FLOW §§2–8, MINWIND §§8.1–8.3, EISEN
§§5–6,10–12 and SWITCH §§1–2,5. A separate pressure specialist is auditing the original §§6–8, so I covered those sections
at the interface level and replayed their key steps.

## Verdict

**ACCEPT-WITH-FIXES** for `cf24bb35c`. There is no CLAIMED proof of ES and I found no major flaw. All the fixes below are
about form, scope or clarity, and none changes a theorem.

Suggested triage:
* **§§6–8:** a PROVED-rel. theorem about a *new* quantity in the winding relaxation (the least total letter length). It
  does not improve any listed bound, so "RECORD" overstates it. I suggest one clause in the STATUS §1B odd-winding row,
  or a FRONTIER entry, rather than a new STATUS row. The value of §§6–8 is mainly as the input to the §9 barrier.
* **§9:** BARRIER-SCOPED, as proposed. It applies to descent proofs that minimise total letters and keep an exterior turn.
* **§§3–5:** NULL, as before.

## 1. What I checked, and how

### §6 lower bounds (11), and the T bound

* **Slope bounds.** I re-derived the product `4us₀>p` from `HX=YH`. The product of the two slopes is exactly p. Each
  slope lies in `(2·first exponent − 1, 2·first exponent]` by the doubled negative continued fractions. Since
  `p≡1 (4)`, this gives `4us₀≥p+3`.
* **Interior runs.** I checked the count `4r−2` of interior runs against EISEN (6): the f tape has `2n+1` runs, the g
  tape has `2n′+1`, and `ν=(n+n′)/2`.
* **Replay (exact integer arithmetic).** I enumerated every f word of length ≤18 that is positive and starts and ends
  with A, at p = 13, 17, 29, 37, 41. I kept those whose conjugate `DXD⁻¹` is a g word that is negative and starts and
  ends with B⁻¹. Free reduction used the Dirichlet domain at i; realizability follows from EISEN §10. This gave
  1110/1454/536/544/488 O returns. On every one I checked:
  * `(−1)^r=χ`;
  * `4us₀>p` and `4wv>p` at both ends;
  * `(2u−1)(2s₀−1)<p`, the inequality used for the g-run extension in §8;
  * (11).
* **Rotation replay.** For the 378/818/346/368/330 returns with even tape length I rotated to `R⁻¹XR, R⁻¹YR`. I checked
  that these are ≡ I (mod 2), are one-signed in opposite letter sets, and satisfy (2) exactly (`4t = L₀ − s`).

### §6 cover, characters and parity

* **e mod 2.** It equals half the off-diagonal sum, mod 2. I checked this on A and B; it is additive mod 4 and
  insensitive to sign. Hence `Θ₀ ⊇ Γ(4p)`. I also checked:
  * the conjugate `DΘ₀D⁻¹ ⊇ Γ(4p)`;
  * `e(DγD⁻¹)≡e(γ)` mod 2.

  So the g-side label walks (FLOW "exchange projections") have the same congruence gap. The note does not say this; see
  fix F1.
* **Characters.** χ and e are independent via B. Selberg 3/16 for `Γ(4p)` then gives a uniform combinatorial gap on
  `Θ₀\Γ` for the fixed generators A and B. This is standard property τ; checked by reading.
* **The odd-T claim.** "χ of the rotated deck = χ(X)" is right: conjugating by `R` and `U₀` preserves the eigenvalue
  mod p, and the sign ±1 does not matter at `p≡1 (4)`. My replay gives an independent check that does not use EISEN (5)
  at the T base point:
  * on every even-tape return above, `t≡r` (mod 2);
  * equivalently `L₀≡0` (mod 8);
  * this includes p≡5 (8) (13, 29, 37), which supports the "Prime classes" paragraph.

  By (2), `t=L₀/4−r`, so the oddness claim is equivalent to `L₀≡0 (8)`. That identity is worth one line in the note
  (fix F2).

### §7 matrix, phase and lattice

* **The matrix.** I re-multiplied `B^s D A^u B^N` and the formulas for M, `M_β` and `M_β(i)` all match. At
  `β=−2N/(1+4N²)` the point `i/(1+4N²)` is interior to Q, because the whole open imaginary axis lies in Q.
* **The limit lattice.** Its only rational direction is `(1,−2N)`, and the argument for this is correct.
* **Order of constants.** I checked the order in which the constants are chosen: l, then N (so that `(1,±2N)∉B_l` with
  the enlargement), then β₀, then the first interval, then η, the compact sets and R, then ρ, then ε, then the shrunken
  interval. It is consistent with MINWIND's order. Rows of bounded length at rational β near β₀ have `m≠0` once the
  interval is small, so no vertical row appears.
* **Phase identity.** `β=−(4u/√p)(1−{f(u)})` and `f(u)−√p=(u−√p/2)²/u` both check.
* **Numeric replay.** At `p=10¹²+61` and `p=10¹⁴+97`, with N=1:
  * the number of usable u (`|β−β₀|<.02`) is about `0.018–0.020·p^(1/3)`, stable in p;
  * `max|u+s−√p|` is 764 and 1691, which is about `7.6p^(1/6)` and agrees with the bound `8p^(1/6)`;
  * the exact integer entries of M match the display;
  * `M(i)∈Q` on every u tested.
* **Distinct labels.** The forward and backward labels collide only if `u+u′≡0 (p)`, which cannot happen.

### §7 variant (`cf24bb35c`)

* **Checks.** With displacement `h∈[p^(1/4),2p^(1/4)]` the image of f is `√p+[2,8]+o(1)`, and `f′≍p^(−1/4)`.
* **Replay.** At both primes there are about `0.019·p^(1/4)` usable u, with `max|u+s−√p|=8`.

The arithmetic is correct. The heading is misleading, though (fix F4). With FLOW as it stands, a supply of `p^(1/4)`
anchors gives a middle of `p^(3/16+η)`, which is worse. The note's exponent 1/6 is exactly the balance point of the ends
(`p^(2δ−1/2)`) against the middle (`p^((1−δ)/4)`), at `δ=1/3`.

### §8 FLOW interface (by reading)

* **Parameters.** With `δ=1/3`: `T₀=p^(1/6+ε)<p^(.2)`, `E′/T₀=c⁻³p^(1/3−3ε)`, and `V≪p^((b+2)ε)TB=p^(1/6+67ε)B` with
  `b=64`. I found no other use of `δ>9/11` in FLOW §§2–8. In FLOW §7 that hypothesis is used only to compare with 2/33.
* **Distance argument.** Using the anchors themselves as sources makes every ball `{dist≤j}` substantial, so no
  `C log p` allowance is needed. A closed reachable set would contradict `Q≥B/4>0`; this argument is correct and avoids
  any assumption of strong connectivity.
* **Step count.** The count `V_j−V_{j−1}≥Q_j` and the dyadic band count both check.
* **g-run extension.** The extension is `s′<p/(4u−2)+1/2=s+O(1)`; the replay above confirms `(2u−1)(2s′−1)<p`.
* **Four-lift changes.** The changes listed (crossings, cusp pairs, labels per row line ≤4) are plausible and enter only
  through constants. I did not re-audit each FLOW count on the fourfold cover; that belongs to the specialist.

### §9 line by line (`cf24bb35c`)

**(12a).** From `u+s≥√(p+3)` at both ends and total length `≤2√p+p^(1/5)` we get `|u−s|≪p^(7/20)`, which is below
`δU=X^(5/14)`. Correct.

**§9.1, exclusion of r.** I re-derived every step:
* `4r(ts−u)=te−σ`;
* `e≥(4−o(1))u`;
* `rs/p≤1/(4−1/r−1/s)`, so `ts≤(4/3+o(1))u`;
* `a≥(8/3)u`;
* `d≤a/(4u)+1/3=o(a)`;
* `a|tb−σd`, obtained from `a|te−σ` by multiplying by d with `ed=a+b`, which forces `tb=σd`, `σ=1`;
* `te−1=a/b≤r`, against `te−1≥4r−2`.

The conclusion is deterministic at every large p, and it correctly covers all four Type II exterior exponents
(kb, ka, ma, mb), since each has the form `p=4xy−e` with `e=(a+b)/d`. Numerically, at 40 primes `p≡1 (4)` above 10⁶ I
tested all 11080 window u with `|u−√p/2|≤p^0.357`. The centered inverse r was a Type II exterior exponent **0** times.

**§9.1, counting u.** `O(δU²)` pairs times `X^o(1)` divisors gives `O(X^(6/7+o(1)))`. Correct.

**§9.2, reduction to (13) and (14).**
* A private gap that contains our label must be `{u,r}` with `σ=1`. Both directions are fine.
* (13) follows from SWITCH §2: take `k=(u,r₁)`, use `av=bs₁`, and `e|k(a+b)` with `(e,k)=1`.
* (14) follows from (12a), together with `b≡−a (e)`.

**§9.2, case split.** The split is complete: `b≤UD`, `b≥a/D` and `UD<b<a/D`. I rechecked the exponent bookkeeping in
each case:
* `O(U²D)`;
* `O(UX^(.2)/D+δU²X^(.1)log X)`;
* squarefull tail `O(U²D⁻⁴X^(−.02)log X)`;
* boxes: derivative `≪D⁻⁵e/U`, m-range `X^(−.015)e`.

**§9.2, Weil step and totals.**
* The Weil step (15) is standard: completion, CRT, Weil at the primes of `e₁` with pole orders 1 or 2 below q, the
  trivial bound on `e₂`, and the gcd factor at primes where both frequencies vanish.
* Main term `UX^(−.015)` (plus `U/e`, negligible because `e>X^(.1)`).
* Error `UX^(−.009+o(1))`.
* Total `X^(.994+o(1))`, which is below `XD=X^(.999)`.

So the claimed exception bound holds, and the "Implication" paragraph (density one in every fixed AP) follows.

**Scale caveat (not a falsifier).** At `X≈10⁶`, *every* tested prime had some u in the (12a) window that is a Type II
exterior exponent or a private Type I gap coordinate. §9 is purely asymptotic: its saving is `X^(−1/1000)`. Any finite
test must use the actual minimisers' u, not the whole window.

## 2. Required fixes, by location

* **F1 (§6 "Cover and signs").** Add one sentence saying the g-projection labels use `DΘ₀D⁻¹`, which also contains
  `Γ(4p)`, and that `e(DγD⁻¹)≡e(γ)` (mod 2). The FLOW g walks and the "four lifts" counts need this.
* **F2 (§6, last paragraph).** Note that by (2), `t=L₀/4−r`. So "T winding odd" is equivalent to `L₀≡0 (mod 8)` for odd
  even-tape O returns, and in fact `t≡r` for every even-tape return. This gives an elementary cross-check alongside the
  EISEN (5)-at-T argument; this review replayed it at 5 primes, both classes mod 8.
* **F3 (§0 Triage and STATUS delta).** Replace "RECORD proposed" by "new theorem in the relaxation (no listed bound
  improved)". Make the STATUS line conditional on the specialist's review of §8's FLOW lifting. Add that §9 is the reason
  it matters.
* **F4 (§7 variant).** Rename it, e.g. "Variant with O(1) end cost". State that with FLOW as is, `δ=1/4` gives only
  `p^(3/16+η)`, that it is not used in (10), and that 1/6 is the balance of `2δ−1/2` against `(1−δ)/4`.
* **F5 (§9, notation).** Several symbols collide with earlier sections:
  * D: `diag(p,1)` / `X^(−1/1000)`;
  * δ: the FLOW anchor exponent / `X^(−1/7)`;
  * U: √X / the §2 diagonal / the SWITCH core;
  * r: winding / centered inverse;
  * e: f exponent sum / Type I e / Type II e;
  * b: FLOW's b=64 / divisor.

  Rename them locally, e.g. `𝔇`, `δ₉`, `U₉`, `r̃`.
* **F6 (§9 theorem header and Label).** Cite SWITCH §5 for the claim that the g-tape exterior turn labels are
  represented by the normalised exterior exponents `s₀,v`. Its proof uses this convention, which is not in SWITCH §§1–2.
* **F7 (§9.2, "drop all bounds on v").** Say explicitly where the polynomial ranges come from:
  * `b≤UD` bounds e;
  * `mc≈u` and `e|4ka²m+1` bound e;
  * `ec≪U/D`.

  Also say that this relaxation only enlarges the counted set.
* **F8 (§9 scope).** Add the scale caveat: the saving is `X^(−1/1000)`, and at any computable size the window version
  is vacuous.

## 3. Not checked

* FLOW §§3–8 internals on the fourfold cover, constant by constant. I checked only the parameter substitutions, the
  exponent arithmetic and the cut/distance logic.
* The Selberg-to-Schreier gap transfer: standard, checked by reading only.
* MINWIND §8.1–8.3 internals beyond the choice order of the constants.
* The geometry of §1's rotation of the slit graph (earlier round); I replayed only its algebraic consequences.
* SWITCH label conventions on the g tape (F6).
* No Lean, and no external priority check.
* The replay scripts were scratch files (in `/tmp`) and are not committed. They used `uv`, `ulimit -v ≤2 GB` and runs
  under 90 s; they are described above in enough detail to re-run.
