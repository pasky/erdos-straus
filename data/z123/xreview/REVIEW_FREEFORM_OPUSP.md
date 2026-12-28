# REVIEW_FREEFORM_OPUSP — hostile cross-model screen of FREEFORM round two (§§6–11)

Reviewer: Claude Opus (side agent z123-rfreeformp), reviewing Astra's work. Written in an isolated worktree; no edits to the work.
Object: `notes/z123/FREEFORM.md` §§6–11 at `f6bac4fde`, with the correction pin `23be3f5bf` (logistic phase ordering, §8 item 3 and §10). The R1 changes in `ead6588c0` (§§0–5) were read only where R2 depends on them (§4 anchor supply, §1 notation).
Dependencies read: `e30616671:notes/z123/REDUCE.md` §§7–10 (not the deterministic taper §§11–14 of `1a4db76ea`); `82ff013d9:notes/z123/STRIP.md` §§1–5 and its post-review state `c7b12967e`; `UNWIND` §§1–5, `MINWIND` §8 at `f6bac4fde`; the existing Opus C review of REDUCE R2 (`data/z123/xreview/REVIEW_REDUCE_OPUSC.md`, commit `60a2d7fa2`).

## 0. Verdict

**ACCEPT-WITH-FIXES** as a scope, record and priority screen, with hand checks of the main deductions. This is **not** a complete proof audit of §§7–10; see §5 for coverage.

* **No genuine gap found** in the chain §6 → (7) → §§8–9 → (6) → (12)–(13) → subpower distance. The one ordering problem I found independently is the circular choice "R from σ_i", while ℒ depends on J′, which depends on R. `23be3f5bf` fixes it correctly (§2 S1 below).
* **No ES claim, and none can be extracted.** The result is a pointwise bound `ν≪_ε p^ε` on the minimum odd θ-winding of based paired-positive returns at primes `p≡1 (4)`, plus a scoped symmetric version. Winding one (Type II) does not follow, and the note says so.
* **Triage:** RECORD (internal relaxation). If promoted, it supersedes z120 `UNWIND`'s `p^{1/23}` within the existing STATUS §1 odd-winding row. It is also the end of the exponent line for this relaxation (EISEN `3/10` → WINDSEMI `1/11` → UNWIND `1/23` → `ε`). No external literature on this repository-defined quantity, so there is no external priority issue. There is internal overlap with REDUCE R2 (§3).
* **Gate.** This review satisfies the one cross-lab review AGENTS §3 requires for an internal RECORD, *once the fixes in §4 are applied*. The improvement is qualitative, collapsing a power to ε. It also rests on two lemmas (REDUCE §§7–9, STRIP) that have each had a single review. I therefore **recommend** one more independent Opus proof audit of §§8–10 (blocks, taper, volume) before the STATUS row is replaced. Until then, mark the row "cross-review owed (second audit recommended)".

## 1. What is claimed, restated precisely

At every prime `p≡1 (4)` and every fixed `ε>0`, in the full directed dual graph with the Jacobi cover:

1. some based odd return has `ν≪_ε p^ε`;
2. for each fixed `κ>0` and each negative Fricke midpoint M of `THREE` (16) with `min(U,K)≤p^{1/2−κ}`, some symmetric odd return through M has `ν≪_{ε,κ} p^ε`. Hence `r_sym≪_ε p^ε`, because such an M exists, for example from Pollack's prime `U≪p^{1/4+o(1)}`.

Multiplicity (§11) holds for sufficiently large p:
* in part 1, `≫p^{19/23}` prefix-free g words at one common odd `ν≪p^ε`;
* in part 2, `≫p^{2κ·19/23}` such words.

These bounds are ineffective, and the constants are not uniform as `ε→0`.

**Where the old error went.** UNWIND (2) carried `p^{1+ε}σ³`, the labels near *two* almost-coincident pairs, and paid narrow cells with a σ discount. Balancing these forced `σ=(A/p)^{1/4}`, hence `(p/A)^{1/4}`. Round two removes the population count altogether:
* one-pair thin cells are sandwiches, and STRIP pays for them from the retained cut;
* two-pair labels lie within a *fixed* radius `r_i` of a finite marked rational set ℒ. They are made inert: they get no divergence and no marks. Their dwell time is controlled dynamically, with hyperbolic blocks of length `O(log p)` and parabolic blocks tapered.

