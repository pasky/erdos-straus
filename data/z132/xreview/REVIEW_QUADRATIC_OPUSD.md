# Hostile cross-lab review D — z132 QUADRATIC at `0943ee971` (full note, focus on new §§3–6)

Reviewer: Claude Opus (side agent z132-rquadraticd), reviewing Astra-authored work. Object: `git show 0943ee971:notes/z132/QUADRATIC.md`
(186 lines). `git diff 040e3d049..0943ee971` touches only this note. It adds §§3–6, about 96 lines; there are no scripts or data.
Context I read in full: `git show cc2067698:notes/z132/SMOOTH.md` (§§1–8). I also read the MESH launch definitions at `471e59584`
(lines 30–66) and the two earlier Opus reviews of §§0–2 at `040e3d049` (`REVIEW_QUADRATIC_OPUS`, `…_OPUSB`, on other branches).
I did not re-audit §2, which those two reviews checked line by line. I only re-checked how §§3–6 use it.

## Verdict

**ACCEPT-WITH-FIXES** as a CONDITIONAL reduction. Everything is conditional on (A), (B), the SMOOTH §§2–4 and §7 inputs, z131 INTERSECT (9),
SIDESTEP (4) and GRH.
* I found **no mathematical error** in the deduction (A),(B) ⇒ (3),(5),(6),(7) ⇒ the SMOOTH (2) induction ⇒ the conditional theorem
  SMOOTH (1). This holds at careful-sketch level, the same level as SMOOTH.
* Every exponent comparison I checked closes, most with a lot of room.
* The fixes below concern scope wording, labels, one statement that is never used downstream, and notation.
* **No CLAIMED proof of ES**, and no major flaw. **Triage NULL agreed. STATUS delta: none agreed.**
* (Q) ⇒ (A) and (Q) ⇒ (B) both hold. So (A),(B) are at most as strong as (Q) and are plausibly weaker. Nothing here proves either of
  them in its open range. §0 says so.

## 1. Line-by-line checks of the new material

### §1, the targets (A) and (B), and "(Q) ⇒ (A),(B)"
* The ω(s)≤w^.7 deletion removes `≤2^{−w^.7}∑τ(s) ≪ S log S·2^{−w^.7} = o(S/log S)` values of s, because `log S∼λw`. It is non-vacuous
  (`max ω(s)∼λw/log w ≫ w^.7`), and SMOOTH §4 is monotone under deletion. ✓
* **Size of M(·).** `M(PU) = p^{.05−o(1)}`, because P, U, K and E are all `p^{o(1)}`. So neither (A) nor (B) is forced false by
  integrality. I tested this explicitly: if `M(PU)` could drop below 1, then (A) with `H(P)≍M(P)` would be self-contradictory. It cannot. ✓
* **(Q) ⇒ (A).** Sum (Q) over the `ρ(EW)` classes. The main terms of `H(PU)` and `Λ(U)H(P)` cancel exactly, and the error is
  `M(PU)L^{−999}`. This is far inside `exp(−w^.99)`. ✓
* **Overlap of U with K.** (A) as stated allows U to share medium primes with K. §4 needs exactly this: the indicator primes of `Z_ε`
  can coincide with the extra q-primes of (3). (Q) allows `(M,K)>1`, so the implication still holds. ✓ (fix F3 asks for this to be
  said)

### §3, the positive q-mark majorant (3)
* **Pointwise majorant.** `∏_{(a,r)}(1+(z_v−1)1_{hit})` equals `∏z_v^{(hits)}`, which is ≥ 0.
  * On the event "all l arguments have profile t" it equals `∏z_v^{l hw t_v}`, since `z_v=1` where `t_v<1`.
  * Terms with more chosen pairs than actual hits vanish on that event. The event has `≤100lw` hits because t is retained.
  * Hence truncating to ≤100lw pairs removes nothing on the event and keeps nonnegativity off it. ✓
* **Weighted coefficient sum.** For a term with chosen primes `r_1…r_m`, `K=k₀∏r_i` and `φ(K)=φ(k₀)∏(r_i−1)`. So
  `∑coef·#classes/φ(K)` is exactly `E_unit-digits[truncated product]/φ(k₀)`. ✓
* **Resultant.** I replayed the resultant symbolically (§3 below). It is
  `[(P₁−P₂)²+64pf(P₁s₂−P₂s₁)²]·[(P₁−P₂)²+64pf(P₁s₂+P₂s₁)²]`.
  * This vanishes iff `P₁=P₂` and `s₁=s₂`, which confirms the "real parts, then imaginary parts" argument.
  * Its log size is `O(L)`. ✓
