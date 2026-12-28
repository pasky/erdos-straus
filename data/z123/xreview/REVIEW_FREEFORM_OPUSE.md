# Review E (Opus, cross-lab, hostile) — FREEFORM round two, §§6–11 and §0

Reviewed: `notes/z123/FREEFORM.md` at `f6bac4fde` (assigned pin), then the corrections `23be3f5bf` (phase-band
order), `a53e40936` and `3b026cbb4`. The final verdict is on **`3b026cbb4`, §0 and §§6–11 only**. §§12–13
(prescribed compact ends, Duke density-one, small off-diagonal, lock test) are **not** reviewed here. Round 1 (§§1–5)
was read only where §§6–11 use it (§4 anchor geometry, §1 cell parametrization).
Dependencies read: `REDUCE` §§7–9 at `e30616671`, diffed against `01f93cf9c`/`394e505e6`; `STRIP` §§1–5 at
`82ff013d9`, diffed against `c7b12967e`; `UNWIND` §§1–3; `MINWIND` §§8.1–8.2; `THREE` (16) and §8 existence. I did not
defer to the earlier Opus C/D/F/G/P reviews and did not read them before writing this.

## Verdict

**ACCEPT-WITH-FIXES (minor, form level) at `3b026cbb4` for §§6–11.** No genuine gap found in the chain
(6) ⇐ (7) + §8 protection + §9 taper + STRIP, then (6) + (12) ⇒ (13) ⇒ directed distance `O_ξ(p^{4ξ} log p)`.
The `23be3f5bf` remedy for the logistic-band ordering is correct (§3 below). All the main deductions I could check by
hand hold. The remaining fixes are wording and triage.

Scope as I confirm it: **odd θ-winding relaxation only.** Part 1: based odd return with `ν≪_ε p^ε` at primes
`p≡1 (4)`. Part 2: symmetric odd return through each negative Fricke midpoint with `min(U,K)≤p^{1/2−κ}`, so
`r_sym≪_ε p^ε`. Multiplicity: `≫p^{19/23}` prefix-free g words at one common odd cost (part 1). The result is
ineffective, not uniform in ε, and gives no winding one, Type II, ES or eventual ES. It would supersede the z120
`p^{1/23}` clause of the STATUS odd-θ row, which makes it a RECORD on a listed relaxation, not a HEADLINE about ES.

**Not checked (coverage limits):** the upstream geometry of `EISEN`, the Bourgain–Gamburd input and `MINWIND` §8.3
constant-charge paths beyond reading; `UNWIND` §1.1 (weak segment ⇒ matched opposite-arrow pair) and §3 (arc-loss
estimate) beyond reading; the §4 strong-anchor construction for general `U` (round-1 reviewed); the pressure script.
The result is only as good as these internal, externally unrefereed inputs. That is where the remaining risk sits.

## 1. Logical skeleton, checked line by line

* **(6) first line, `P_i≫Q_i`.** For an edge counted in `Q_i` (`K_i`-compact, `μ≥σ_i`, both f labels outside `ρ_i`):
  the band capture is `≥c_iμ` (§3 below); the hole loss is `≤(1/4)·`(hole length)`<c_iσ_i/2`; STRIP (2) loss is `O(H)`.
  There is no taper loss, because taper edges are incident with outer states, whose f labels lie inside `ρ_i` (item-4
  margin, `L≪ρ_i`). There is no whole-cycle loss for the same reason. ✓
* **(7), `N_i(X)≪Q_{i+1}`.**
  * Every ordinary cell's f label is retained (J′-compact ⇒ short-row test; outside `r_i`).
  * Retention at the **same** radius `r_i` at both walk ends is valid. A failure needs `‖w⁻¹Bw‖<r_i≤‖B‖`, which is an
    adjoint-growth exception (`MINWIND` §8.1, cond. 2). It is scale-invariant, so "shrink `r_i`" was never the
    mechanism. `a53e40936` now says this correctly.
  * Uniqueness of the matched pair in the ball is a compactness/limit argument against exact two-pair matches, which
    lie in ℒ. The order is `r_i` → `τ′(r_i)` → `σ_{i+1}`, now explicit. ✓
  * A nonsandwich ordinary cell cannot lie between two `τ′`-close lines. If it did, the lines would be sides of its
    own quadrangles (separation of distinct slits on the compact), giving a θ-sandwich. So the geodesic to the tile
    anchor stays in one convex region and crosses no weak segment. ✓
  * Margin: `1/4+2/100+1/2+1/8=0.895<1`. ✓
  * Common slits: on a common slit `|b₀|=log p`, but on the compact `|b₀|≤2log K`. So there is no additive error,
    even at minority size one. ✓