All thresholds `σ_i,ρ_i,r_i` are now fixed, and the only p-scale is `H=p^{−3ξ}`. This is why A drops out, and why the 4/5 anchor supply already suffices for the bound. I find this mechanism coherent.

## 2. Line-by-line checks of the main deductions

**S1. Parameter order (§§6–8, with `23be3f5bf`).**
* At `f6bac4fde`, §8 item 3 chose R "so the two logistic tails total less than `σ_i/4`". But R fixes J and J′ (§7), J′ fixes `K_{i+1}` and the center list ℒ, and ℒ must be fixed before `r_{i−1}` and hence before `σ_i`. That ordering is circular.
* The fix takes `R≥2log K_i+1` before `σ_i`. A `K_i`-compact edge has a point with `|b₀|≤2log K_i`, because each chart height is at most `K_i`. So if its μ interval passes a band end, it contains `[R−1,R]` or `[−R,−R+1]` and captures `c_i=F(R)−F(R−1)≥c_iμ`, since `μ≤1`. Otherwise all of μ is captured. The holes are chosen after `σ_i`, with loss below `c_iσ_i/2`, giving `w≥c_iμ/2` on `Q_i` edges. With STRIP (2), retained weight is at least `c_iμ/2−O(H)≫μ`. ✓
* After the fix, the full order per stage is:
  * K_i → R → D₁ → J → J′ → K_{i+1}, for all i, then ℒ;
  * then per stage: 𝒞₀ → h₀,b → 𝒞 → holes → L → θ → r_i → σ_{i+1},ρ_{i+1}.

  This is consistent with STRIP's post-review order `R→D→J₀→Y₀→η→J→θ→H`, with holes after J and before θ (`c7b12967e` §2). I found no other dependency running backwards.

**S2. The regular comparison (7), §7.**
* *Retention.* The `MINWIND` §8.1 condition-2 proof works with `r_i` in place of its ρ. The endpoint test is `‖w⁻¹Zw‖<r_i` from `‖Z‖≥r_i`, and the adjoint growth estimate is uniform in Z's direction. Using only conditions 1 and 2 gives failure ≤2/100.
* *Budget.* Starting mass `|J|`, minus `1/2+1/8` returning, minus `2/100` failing, minus `1/4` first-sector discards, leaves `≈0.105|J|>0`. ✓
* *One pair per ball.* Weak segments (`μ<σ_{i+1}`) are aligned within `O(σ_{i+1})` (UNWIND §1.1). `σ_{i+1}` is chosen after `r_i`, so the limit argument "two pairs ⇒ exact match ⇒ inside `r_i`" applies. ✓
* *Comparisons avoid weak segments.* I checked the claim that an ordinary-cell point and its tile anchor lie on the same side of both lines. The f line is a side of the common f tile, or far from it. A point between the lines lies in a cell whose g side must be that g line, by uniform separation of distinct g slits on the compact. That cell is then a sandwich with `t=O(σ_{i+1})≤θ`, contradicting ordinariness. ✓
* *Q_{i+1} clearances.* Labels along the bounded comparisons stay outside `ρ_{i+1}≪r_i` by bounded distortion. ✓

