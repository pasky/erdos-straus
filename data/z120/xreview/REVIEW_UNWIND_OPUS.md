> Independent Opus 5.5 review of the z120 pin `4e3cc6b04` (2026-12-28 UTC). Line numbers and verdicts refer to that pin.

# Cross-lab review: `notes/z120/UNWIND.md` §§0–13 (Astra author, Opus reviewer)

**Pin:** `4e3cc6b047020fe0d9c099e9e07c006f458b6d96`, fresh worktree, read-only.
**Scope:** I was lead reviewer for §§1–5. I rebuilt the 1/23 geometry, the cut and volume bounds, the residual augmentation and the pressure input myself, without using `FLOW`. §§6–13 got a full read with spot checks. Inherited inputs were treated as interfaces: `EISEN` §§5–13, `MINWIND` §§6–8, `WINDSEMI` §19.1/19.6–7, Bourgain–Gamburd, `SPLICE` §§7,11, `STEER`/`W79`. Scripts: both replayed, plus small controls of my own. No Lean, no bulk search.

## Verdict summary

| Part | Verdict | Severity of open items |
|---|---|---|
| §1 (1), §1.2 count, §1.3 estimate (2) | **ACCEPT-WITH-FIXES** | exposition only |
| §2 b₀ potential, arcs (3), end estimates | **ACCEPT** | — |
| §3 (4)–(6) | **ACCEPT** | — |
| §4 Theorem (7), ν ≪ p^{1/23} | **ACCEPT-WITH-FIXES**, PROVED rel. the listed inputs | cosmetic (constant order, side-switch wording) |
| §4 integer pressure input | **ACCEPT**, replayed + independent float control | — |
| §5 supply, ≫p^{18/23} prefix-free words | **ACCEPT** | — |
| §6 symmetry theorem | **ACCEPT** (by reading; tuple panel replayed) | — |
| §7 classification and (8) | **ACCEPT**: arithmetic checked; clock geometry by reading | — |
| §9 Thm 9.1 | **ACCEPT** by reading (gap lemma checked; script corroborates the rational part) | — |
| §10 Thm 10.1 | **ACCEPT-WITH-FIXES** | **local: an undeclared input** (positive clause depends on `FLOW` via `SPLICE` §7.1) |
| §11 | **UNCHECKED** in detail (interfaces not audited; exponent bookkeeping spot-checked) | — |
| §12 | **ACCEPT** by reading; Burgess, Taylor and ET exponents re-derived | — |
| §8, §13 | Assessment and stress notes; consistent with the above | — |

**No fatal gap was found.** I found no averaging leak: every bound in §§1–5 holds pointwise in p, and Bourgain–Gamburd is uniform over primes.

## 1. Reconstruction of §§1–5

### 1.1. (1): weak compact edges

The normalization is ad+bc=1. The relative chart is constant along an open segment, so a K-compact interior point bounds all four normalized determinants at both endpoints. The lower ordinate is ≤ const and the upper ordinate ≥ const; this is what the note uses at line 37.

- **First segment.** a/(a+d)<σ gives a≪σd, hence bc≥1−O(σ) and Y²=ab/(cd)≪σb/c≪σ. This contradicts the compactness bound. ✓
- **Shared step.** For (a,b,c,d)→(a,b+ka,c,d−kc), μ = kac/((a+d)(a+d−kc)) ✓.
  - If c is small: ad≥1/2, so c≪σ, and Y_low²≪1 gives b≪σ.
  - Otherwise a≪σ, and c(d−kc) ≪ a(b+ka) gives a+d−kc≪a, so μ≫kc≫1.
  - So s′=−a/c≈∞ and t′=b/d≈0: the pair has opposite orientation ✓.
- **Opposite step.** I checked a′=a+kb, d′=d−lc′ against the table (f: l=1; g after b↔c: k=1, l=2). μ=(kbd+lac′)/(…), with c and d comparable and ≫1, gives b, c′≪σ.
  - The third side joining t′ and s″ is a g side because the quadrangle vertices alternate colours ✓.