* **Exceptional primes.** The cost is `≤ n³(L/w)·exp(O(w^.1 log w))·L^{−10⁹}`, which is negligible. ✓
* **Generic primes.** The cost is `log E ≤ l∑_v(z_v−1)(hw+err_v)`.
  * `(z_v−1)≤100/h` and `∑|err_v|=O(w^.4)` give `O(lw^.5)`. ✓
  * After division the result is `−lwI(t)+l∑_{t_v<1}hw𝒟(t_v)`. The second term is `O(l/(h²w))` by `t_v≥1−1/(hw)`. ✓
* **The invariant `t_v≥1−1/(hw)`.**
  * At launch it holds by MESH: `j=⌊hw⌋`, `W>0⇒t_i≥a≥1−1/(hw)` (MESH lines 34, 64). ✓
  * Later it holds by the mandatory P (`u_v≥a≥1`). ✓

### §4, regular outputs and (5)
* **(4).** I checked the series `𝒟(2+d)=I₀+d log2+d²/4+…` symbolically. With `a−1=δ_i+O(1/(hw))`, `η=w^{−.02}=o(δ_i)` (because
  `δ_i≥w^{−.0075}`) and the regular L¹ slack `O(δ_i/log w)`, it gives `I₀+.693δ_i−o(δ_i) ≥ I₀+.55δ_i`. ✓
* **Nonregular ⇒ large `Z_ε`.** Take `ε_v=sgn(Y_v−m_v)`. The block-mass errors (GRH, `O(w^.4)`) are `≪ T=wδ_i/(2(log w)²) ≥ w^{.99}/…`. ✓
* **Model moment.** The bound `(C₁kw)^k` for k≤w checks out. Numerically, `max_k (EZ^{2k})^{1/k}/(kw)` is between 0.5 and 1.07 for
  Bernoulli sums with total mass w, w∈{20,60,150}. ✓
* **Transfer by (A).**
  * Per prime of multiplicity d, `(1_r−λ)^d=1_r[(1−λ)^d−(−λ)^d]+(−λ)^d`. The weight is `≤λ+λ^d ≤ 2^{d+1}λ`.
  * Partitions contribute `(2k)^{2k}`, and `∑λ=O(w)`. Total: `exp(O(k log w))`.
  * The number of distinct primes is `≤2k≤2w^.99`, because `β<α_i<.99`. ✓
* **Markov.** `T²/(kw) = w^{α_i−β}/(4(log w)^4)`, which I re-derived. This gives `exp(−Ω(k log w))`.
  * The discrepancy term needs `exp(−w^{.99}+O(k log w))`, which works because `k log w=o(w^{.99})`.
  * The `2^N` sign vectors are negligible. ✓
* **Assembly of (5).** It uses `H(P)≪M(P)` (§2, which needs `(K,P)=1` and holds for one tag), (3) with l=1,
  `∑_s1/φ(4Ds)≪w^{O(1)}/D` and SMOOTH (17).
  * The comparison needs `k log w ≫ w^{.98}`. This holds since `β≥(.98+3·.985)/4>.98`. ✓
  * `σ_i=o(k)` holds since `β>(α_{i−1}+α_i)/2`. ✓

### §5, crowded landings: (6) and (7)
* **Tag weight.** For regular c and tags at (c,q), `a≤y_v≤u_v`, and `I(u)≥max(.3,I(y))`. This follows from `𝒟′=log≥0` on `[1,∞)` and
  `I(u)≥I₀>.3`. The weight then depends only on the tags. ✓
* **Applying (B).** (B) is applied per q-mark term. Where (B)'s hypotheses fail, the two easy ranges apply. Those were checked in the
  earlier reviews and need no `(K,R)=1`. Here `(K,R)` can be >1 for several tags, and that is harmless. ✓
* **Multiplier lemma.** It rests on `∑_{s≤S}(s,H)/s ≤ τ(H)(1+log S)` and on its restriction to `ω(e)≤w^.7`. I brute-forced both:
  300 and 200 random (H,S,m), with 0 violations.
  * The count of admissible divisors is `exp(O(w^.7 log w))`, since `ω(H)≤nw^.7` and the exponents are `O(w)`.
  * `k₀/φ(k₀)≪log(nw)`. ✓
