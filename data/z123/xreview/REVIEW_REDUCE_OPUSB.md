# REVIEW_REDUCE_OPUSB — hostile cross-lab review of `notes/z123/REDUCE.md` (§§3–5 and the FLOW transfer)

Reviewer: Claude Opus (Pi side agent `z123-rreduceb`), reviewing Astra-authored work. Object: `abb95db84:notes/z123/REDUCE.md`.
The lane diff `d9d8e4c6e..abb95db84` contains only that note: there are no scripts or data to replay.
Brief: a specialist audit of the §§3–5 anchor construction and the FLOW analytic inputs. I did not redo §§1–2.

**Verdict: ACCEPT-WITH-FIXES** for Theorem B (§§3–5) and for the descent as a deduction from A and B. The fixes are
about form and scope. I found no mathematical error in §§3–5. **Triage: downgrade from RECORD** (see §5). No proof of ES
is claimed and none is implied.

## 1. Coverage

| item | how checked | result |
|---|---|---|
| (8): `g=a−H/(w−a)`, `H=p/K²`, fixed point `a+i√H` | by hand, and numerically at random points for 3 primes ~1e9–1e13 | correct |
| §3 first piece: Re w increases, Im w ≍ √H | by hand (`Re w=a+Hu/(u²+H)`) | correct |
| §3 second piece: formulas, monotonicity, `Im w ≫ L`, end `Re w=a+H/d+O_L(1/H)` | by hand, and numerically (`L=40`, the band `[L/H,2L/H]`) | correct, with `Im w ≥ L/25(1−o(1))`; see fix R3 |
| reading directions (f reads `A⁻¹` going right in w; g reads `B,B` going left, then positive syllables) | compared against MINWIND §8.2 (left in w₀ ⇔ right multiplication by A) and EISEN §11 Step 3 plus reflection | consistent: all crossings are backward, so the reversed arm is directed |
| "two B's": a∈(−1,1) to y∈(−4,−3) crosses exactly the verticals at −1 and −3 | by hand | correct |
| distinct j values, j∈(0,p), downstairs distinctness via the row line `[−h:−K]`, `p∤K` | by hand: the spacing C/H in x becomes ≥C/25 in H/d; `(c,d)A^{−j}=(c−2jd,d)` | correct |
| clearance band in g, uniform in x and in M | by hand (`t/((cx+d)²+c²t²)` bounded); the limiting-geodesic step accepted by reading, as in MINWIND §8.2 | correct; it depends only on x and t, not on M |
| (9), both equalities | by hand: `uU+vh=up/K+h(ua+v)`, so `V₁=√H u+aV₂−2jV₂`, then `2j−a=H/d+O(1)` and `d−a=−y` | correct |
| no bounded row with `V₂=o(1)` | by hand: `ud=(ua+v)−(uy+v)` gives `u=o(√H)`, so bad approximation of `y=x−4` applies | correct (fix R4: write out the difference) |
| lattice compactness for growing H | numerically: Gauss-reduced shortest row of `p^{−1/2}ℤ²(−M)A^{−j−i}`, i≤5, for 3 badly approximable x, H from 8e6 to 1e12 | shortest row ≥0.236; min \|V₂\| among rows ≤3 is ≥0.065. Consistent with (9) |
| MINWIND §8.1–3 conditions 1–3, constant order (l, J₀, then L, compacts, η, R, ρ, ε) | by reading against MINWIND §8.1–2 | correct; L depends only on J₀ and an absolute clearance |
| uniformity in the cell | by reading every limit argument | each uses only H→∞, a∈(−1,1), d∈(2,5) and the fixed bad-approximation constant, so the constants depend on θ, B₀ only, as claimed |
| FLOW §§3–8 independent of the anchor families except through (6) | by reading FLOW §5 (weak anchors on all labels), §8.3 (retained labels η/√R) and §8.4 | correct |
| FLOW size hypotheses with `d₀` in place of δ | `A<p^{.2}` ⇔ `d₀>1/5`; `E′/T=c^{−3}p^{d₀−3ε}`; `p^{1+ε}/T⁴=o(p^{d₀})`; §8.2 needs `√p/A²≥1`; §8.5 needs `ε<(1−d₀)/1000` | all hold for `d₀>.2974`; the binding constraint is `d₀>1/5`, i.e. `θ<0.3789` |
| exponents | exact fractions | `δ_.32=.29739`, `σ_.32=.175652<.176`, `.18>.176`; θ=0 gives 1/23 and 18/23 |
| pressure input (FLOW §13 / UNWIND) | independent float replay of both tangent sums; exact `Fraction` check of `ψ′(t)=36/(b+ct)²` on 812 blocks at three t values; direct sums | L=1.0031704, R=1.0035325, above FLOW's rounded-down 1.00260516 and 1.00308545; 0 mismatches; Σψ′^{19/23} = 1.00825, 1.00330, 1.02073 at t=0, 1/14, 1/5 |
| §1 descent algebra (not in my brief, cheap) | by hand | `det N=p`; `Q≡3 (4)` from `2QU=a²+p`; off-diagonal even and below Q; `U=K` excluded. Correct |
| consistency of A and B across the involution (4) | by hand: `Q_N=K_M`; if `Q_M≤p^{.32}` then `|h|≳p^{.68}/2`, so `K_M` is large | A and B cannot both act on M and on N. Consistent with the note's "does not act again" |
| §6 GRH existence (not in my brief) | by hand | the character expansion, the size `(log p)^5`, the reciprocity sign and `U≡3 (4)` are all correct |