- **Count.** Σ_{r≪pσ²} τ(r)τ(p±r) ≪ p^{1+ε}σ² ✓.

### 1.2. Second pair in a ball

N=adj(L)M satisfies N=√(dp)(I+E) with E=O(σ). From det N = dp(1+tr E+det E) = dp we get tr E=O(σ²). The trace has O(1+σ²√p) choices and N₁₁ has O(1+σ√p). N₁₂N₂₁ is then fixed and nonzero, since p∤N₁₁ for large p, and the divisor bound applies. With σ≥p^{−1/4} the total is O(p^{1+ε}σ³) ✓. The "three directions ⇒ near-rational projective map" step and the uniqueness of the companion in the finite lists are correct for small σ.

### 1.3. (2)

I checked the logic step by step:

- **Walk mass.** The mean-zero bound on the full label set with |J| ≤ N₀/2 ≤ N/2 gives escaping mass ≥3/8|J|.
- **First-step discard ≤1/4.** The reduced first letter is equidistributed over {F^{±1},G^{±1}} under the letter-permuting automorphisms. Tiles across a fixed f slit form one subtree reached by a fixed first edge.
- **Remaining discards.** Endpoint retention failure ≤1/100 (only condition 1, with l fixed before η, as in MINWIND).
- **Margin.** 3/8−1/4−1/100>0.
- **Pair avoidance.** Anchors have uniform clearance from every f slit, so they lie on the same side of the O(σ)-close g companion, and the geodesic in the convex ball crosses neither line. Hence every crossed segment has μ≥σ.
- **Narrow cells.** These are charged through (1) at K′ with bounded multiplicity, so σ·#narrow ≪ p^{1+ε}σ³ ✓.
- **Side switch.** The minority side switches once along nested cuts, because the retained-anchor count is monotone ✓.

### 1.4. §2

- On a straightened slit 0→∞, only the horoballs at 0 and ∞ meet the axis. The radius of the horoball at r/q is 1/(2q²) < |r/q|. So B=log Y exactly, and b₀ is nondecreasing (one summand moves at unit speed, the other is 1-Lipschitz). Therefore w≥0.
- At a crossing I verified the second straightening (cz+a)/(−dz+b): it has det = ad+bc = 1, and Im w = Y/(b²+d²Y²) = √(ac/(bd)). Hence b₀=log(a/d) and F(b₀)=a/(a+d) ✓.
- At a shared cusp the f and g signs are always opposite (f is + iff the colour is 1, g is − iff the colour is 1). Their heights differ by p^{±1}, so |b₀| = log p > R ✓.
- **Arc geometry (3).**
  - sin²θ>Dh² is a single interval, and both end heights are √D e^{±u/2}.
  - Re z_f = h^{−1}e^{u/2}cos θ increases and Re z_g = −h^{−1}e^{−u/2}cos θ decreases, which is consistent with up-pointing f and down-pointing g verticals.
  - A common slit cannot join v and w₀: both are colour 1, or both are not, but slits join colour 1 to non-1.
  - The spacing is 1 at colour 1 and 2 otherwise.
- **End estimate.** d/du of the end abscissa is ≫1/h for h≤1/(2√D). This gives mass O(h) per strip of width 2, and O(hσ) at narrow cells (the nearby slit is vertical because non-vertical slits have height ≤1/2). Length × mass is O(1) ✓.

### 1.5. §3

- **(4).** Only arcs with exactly one end in S affect the net flux. Their ends are J-compact cells in S, bounded by (2) at J, giving O(H·L₀) ✓.
- **(5).** J-compact edges have w≤μ≤1 and degree ≤8, since a cell is an intersection of two convex quadrangles; narrow cells contribute O(σ). Arcs starting in S are charged by length × mass. Arcs starting outside S but visiting S cross the cut and have length O(1/H), so their total is ≤P_H/H ✓.
- **(6).** At a K-compact point |b₀|≤2 log K, so clamping keeps a fixed fraction of μ. For the loss estimate I re-derived the following: |c|y²(|a|−C|c|) ≪ 1 gives h y²≪1, and then u=log(d²+c·cy²)=2log|d|+O(h). That is O(H) per K-compact edge and per cusp pair, which is ≪σ ✓.