**S3. Finite rational dynamics, §8.**
* *ℒ.* An exact match of two distinct color-1-to-color-1 pairs fixes at least three directions, so C is rational up to scale, with a finite orbit. ✓
* *Same-type hypothesis.* By the Opus C trichotomy, one opposite match at C forces all matches at C to be opposite. So every inserted center satisfies the REDUCE §7 hypothesis. That hypothesis is preserved only by level-two changes on both sides, and the marked space `Γ(2)\SL₂(ℝ)` is exactly the device that handles this. ✓
* *Labels.* The marked label `Γ(2)DX/√p` is independent of the g chart, so "bad" is a property of the f tile. For a `J′`-compact bad cell, Z is near a left `Γ(2)` translate of a center in the compact window, i.e. in 𝒞₀. ✓
* *Block rule.* The recursion is an injective partial map on the finite set of (center, incoming port) pairs. Any run longer than the number of states is therefore periodic from its first state. ✓
* *Period map.* `E′=C⁻¹Y⁻¹ZX=(C⁻¹Y⁻¹C)EX=X⁻¹EX`, using `Y⁻¹CX=C`, which is (9). ✓
* *Period type.* `X≠I`: otherwise `Y=I`, but Y is a nonempty positive word. In torsion-free `Γ(2)/±`, X is hyperbolic or parabolic. ✓
* *Scope of stability.* Port instability near *aligned-arrow* configurations (REDUCE §10; Opus C interface item 3) is never needed. Blocks are entered only at outer neighborhoods of ℒ-centers, and other cells are handled as ordinary cells in (7), which uses no port stability. ✓

**S4. Hyperbolic blocks, §9.**
* *Integrality.* `√(dp)E=adj(L)M` is integral. In the quadratic eigenbasis the off-diagonal entries are algebraic, and their Galois conjugates are entries of the same conjugated matrix, of size `O(√p)`. A nonzero norm then gives `|e|≫p^{−1}`, so the expanding entry exceeds L after `O(log p)` periods in one direction. ✓
* *Commuting case.* If both off-diagonal entries vanish, E commutes with X. Then the cell, port and phase repeat, and the orbit is a whole cycle. ✓
* *Length.* `O(log p)≪1/H`, so such blocks are short. ✓
* *Replay.* At `X=[[1,2],[2,5]]`, `C=I`, I searched integral det-p matrices near `√p·I`, at p from `10⁶` to `10⁹`. The minimum nonzero normalized off-diagonal times p was `≥7·10³`. This is consistent with (much stronger than) the `p^{−O(1)}` claim, and is a sanity check only.

**S5. Parabolic taper, §9.**
* *Degree.* `B_j=X^{−j}B₀X^j` with `X=±(I+V)`, `V²=0`, has degree ≤2 in j. Replayed exactly at `X=−AB`: third differences are 0. ✓
* *Ends of a proper block.* The extrapolated norm at index `−1` (and at `n+1`) is `≥cL`, by maximality. With `c=1/(2·max conjugation norm)`, all intermediate states stay inside L, actual predecessors exist (cycles of a permutation) and stability holds, so the block would extend. ✓
* *Interpolation.* At `0,n/2,n` it gives `d‖B_j‖/dj≪L/n`. Hence `‖B₀‖≥cL−O(L/n)`, and the band `[cL/3,cL/2]` is crossed between index 0 and the first bad visit in `≫n` reference visits. The same holds after the last bad visit. ✓ (I checked that the band crossing cannot fall in the extrapolated gap `[−1,0]`.)
* *Endpoints.* The endpoints are ordinary: they have the 2J witness, they are nonsandwiches by protection, and they lie outside `r_i` in marked coordinates. Endpoint probability is `O(1/n)=O(H)`, with at most 8 incidences per cell per level. ✓
* *Deleted interiors.* They touch no `Q_i` edge (ρ_i margin), no sandwich-incident edge, and no `h<H` arc (h is bounded below at outer states). So the taper and the STRIP deletions are disjoint. ✓

**S6. (6) and the volume bound, §10.**
* *Divergence.* Divergence at bad cells is zero: high ends incident there have `h≥h₀>H`, there is no tiny neighbour by protection, and there are no taper endpoints. At ordinary cells it is `O(H)`, and at medium cells `O(Ht)`, paid by (11) through STRIP §4. ✓
* *Volume, pieces with an internal bad event.* Steps between successive bad events are at most b long. Everything within `b+1` of a bad visit lies in outer neighborhoods (§8 item 4). Such stretches therefore lie in a single block: either short (`O(1/H)`), or a deleted parabolic interior, and long hyperbolic blocks do not exist. ✓
* *Volume, pieces with no internal event.* Such a piece is a retained arc with `h≥H` (length `O(1/H)`) or a singleton. ✓
* *Total.* `V_i(X)≪(N_i+P_i)/H`. With (7) and `Q_{i+1}≤p^ξQ_i`, this gives (13): `V_i≪p^{4ξ}P_i`, and imbalance `≪p^{−2ξ}P_i=o(P_i)`. ✓