**Not checked:** §2, i.e. (2), (5)–(7) and the run/continuant counting behind (2). The descent depends on (2) **in full**.
I also did not check MINWIND §8.1 (Bourgain–Gamburd), FLOW §§3–8 internally beyond the anchor-independence reading, or the
limiting-geodesic clearance lemma beyond reading. I computed no dual graph and no `r_M`. That is impossible anyway with
ineffective constants: neither the descent nor B can be falsified at any explicit prime.

Replay commands (each under 15 s, under 1 GB, one process): `ulimit -v 900000; timeout 85 uv run --offline --no-project
python -B <script>`. The scripts were run from `/tmp/rreduce_opusb/{chk,pr,conj2}.py` and are not committed; they are
summarized in the table above.

## 2. Substance: §§3–5 line by line

**§3 anchors.**
* The arm is genuinely backward on both tapes. f reads only `A⁻¹`, because `Im w ≥ (L/d²)(1−o(1)) > 1` once `L>25`.
* g reads `B²` followed by the reflected EISEN itinerary towards x, which has positive syllables and `O(log H)` switches.
  So the reversed arm is a directed path with `O(log p)` switches and no common slit.
* The shift `j→j+i` costs `O(J₀/L)` hyperbolic length at f height ≍L. The clearance is independent of L, so the order of
  constants is legitimate.

**§4 retention.**
* (9) is exactly right. The lattice is independent of the g chart Y because `ℤ²DX=ℤ²YM=ℤ²M`.
* Bad approximation of y with `|u|=o(√H)` is precisely the input needed.
* The condition-3 shift argument is MINWIND §8.2 verbatim: at most two rational directions, none horizontal, an injective
  shift orbit.
* The thinning to disjoint labels is correct: take N/2 labels from list 1, then at least N/2 survivors in list 2.

**§5 transfer.**
* "Substantial cut" now means: at least half the forward anchors inside, at least half the new anchors outside.
* Expansion is applied to the smaller side of S, which contains at least half of one list. So the count `≫p^{d₀}` is
  governed by `min(p^δ,(p/K²)^δ)`: the loss from K is **one-sided**, and it is handled correctly by truncating both lists
  to size `≍p^{d₀}`.
* Every new anchor V has `D(V) ≥ D(M_lift)−O(log p)`, so the cuts `S_j` with `C log p≤j≤D(M_lift)−C log p` exclude the
  new anchors.
* (14) is anchor-independent. With `b=64` the loss is `p^{(1−d₀)/4+67ε}`, exactly as stated.
* The residual-flow argument of FLOW §7 needs nothing about the sink beyond (6).
* Prefix-freeness comes only from the forward arms (WINDSEMI §19.7). The words `Y Xᵀ` carry it, because all original g
  letters have one sign (`Aᵀ=B⁻¹`, `Bᵀ=A⁻¹`).
* Oddness follows from negative definiteness of `Y M Yᵀ` (THREE §8). The join at M merges runs: X ends in A and `Yᵀ`
  starts with `(B⁻¹)ᵀ=A`.
* So B holds relative to the cited inputs, with the stated uniformity.

**Challenges I tried that do not break it.**
1. *Does the Cantor count at scale 1/H survive small H?* We have `H≥p^{.36−o(1)}→∞`, which is all that is used.
2. *Is the lift prescription consistent with the star?* Downstairs M is Fricke-fixed, so `J J*` is a based return.
   Its cover lift ends at O₋ by oddness, whichever lift J ends at.
3. *Hidden use of δ>9/11 or δ₁>1/2 in FLOW?* Those thresholds appear only in §§10, 17 and 18 (the masks). They are
   absent here.
4. *Long arms with O(H) edges?* Only the middles are flow-counted. The arms cost switches, not edges, and no
   disjointness is claimed for them.