### 1.6. §4 bookkeeping

- With σ=(A/p)^{1/4} we get pσ³=A/σ, so L₀ ≪ p^ε Q_j(K_i)/σ.
- With H=σp^{−2ε}, the relative imbalance is O(p^{−ε}), so out ≫ P_H.
- Levels in a bin: Σ_j out_j ≤ V_H(S_{j*}) ≪ P/H gives O(p^{2ε}/σ) levels per (index, bin, side-phase).
- There are O_ε(log p) such classes, which gives (7).
- With δ>19/23 we have (1−δ)/4<1/23 ✓.

### 1.7. §5

- In the residual graph, used real arcs cannot enter a distance cut, and unused real arcs leaving it have tail at level exactly j.
- At most k units of w_H (≤1 per edge) are lost, so at least half of the ≫P outflow survives for k≤c′A.
- The cost of a min-cost flow of value k is ≤ k·O(p^{1/23}). The original costs are nonnegative, so cycles can be discarded, and at least half the paths are short.
- Prefix separation uses the unchanged §19.7 construction (all digits and runs bounded by 2800), followed by pigeonholing. This gives p^δ/p^{1/23} ≥ p^{18/23} ✓.

## 2. Replays and independent controls

| Check | Result |
|---|---|
| `scripts/z120_unwind_pressure.py` (ulimit 1.8 GB, ~10 s) | `100310654874 100347285029` at scale 10¹¹, matching §4. Code inspected: certified integer 23rd-root floors; multiplier positivity follows from −b≤c<b. |
| My control: Möbius formula ψ′=(6/(b+ct))² via h·φ₁^{j−1}φ_k·h⁻¹, all j,k<40 | 0 mismatches |
| My control: float Σψ′(t)^{19/23} over the full 2800² alphabet, 41-point grid on [0,1/5] | min 1.003299 at t≈0.07 (near the 1/14 tangent), ends 1.00825 / 1.02073. Consistent with the certified affine lower bound 1.0031–1.0035; the margin is thin but exact. |
| `scripts/z120_unwind_clocks.py` | Reproduces 895/24, the 19 primes, the minimum dilations 1, 111/35, 869/7, 529/289, 19825/561, the marker counts 1997/1055/60, and all six explicit matrices with windings 1, 16, 1, 2, 3, 3. |
| §6 snippet | Reproduces the 193/241/409/3361/4545 tuples. D₀≠1 at 3361 and empty at 4545 ✓ |
| My brute force: (10) over all tuples with coprime split versus the §7 list, primes ≡1 (4) below 6000 | 0 mismatches. This checks the arithmetic reduction only, not the clock geometry. |
| Re-derived by hand | (17) (p≥3UV−1, e/(4UV)≤1/(2a)); §7.3 inequality chain and the s≤18ηa case split; (8) count; §9 child/gap ratios D and (D+1)/(D−1) under C/(1−ρx)² charts; §12: Burgess exponent −0.023125, Taylor error p^{−0.089}, (27) relations, 4(v−1)w<q from 2η<ρ, (25), §9 hypotheses (14) and (15) at n=2t, c=2w; §10.1 inclusion of 4s²/p in (12). |

## 3. Required fixes

1. **§10 / Thm 10.1 first bullet: undeclared input (local, label and scope).** This is the only substantive fix.
   - The common-winding claim at line 387 uses `SPLICE` §11 bullet 2. That bullet is stated "with the §7.1 inputs", and `SPLICE` §7.1 takes `FLOW` §§2–8 (the robust, slit-removed version of the 1/4 bound) "as stated, not as reviewed".
   - UNWIND §4 explicitly proves only the whole-graph version: "no robustness under removing slits is needed".
   - So the positive clause of Thm 10.1 currently rests on unreviewed `FLOW` §§2–8, not on UNWIND §§1–5. The parenthetical "possible by strictness of the pressure input here" misattributes it.
   - **Fix:** add `SPLICE` §§7.1,11 and `FLOW` §§2–8,13 to the Thm 10.1 header and to the §0 Label. Alternatively, add a short UNWIND-internal robustness lemma. My reading is that this is routine: (2)–(6) are applied to the original measure, and only the "unused available outflow ≫P" step in §5 needs the removed mass ≤ c·A ≪ P.
   - The lemma should cover three points: whole slits removed from middles only; anchor lists of size (p/q²)^δ (§4 currently assumes A=p^δ with δ≥4/5); and avoiding the base-label f edges.
   - The negative clause is unaffected.