* **§8 protection.** Take the limit with `L,θ→0`. The active crossing point is on a side of one quadrangle and,
  by `REDUCE` §8, inside the open opposite one. In a sandwich, both straightened real parts are `O(θ)` on any fixed
  compact (STRIP §2 with bounded M), so the limit point would lie on sides of both quadrangles. Contradiction.
  Violations are monotone in `(L,θ)`, so the sequence argument gives a genuine threshold. ✓
* **§8 blocks.** The partial injection on (center in 𝒞, port) is deterministic forward and backward. Separation
  forces the actual next center to equal `Y⁻¹CX`. A block longer than the state count is periodic. ✓
  * (9): from `Y⁻¹CX=C` one gets `C⁻¹Y⁻¹ZX=X⁻¹EX`. ✓
  * X is a nonempty positive word, and nontrivial in Γ(2). If X were empty, then `Y=I` too, a contradiction. ✓
  * Γ(2) has trace ≡2 (mod 4), so no elliptics. Replay: `tr AB=−2`, so mixed parabolic periods do occur. That is
    why the parabolic case is genuinely needed.
* **§9 hyperbolic.**
  * `√(dp)E=adj(L₀)(√pZ)` is integral, with entries `O(√p)`.
  * With eigenbasis `P=[v,v̄]`, Galois conjugation swaps the two off-diagonals, because `σ(det P)=−det P`. Their
    product is therefore a nonzero rational of bounded denominator, which gives a lower bound `≫1/p`.
  * Growth `λ^{±2}` per period inside a bounded neighbourhood then gives `O(log p)<1/H=p^{3ξ}` periods.
  * If both off-diagonals vanish, Z repeats exactly. The cycle then closes inside the block, so it is a whole cycle
    and is deleted. ✓
* **§9 parabolic.**
  * `B_j=(I−jV)B₀(I+jV)` has degree ≤2. Replay: the third difference is 1.8e−15.
  * Three-point interpolation gives derivative `O(L/n)`.
  * Extrapolation to `−1, n+1`: if `‖B_{n+1}‖<cL`, every intermediate conjugate has norm `≤L/2`. By induction the
    actual path then follows the formal period (stability holds at each predicted center), which contradicts
    maximality. The same works backwards with the inverse pairing. ✓
  * Between −1 and the bad index the norm crosses `[cL/3,cL/2]`, which yields `≫n` eligible visits on each side.
    These visits are ordinary: the 2J witness persists, the protection lemma rules out a sandwich, and the marked
    coordinate is exactly `B_j`, of norm `>r_i`, inside C's disjoint chart.
  * Each eligible endpoint is chosen with probability `O(1/n)=O(H)`. ✓
  * The `a53e40936` remark excluding bad visits from the first or last partial period is correct and closes a small
    hole in the "nearest reference index" step.
* **§10 divergence.**
  * Tiny cells: 0. Medium cells: `O(Ht)`.
  * Nonsandwich cells: `O(H)`, only at **ordinary** cells. Bad cells cannot have deleted high ends, since incident high
    crossings there have `h≥h₀>H`. They also cannot neighbour an active sandwich (protection).
  * The taper adds `O(H)` per ordinary cell. Whole-cycle deletions add nothing.
  * STRIP §4's paying edge goes to an ordinary neighbour and is untouched by the taper (protection). Hence (11) and
    the second line of (6). ✓
* **§10 volume.**
  * Case analysis on the internal events of a piece. With no event, the piece is one compressed edge of length
    `O(1/h)≤O(1/H)`. Otherwise all internal events are bad.
  * Every bad visit lies in a block (item 4). Consecutive bad events are ≤b apart, so the whole chain stays in one
    block. Long blocks had all bad visits removed. Retained ends of long parabolic blocks contain only
    ordinary/medium events, which are marked.
  * Tiny events cannot sit on retained pieces. A cycle without marks lies inside one block and was deleted.
  * Mark mass in X is `≪N_i(X)+P_i`. Hence `V_i(X)≪(N_i(X)+P_i)/H`. ✓