## 3. Form and scope: required fixes, by location

* **R1 (§0 Result, first sentence).** "has strictly larger minimum than its … neighbor" must read "has strictly larger
  `r_M` (minimum odd winding of `J J*` over directed `J:O→M`)". As written, a reader of the Result line alone can take
  it as the global or symmetric minimum. The Scope line corrects this, but the Result line is what gets quoted.
* **R2 (§0 Result, second sentence).** Add "for sufficiently large p (ineffective; constants depending on the
  polylog exponent)". Also state that the existence of such a cell is the only GRH-dependent part. That part is already
  in sentence 3, but the subject "Every prescribed … cell" hides that at a given p the set may be empty.
* **R3 (§3, second piece).** State `L>25` (or `L/d²>1`) explicitly. That is what makes f cross only verticals; "≫L" alone
  does not.
* **R4 (§4, after (9)).** Write the step `u d=(ua+v)−(uy+v)` that gives `u=o(√H)`, and the use of `U=(p+h²)/K` in the
  first equality of (9). Both are one clause each. At present these are the only non-obvious lines.
* **R5 (§5).** Rename `Q′` (it collides with the corner parameter Q of (2)–(4)). State the binding hypothesis as
  "`d₀>1/5` (so `A<p^{.2}` in FLOW §§5, 8.2), plus `ε<(1−d₀)/1000` of FLOW §8.5".
* **R6 (§0 Label).** Credit the pressure input as "UNWIND §4 pressure, replayed in FLOW §13", as FLOW §13 itself does. Do
  not cite FLOW §13 alone.
* **R7 (§0 Triage and STATUS delta).** See §5. The proposed §1B sentence must say "rel. Dirichlet GRH for existence"
  **before** the exponents. It should also note that symmetric cost one is exactly `II₁`, which already fails at 13, 37,
  97, …, so this family cannot reach winding one at every prime.

## 4. Debate points (no fix required, but the author should consider them)

* **The "descent" is A and B placed side by side across an involution.** (4) is essentially involutive: `Q_N=K_M`, and
  applying (4) to N returns M up to the sign of h. So the theorem says that, of the two cells in a dyadic pair, the
  near-corner one has the larger doubled minimum. It is a correct comparison, but the title overstates it as an operation
  that "lowers the minimum". It cannot iterate, and at fixed p it never reaches below `r_sym`. The note says this in §1
  and §6; the title should not suggest more.
* **Unconditional scope.** B applies to every cell with `K≤p^θ`, `θ<0.379`. An **unconditional** small-K cell would
  therefore make the symmetric supply unconditional at weaker exponents `σ_θ`. That needs a prime `q≡3 (4)` with
  `(q/p)=−1`, `q≤p^θ` (composite K reduces to this). Bounds of Burgess/Linnik–Vinogradov type for the least prime in
  such a coset might give it; I did not check the literature. Worth one line in §6 as an open item. As stated, the
  unconditional content is only "given the cell".
* **Falsifiability.** All of A, B and the descent are "for sufficiently large p" with ineffective constants, so no
  finite control can test them. The F-screens test only §2's exact criterion (7). The note should say explicitly that §§3–5
  have no numerical control.

## 5. Triage recommendation

* **B (§§3–5): a PROVED property extension rel. the z120 inputs. The existence of a polylogarithmic cell is rel.
  Dirichlet GRH.** It adds Fricke symmetry and a prescribed midpoint at the **same** exponents 1/23 and 18/23. That is not
  an improved bound, so under AGENTS §3 it is not a RECORD. At most it is a half-line clause in the existing §1B
  odd-winding item, with "cross-review owed" until a second review and the GRH qualifier first. A strong number theorist
  reading only STATUS would miss nothing essential without it.
* **Descent (§1): NULL / BARRIER-SCOPED.** Record it in WAVES. If anywhere else, it belongs as a one-line FRONTIER §6
  note: "fixed-cell symmetric descent does not iterate; symmetric cost one = `II₁` has prime zeros".
* No REFUTATION of any master-file item. No CLAIMED proof.

## 6. Summary

§§3–5 are correct relative to THREE §8, EISEN §11, MINWIND §8, WINDSEMI §19 and FLOW §§2–8,13. I checked them line by
line:
* the chart algebra (8) and (9), checked by hand and numerically;
* the backward reading;
* the uniformity in the cell;
* the one-sided anchor loss;
* the FLOW size hypotheses (binding: `d₀>1/5`);
* the pressure sums, replayed independently.

Fixes R1–R7 concern wording, labels and scope only. The descent's validity rests on §2's (2), which I did not audit.