2. **§1.3 line 65 (cosmetic).** "first side" is undefined. Say "the low side {D₀≤j} of the cut". At line 71, state that the mean-zero bound is on the full label set and that |J| ≤ N₀/2 ≤ N/2.
3. **§1.3 line 73 (exposition).** The claim that a narrow cell's K-compact sides lie on the pair's lines is justified only by same-tessellation separation. Add one sentence: an opposite-tessellation slit entering the O(σ) strip through ℓ_f inside the compact part cannot cross ℓ_g, so it comes within O(σ) of ℓ_g there, which contradicts uniform separation.
4. **§4 line 163 (cosmetic).** Replace "before the median of the selected anchor count" with "while the side selected by (2) at J_i (minority of retained J_i-anchors) is the low side". Also state that there is one switch per hierarchy index, so at most m+1 switches overall (§13 says this; §4 should too).
5. **§4 (cosmetic).** State the order of constants once: ε → m → for each i (K_i → R_i → D_i → J_i → l, η_i, ball → K_{i+1}) → c′. Note that σ=p^{−(1−δ)/4} eventually lies below every smallness threshold. In (1), write O_{K,ε}.
6. **Notation (cosmetic).** σ means the cutoff in §§1–4 but the pressure exponent in §10.1. D, P and r are also overloaded across §§2/6/7/9/12. Rename σ in §10.1.
7. **STATUS hygiene.** `FLOW` claims the same p^{1/23} by a different cutoff accounting.
   - On promotion, replace the WINDSEMI §19 row with one row that cites UNWIND §§1–5 as the reviewed proof, keeping the 18/23 supply.
   - `FLOW` should not be cited as a proof until it has its own review.
   - Keep "ineffective" and "not winding one" in the row.

## 4. Scope

- **§0 Scope.** Accurate: odd winding, ineffective, no Type II or ES claim.
- **F1–F4 screens.** Consistent: 131≡3 (4), 241 and 409 match the tuples above, and 4545 has no tuple.
- **§§6–7, 10–12.** These are correctly labelled as scoped barriers or sharp tests, not forcing results:
  - §6 excludes only invariant *individual* classes.
  - §7 constrains only the O-fans.
  - §10's negative part holds on selected primes only.
  - §12 explicitly does not reach the endpoint atom w=w₀.
- **WAVES z120 lines.** They match the note.

## 5. Residual uncertainty and skipped parts

- **Inherited inputs taken as interfaces, not re-proved:** the `MINWIND` §8 lattice core and its compactness/genericity lemmas, the `EISEN` §8 multiplicities, the `EISEN` §11 anchor construction with the alphabet enlarged to 2800 (bounded digits and runs; I checked this extension qualitatively), the `WINDSEMI` §19.7 prefix separation, and Bourgain–Gamburd.
- **"Generic perturbation" and "bounded multiplicity by local finiteness" steps in §§1.3 and 3:** accepted by reading.
- **§11:** read only. I did not audit the `STEER`/`W79`/`POINTWISE_OMEGA13` interfaces, (19)–(22), or the box sums (24) beyond exponent sanity, hence **UNCHECKED**.
- **§9:** the gap-lemma/parity irrationality argument and the "back to the surface" ray reading were checked by reading, not line by line against `EISEN` §11 Step 3 or `SPLICE` §6.1.
- **§7.1:** I independently verified the crossing level P=Y/X and ad+bc=p for the O-clock. The cell-rectangle claim was checked by reading.
- **Not read:** `FLOW` (by instruction) and the external manuscripts (not needed).