* **(7) via SMOOTH §3 before Markov.** At union profile y, `∑_{tuples}Λ(R)` is at most SMOOTH's list-weighted matrix count with `u:=y`.
  That count has nonzero columns (a subset), uses 2/r weights and drops the no-other-hit constraint. ✓
  * **Changed centres.** Prescribed log-difference centres are translations, so the pivot interval lengths are unchanged. ✓
  * **Prescribed residue ratios.** Prescribed ratios give a fibre of the homomorphism Ψ, which is a coset of ker Ψ. The fraction is
    therefore `1/|im Ψ| ≤ φ(D)^{−k}`, as in SMOOTH's image bound (that bound was checked in REVIEW_SMOOTH_OPUSB/D). ✓
  * **Bands.** `n^n` partitions per band times `O(1)^n`, over `K₀=w^{.3}` bands, gives `exp(O(w^{.4}log w))`. ✓
* **Absorbing the max.** The max in SMOOTH's bound is absorbed as follows. `e^{−.3nw}≤D^{−n}` since `log D=o(w)`. For the other term,
  `e^{nw(Δ−I(y))}≤1` with `Δ≤I(y)`, which uses the identity `H_a−1=𝒟(z)−𝒟(a)−𝒟(z−a)` (verified symbolically) and `𝒟≥0`. ✓
* **(6) bookkeeping.** I re-added the pieces: `w^{1.05}+O(w)+O(nw^{.7}log w)+O(nw^{.6}) ≤ O(nw^{.96})` with n=⌈w^{.1}⌉. The surplus
  `D^{−1}` and `1/L` are dropped. ✓
* **Robustness, a point in the note's favour.** (6) and (7) could lose `D^{±1}` or `exp(O(w))` without harm. Hölder takes the
  (n−1)-th root, so those cost only `exp(O(w^{.9}))`, which is inside the `O(w^{α_i})` slack. The precise `D^{−n}` matters less than the
  text suggests.

### §6, induction
* **Available tuples.** SMOOTH (7)–(8) plus pigeonholing the `2^{d_{i−1}}` keys gives the stated count. The (5) deletion costs
  `e^{−Ω(k log w)}`, which is ≪ `e^{−O(σ_i)}`. A regular profile costs `exp(O(w^{.1}log w))`. ✓
* **Sparse case (K<2n).** Here we need `w(I′−I)≥log D`. This follows from `I′≥I₀+.55δ_i`, `I≤I₀+O(δ_{i−1})`, `δ_{i−1}=o(δ_i)` and
  `log D=o(wδ_i)`. ✓
* **Crowded case.** `K^n≤2^n(K)_n` for `K≥2n` (brute-forced for n<40, 0 violations). I verified the Hölder algebra symbolically:
  `log|supp| = log(X/E) − (n/(n−1))(wI′+B_i+…)`, and both `D^n` cancel exactly.
  * The excess `wI′/(n−1)=O(w^{.9})` is ≤ `O(w^{α_i})` for i≥2. ✓
* **The rest.** `I′≤I₀+O(δ_i)` holds, the quota holds in every block, and the locks are those of SMOOTH §7 / CHARGE §3 unchanged.
  The final count `XL^{−I₀−o(1)}` is preserved. ✓

### Unconditional subranges (§2), as used here
* The easy ranges of (B) are PROVED (CRT, BT). They are exactly the two trivial bounds, `min(Lφ(K), 1+ERQ/X)`. I agree with the
  earlier review that the K-range is nearly vacuous once `k₀≈S^n` with distinct s.