**S7. §11.**
* *(12).* Each residual cut keeps `≥A/2` anchors of each list on its prescribed side, and S includes the projection of ℒ in condition 2. The minority side therefore has `≥A/2` strong anchors, and expansion gives `Q₀≫A`. ✓
* *Hierarchy.* `Q_i` is nondecreasing in i, and `Q_m≪p`, so pigeonhole gives `Q_{i+1}≤p^ξQ_i` for some i when `m>2/ξ`. ✓
* *Residual flow.* This is the WINDSEMI §19.7 / UNWIND §5 residual-flow and bin argument, unchanged. It gives `O(p^{4ξ}log p)` per path plus `O(log p)` legs. ✓
* *Multiplicity.* There are `p^{δ−4ξ−o(1)}` paths per winding value, and `δ>19/23` is used only here. ✓
* *Part 2 supply.* (16) has `|z|<min(U,K)`, so `|ρ|<1`, as §11 needs; the small-K case uses the S-conjugate. ✓

## 3. Priority, overlap and safe statement

* **External.** I found no external literature on "odd θ-winding on `Γ(2)∩Γ₀(p)`" in the checked-in literature notes; it is a repository construct (EISEN z114). The note correctly makes no priority claim.
* **Internal record line.** EISEN `3/10+ε` → WINDSEMI §19 `1/11` → UNWIND/FLOW `1/23` (STATUS §1, z120 RECORD) → FREEFORM R2 `ε`.
* **Overlap 1, REDUCE.** `1a4db76ea` (REDUCE R2 §§11–14, "deterministic taper … alternative to the FREEFORM lane's distributed deletion") treats the same rational blocks independently. FREEFORM does not depend on it, and I did not review it. FREEFORM §0/§6 attribution should mention it as a parallel, independent treatment.
* **Overlap 2, STRIP.** STRIP was developed with RAMIFY (STRIP §0).
* **Safe STATUS wording** (replacing the `1/23` clause of the odd-winding row):
  > at every prime `p≡1 (4)`, for each fixed ε>0 the based paired-positive cone has odd θ-winding `ν≪_ε p^ε`, and for all sufficiently large such p there are `≫p^{19/23}` prefix-free g words at one common odd `ν≪_ε p^ε`. The symmetric odd minimum through any negative Fricke midpoint with `min(U,K)≤p^{1/2−κ}` obeys the same bound. PROVED rel. EISEN, MINWIND §8 (Bourgain–Gamburd), WINDSEMI §19.7, UNWIND §§1–4 (+ pressure script for multiplicity), REDUCE §§7–9, STRIP §§1–5, THREE §8 (`notes/z123/FREEFORM.md` §§6–11). Ineffective, not uniform in ε, not winding one (Type II) or ES.

**ES extrapolation.** No `p^ε→ES` route exists here:
* ES needs, at minimum, winding one (Type II) at every hard p, or a different certificate;
* the symmetric cost-one version is `II₁`, already false at 13, 37, 97 and 3361;
* `ν≪p^ε` with ε-dependent ineffective constants says nothing about `ν=1`;
* the note's own §11 gap paragraph is accurate.

## 4. Required fixes (by location)

* **F1 (§0 Result/Label/Scope, form).** §0 still leads with the R1 result.
  * State the R2 theorem in §0 as in §1 above, including the midpoint condition and both multiplicities.
  * Give R2 its own label line listing its inputs: EISEN §§5,6,8,10–12; MINWIND §§5,8 (incl. Bourgain–Gamburd); WINDSEMI §19.7; UNWIND §§1–3 and §4 (pressure script, multiplicity only); REDUCE §§7–9 at `e30616671`; STRIP §§1–5; THREE §8; Pollack via CAP_DOWN for part 2's existence clause.
  * Say that R2 part 2 **supersedes** the R1 upper bound. Every M in (1), not just all but `<p^{1/4}`, now has `r_M≪p^ε`, so at `p≡1 (8)` the R1 descent `r_N≫p^{1/4−η}→r_M` holds for every pair in (1).