* **§11.**
  * Monotonicity `Q_0≤…≤Q_m≪p` holds (larger K, smaller σ, smaller ρ). So some `Q_{i+1}≤p^ξQ_i`.
  * Imbalance: `≪p^{−3ξ}(p^ξQ_i+P_i)=o(P_i)`. Volume: `≪p^{4ξ}P_i`.
  * Residual-cut argument: a used edge cannot enter a cut. Unused outgoing edges have their tail at level exactly j.
    Tails at different levels are disjoint. Nested cuts with one minority switch give the selected side.
  * Hence `O(p^{4ξ})` levels per bin, `O(log p)` bins, and `k=0` suffices for existence.
  * Markov selection of half the paths (`a53e40936`) is correct.
  * Pigeonhole for the common cost requires `4ξ<δ−19/23`. ✓
* **§11 supplies, part 2.**
  * `THREE` (16) gives `|z|<min(U,K)`. So `|ρ|<1` when `U≤K`, and `ρ−y₀∈(2,5)`.
  * `T=p/U²≥p^{2κ}` gives `≫p^{2κδ}` distinct labels (distinct indices i, row lines `(1,2i−ρ)` mod p).
  * K small is handled by S. I checked the §4 "no vertical row" computation by hand for general U: `n=o(√T)` and
    `|−m+ny₀|≪1/√T`, which contradicts bad approximability. ✓
  * Existence of one admissible M (Pollack-size U, reduced by `THREE` §8) gives `r_sym≪p^ε`.
  * The §0 comparison claim at `p≡1 (8)` checks out: `r_N≥(√T−5)/4` with `√T≥p^{1/4−η}`, while
    `U≤p^{1/4+η}≤p^{3/10}` gives `κ=1/5`. ✓

## 2. Dependencies, checked at the interface

* **REDUCE §§7–9.**
  * The type check holds: an odd determinant fixes color 1, and the rank-one mod-2 case reduces to the kernel colour.
  * The escape calculation, port stability by strict bracketing and the semicircle high-pair argument are sound as
    stated.
  * Post-review edits (`01f93cf9c`): the pairing rule is combinatorial, piece-boundary phases are excluded, and the
    trichotomy is stated. These are clarifications compatible with FREEFORM's use, and `a53e40936` now cites them.
* **STRIP §§1–5.** I re-derived the §4 opening-cusp case split, (5), (6) and both axis formulas by hand, then checked
  them numerically. The f-axis image `((bd−ahY²)/(d²+h²Y²), Y/(d²+h²Y²))`, the g-axis preimage, and the phases
  `log(d²+h²Y²)`, `−log(a²+h²Y²)` agree to ≤5e−15 on random data.
  * The post-review order `R→D→J₀→Y₀→η→J→θ→H`, with holes after J and before θ, matches FREEFORM's order.
  * The extra `H·P_H` in STRIP (3) is already present in (6).

## 3. The phase-band remedy (`23be3f5bf`)

It is correct. At the `K_i`-compact interior point each `|B|≤log K_i`, because the open height-one horoballs are
disjoint and `B=±log Y_v`. So `|b₀|≤2log K_i=R−1`. The monotone phase range of the segment therefore either lies inside
`[−R,R]` or contains `[R−1,R]` (or its mirror). In the latter case the capture is
`≥F(R)−F(R−1)=F(−R+1)−F(−R)=c_i`, which is `≥c_iμ` since `μ≤1`.
Replay: `c_i=0.116, 0.0062, 6.3e−5` at `K_i=2, 10, 100`, symmetric to 1e−16.
R now depends only on `K_i`, so `K_{i+1}←J′_i←R_i` no longer passes through `σ_i`. The full pass over the K's, then ℒ,
then `σ₀,ρ₀`, then the stage-i constants is acyclic. I checked every arrow in the new "Order of constants" list.
UNWIND §3 (6) uses the same device, so there is precedent.

## 4. Points stressed with no defect found

* Could one ordinary cell's divergence be counted only through a bad neighbour? No: protection covers both ends of
  every active edge at outer states and at near-ℒ J′-compact cells.
* Could a long piece run through non-compact cells between two bad events? No: the arc has `h≥h₀`, so its full
  expanded length is `≤b` (`a53e40936` bullet).