* **The single-tag base `H(P)≪M(P)` (BT only) is the one §2 output that §§3–6 use.** It is used in §4 for U=1 only.
* The GRH asymptotic (2) with U>1 is **never used**. It is in fact **vacuous on medium primes**, because `U≤exp(σ_i/4)<L^{10⁹}≤` every
  medium prime. So U can contain only small non-medium primes. The note concedes the related point ("the first extra medium prime is
  already above exp(σ_i/4)"), but §0 advertises the U-extension (F2).

## 2. Challenges I tried that did not break it
* **(A) vacuously false by integrality?** No (§1 above).
* **Correlation between tags in (3).** Could hits of distinct tags at one r correlate through a common root? Only at resultant primes.
  The resultant is explicitly nonzero.
* **(B) at degenerate tag tuples.** If all tags share P (`R=P`), then `RQ/X≈S` puts the tuple in the easy range. If all share s, then
  K is small and again the easy range applies. The open range of (B) is the typical crowded configuration, and §0/Assessment say it is
  open.
* **Heuristic check of (7).** I ran an independent entropy count with union profile y:
  `exp(w(1−I(y))+nw∑hH_a(y)−nwI(y))`, with `nw∑hH_a−nwI = nw(1−η)−nB_i−nw∑h𝒟(y−a)`.
  * Without the size constraint this is ≈`(Le^{−B_i})^n`.
  * The size constraint saves `≈L^{−1+η}` per pivot row, leaving `exp(O(w)+nw^{.98}−nB_i)`. This is ≪1 per row because
    `B_i≍w^{α_i}≫w^{.98}`.
  * So the order is consistent with (7). Note that the margin per row is only `B_i` versus `ηw`. That is the same margin that
    SMOOTH's prefix Δ accounts for, so it is not an error, but it is worth saying (F6).

## 3. Replay (independent, `mktemp -d` → `/tmp/rq_d.YE4j8q`, `ulimit -v 4000000`, one process, <60 s)
`uv run --offline --no-project --with sympy python chk.py`. The script checked:
1. **The resultant** in §3: it factors as above, with no common root for distinct tags.
2. **The identity** `H_a−1=𝒟(z)−𝒟(a)−𝒟(z−a)`: verified (difference simplifies to 0).
3. **The series of 𝒟 at 2**, which supports (4).
4. **The multiplier lemma** and its ω-restricted form: 0 violations out of 500.
5. **`K^n≤2^n(K)_n`:** 0 violations.
6. **The Hölder exponent algebra in §6:** exact.
7. **The 2k-moment constant:** between 0.5 and 1.07.

**Not checked:**
* §2 (covered by the two earlier reviews).
* The proof of SMOOTH §3 and SMOOTH §4, MESH, MANY, SIDESTEP and INTERSECT internals, and CHARGE §3. I used their statements only.
* Whether (A) or (B) is provable, and no numerics at toy p.
* The F1–F4 screens beyond plausibility. The note makes no new prediction there.

## 4. Required fixes (by location)
* **F1 (§0, Result 1).** The phrase "an upper bound with loss `exp(w^1.05)`, not even a fixed log power" reads as though the loss were
  small. Rephrase: "loss up to `exp(w^1.05)`, more than any fixed power of L".
  * Also state that (A) and (B) are needed **uniformly** over every K and v produced by the §3 expansion, and over all admissible tags.
  * Add that only weighted sums of them are used (over tags, q-mark terms and U). Averaged versions, as in SMOOTH §8, would suffice.
    This is optional but strengthens the "weaker input" message.
* **F2 (§0 Result (§2) and §2 (2)).** Say that the auxiliary U in (2) cannot contain any medium prime (`U≤e^{σ_i/4}<L^{10⁹}`) and that (2)
  with U>1 is unused downstream. The only §2 output used in §§3–6 is `H(P)≪M(P)` at one tag with `(K,P)=1`.
* **F3 (§1 (A) and §4).** Make explicit that U may share primes with K. This is the intended reading and it is needed in §4. Note that
  (Q) ⇒ (A) still holds there because (Q) does not require `(M,K)=1`.
* **F4 (Label).** "SMOOTH §3's matrix count" appears among the "elementary" inputs. SMOOTH §3 is PROVED *relative to MESH §§3–4* (and
  GRH for actual c). Say instead that (7) uses the model "before Markov" count of SMOOTH §3, which uses BT, CRT and group theory. Also
  list SMOOTH §7 / CHARGE §3 and the MESH launch among the inherited inputs; the Label currently says "SMOOTH §§1–4".
* **F5 (§5 "(7)").** The sentence "the identical counting proof applies" is a sketch of three modifications to SMOOTH §3. Label it as a
  sketch, or list the three changes as a numbered lemma statement: nonzero columns, translated log centres, and prescribed ratios as a
  coset of ker Ψ.
* **F6 (§5 or §6, optional).** Remark that the `D^{−n}` and `exp(O(w))` precision in (6)–(7) is not critical after the (n−1)-th root.
  Also note that the real margin in (7) is per-row `B_i` versus `ηw` (prefix Δ).
* **F7 (notation).** Several symbols are overloaded:
  * K: the modulus, the count `K(c,q)` and `K₀`.
  * l: primes in §2 and the tag count in §3.
  * k: the moment order in §4, the rank in §2 and SMOOTH's level.
  * c₀: §2 sets `c₀=e^{−500}`, but SMOOTH (7) uses an absolute c₀.

  Rename at least `K(c,q)`→`κ(c,q)` and §2's c₀.
* **F8 (§0 format).** There are two "Result:" lines. Merge the §2 result into the Scope or into a §2 label line.

## 5. Triage
NULL (a weaker, still open, conditional analytic input for a fixed-length conditional descent). It is not a barrier or a record, and
it gives no unconditional subrange beyond the trivial easy ranges of (B). **STATUS delta: none.** No master-file correction is needed.