* **F2 (§6 Inputs, pins).**
  * Pin STRIP to its reviewed state `c7b12967e` (Opus, ACCEPT-WITH-FIXES) and confirm that the post-review parameter order matches §§7–8 (it does; see S1).
  * Pin REDUCE to `e30616671` and cite `REVIEW_REDUCE_OPUSC.md`.
* **F3 (§8 item 3; dependency on REDUCE Opus C F2).**
  * The port-stability argument needs **piece-boundary phases** (side points where the other chart height equals 1) to be in the exceptional set. REDUCE §8 still says "one may include those values" at `1a4db76ea`.
  * Either list them explicitly in FREEFORM §8 item 3, or make the REDUCE F2 fix land first.
  * Also note Opus C F5: phases in the closed remaining band are automatically generic near the centers.
* **F4 (§7, terminology; Opus C F3).** FREEFORM's "aligned pair" and "alignment property" mean the good, *opposite-arrow* match, while REDUCE §10 uses "aligned arrows" for the forbidden case. Rename them to "matched pair" or "matched (opposite-type) property".
* **F5 (§7, retention budget).** Display the inequality `1/2+1/8+2/100+1/4<1` explicitly. The text says "as in UNWIND §1.3", but there the failure term was 1/100.
* **F6 (§0/§6 attribution).** Mention REDUCE R2 §§11–14 (`1a4db76ea`) as an independent parallel treatment of the rational blocks (deterministic taper), not used here.
* **F7 (§0 STATUS delta).** Replace "replace the 1/23 bound … by the scoped subpower bound" with explicit text, e.g. the wording in §3. The row must keep "ineffective, not uniform in ε, not winding one".
* **F8 (§6 part 2, clarity).** Make explicit how `r_sym≪p^ε` follows. A Pollack prime `U≡3 (4)` with `(−p|U)=1`, `U≪p^{1/4+o(1)}`, gives a (16) cell with `κ=1/4−o(1)`. The phrase "the prime-only chart argument is essential even without the Jacobi lift in part 2" is unclear; rephrase it or drop it.

None of F1–F8 changes the mathematics.

## 5. Coverage and limitations

* **Checked by hand:**
  * §6 notation and the target (6);
  * §7 retention, the one-pair limit argument and the ordinary-cell comparison;
  * §8: ℒ construction, the marked space, the block partial permutation and (9);
  * §9: hyperbolic integrality and norm, parabolic extrapolation and interpolation, endpoint eligibility and probabilities;
  * §10: divergence and volume casework;
  * §11: (12), pigeonhole, residual-flow bins, multiplicity and part-2 supply;
  * the full constant order before and after `23be3f5bf`.
* **Replayed** (one process, `ulimit -v 1000000`, under 90 s; ad hoc scripts in `/tmp`, not committed):
  * a quadratic-degree check of the parabolic conjugation;
  * a hyperbolic off-diagonal lower-bound sanity search at `X=[[1,2],[2,5]]`, `C=I`.

  These test identities, not the theorem.
* **Not checked:**
  * the protection-from-sandwiches limit argument in full detail (§8): I read it and found it plausible, but did not re-derive every compactness step;
  * STRIP §4 internals, beyond its interface (already reviewed by Opus);
  * REDUCE §§7–9 internals (Opus C) and REDUCE §§11–14;
  * MINWIND, UNWIND, EISEN or WINDSEMI upstream proofs and the Bourgain–Gamburd input;
  * R1 §§1–5, except where R2 uses §4;
  * §12, which is under development;
  * any computation of actual minima at specific primes.
* **Residual risk** (not a gap I could exhibit): the argument stacks many "choose small enough" steps through compactness. A hidden dependence of a "fixed" constant on p would be fatal. I traced the order and found none, but a second audit of §§8–10 is the right safeguard for a result that removes a power saving entirely.