* Could the hyperbolic algebraic-norm bound fail because E is projectively rational, i.e. commutes with X? Then E
  repeats and the cycle is whole, so it was deleted.
* Sign and sheet: the state ignores the sheet. Pairing is local, and a repeated Z gives at most two lifts.
* Could the minority side differ between (7) and the STRIP/taper bounds? No: those hold for either side.

## 5. Required fixes (minor)

1. **§0 Triage.** "round 2 candidate RECORD" should read **RECORD (replaces the z120 `1/23` clause in the odd-θ
   row)** once the director exports. The STATUS delta text is otherwise accurate and correctly scoped.
2. **§6 Theorem heading** says "CLAIMED pending audit", while §0 gives the label. Keep both in sync at export: same
   label, plus the explicit dependency on the reviewed `REDUCE`/`STRIP` versions.
3. **§6 Part 1** says "at every prime `p≡1 (4)`", while §11 proves the bound for large p. Add a half-sentence that
   small p are absorbed into `≪_ε`, since every prime has some finite odd return by `EISEN`.
4. **§7, last paragraph of "Retaining anchors".** State in one clause that the 1/4 sector discard is relative to the
   **lazy** walk's reduced first step. Endpoints at the root are not across any slit.
5. **(Optional, clarity.)** Note in §11 that existence needs only `A≥1` in (12), as §12 already exploits. The
   `p^a` supply matters only for multiplicity.

## 6. Triage and label recommendation

The deduction is sound in my independent check, with no genuine gap. Label: **PROVED rel. the §0 list**
(EISEN/MINWIND/WINDSEMI/UNWIND §§1–3, Bourgain–Gamburd, THREE §8, REDUCE §§7–9 at `01f93cf9c`, STRIP §§1–5 at
`c7b12967e`, Pollack via CAP_DOWN for existence; UNWIND §4 pressure only for multiplicity). It is ineffective and not
uniform in ε. This review supplies the cross-lab gate for RECORD. Given the size of the jump (`1/23→ε`), the director
may still want the export to state that the load-bearing upstream geometry is internal and unrefereed. Triage: RECORD on
the odd θ-winding relaxation. No ES claim.

## S1. Supplement on `79e23c78d` (changes since `3b026cbb4` to §0 and §§6–11 only)

Commits `74733553e` and `79e23c78d` were checked by diff and by reading, with no new experiments. §§12–13 and the
§0 "Extensions" sentence are outside this supplement (Opus H covers them).

* **E1–E5 are all addressed.**
  * E1: Triage now reads RECORD, replacing the z120 `1/23` clause.
  * E2: the §6 heading and the §0 label agree ("PROVED rel. §0 inputs", with REDUCE at `01f93cf9c` and STRIP at
    `c7b12967e`).
  * E3: small p are absorbed via `EISEN` §8 existence.
  * E4: the §7 lazy-walk sector wording is fixed, including endpoints at the root.
  * E5: §11 notes that existence needs only `A≥1`.
* The common-slit justification now cites `UNWIND` §2: opposite signs and a height ratio of `p^{±1}` give
  `|b₀|=log p`, while `|b₀|≤2log K` on the compact. ✓
* **`74733553e`, constant order item 3.** The steps are:
  1. Add proj(ℒ) to MINWIND condition 2.
  2. Then re-fix the condition-3 separation.
  3. Only then choose `σ₀` (below the strong comparison weight bound) and `ρ₀`.

  This matches MINWIND §8.1, where ε in condition 3 is fixed after the condition-2 neighbourhoods. `K₀` depends only
  on condition 1 and the comparison paths, not on ε, so the order stays acyclic. The `K₀ → K_i → ℒ` pass is
  unaffected. ✓
* No other changes to §§6–11 logic; REDUCE §§7–9 are unchanged at `394e505e6`.

**S1 verdict: ACCEPT.** I support the label **PROVED rel. the §0 inputs** for §§6–11 (Theorem parts 1–2 and the §11
multiplicity), with these qualifiers:
* ineffective and not uniform in ε;
* the odd θ-winding relaxation only (no winding one, Type II or ES);
* relative to internal, externally unrefereed upstream geometry (EISEN/MINWIND/UNWIND §§1–3) and the cited
  Bourgain–Gamburd application, which this review did not re-audit.

Triage: RECORD (replaces the `1/23` clause in the STATUS odd-θ row).
