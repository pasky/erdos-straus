# REVIEW_CROWD_OPUSC — hostile cross-lab review of z133 CROWD at `9ff965f4b`

Reviewer: Claude Opus (side agent z133-rcrowdc), reviewing Astra-authored work. Internal review only, not refereed.
Object: `git show 9ff965f4b:notes/z133/CROWD.md`. Focus is the diff `36c72072c..9ff965f4b` (commits `f3b1a1c2e`, `9ff965f4b`:
new §6 "Thin the supply", new §7 "simultaneous exceptional-root test", and the §0 Result/Label rewrite). This diff touches only the
lane note. It adds no scripts or data. The work is read jointly with MOMENT at `b5074d9cb` §6, which is unchanged at `1caa8dd6e`
(I checked the diff), and MOMENT `1caa8dd6e` §7 ((HL) and §7.3).

**Verdict: ACCEPT-WITH-FIXES.** There is no CLAIMED proof and no major flaw. Triage NULL (a conditional analytic handoff), STATUS delta
none: both agreed. §§6–7 are a correct relocation and weakening of the open exceptional-root hypothesis. They contain no saving on it,
which the note itself says.

## 1. What I checked, line by line

### 1.1 §6 normalization: (9) vs (10) — CORRECT
* **Supply (9).** By REFRESH (8) at i−1 there are `≥(X₋/D)exp(−wI−C₁T_{i−1})` parents. Each has `S m̄ w^{−O(1)}` offers. Here
  `S m̄=(2^{d_{i−1}}/E)exp(−B_i−σ_i+O(w^.98))` is from the REFRESH §4 bullet: S has the exact factor `exp(−σ_i)`, and the one-label log
  mean is `−J log2−B_i+O(w^.98)`. The lower sieve loses only the factor `1/log S`, which is `w^{O(1)}`. Chebyshev exceptions are
  `≪π w^{O(1)}/(S m̄)·(X₋/D)`. That is `≤(X₋/D)exp(−wI−Ω(d_{i−1}))` and fits REFRESH (9), since `d_{i−1}≫σ_i` and `w^.6≪d_{i−1}`.
  Spacing costs half by Markov, with no σ loss. Pigeonholing over the `2^{d_{i−1}}` keys and the two `exp(−T_{i−1})` cuts then give (9)
  with deficit `(C₁+2+o(1))T_{i−1}`. So the sharpening of REFRESH (10) from `−O(σ_i)` to `−σ_i−O(w^.98)` is legitimate. The `O(σ_i)`
  there was loose bookkeeping. The same check holds for SMOOTH (8) on the fixed-length schedule (`σ_i=w^{(α_{i−1}+α_i)/2}`,
  `w^{α_{i−1}}=o(σ_i)`, SMOOTH §0 (4)).
* **Bad-cell bound (10).** I recomputed it. Records are at most offers (one c per offer), and offers are given by `(B,s,d,l)` with
  `Bdl≡−1 (4Ds)`.
  * BT over primes `l≍X₋S/(dB)` with `log l≥L e^{−2w^.98}` gives `X₋S e^{O(w^.98)}/(dBLφ(K′))`.
  * The single-row (4) weight is `exp(−wI+O(T_{i−1}))/φ(4Ds)`. d is a unit mod K: its primes are q and high primes, and
    `(Pq,4Ds)=1` since `Pq=4bs−1` and `D|b`.
  * `∑_s1/φ(4Ds)≪w^{O(1)}/D`.
  * `∑_{B split}1/B=2^{−J+J_H}∑Λ(B)≤2^{−J}L e^{−B_i+O(w^.98)}`. Dropping the high factorials changes the log by O(w^.98), because
    `#high primes·O(1)=O(w^.98)`.

  The product is `X₋/(DE d)·exp(−wI−B_i−σ_i+O(T_{i−1}))`, as stated. X₋, D, E and the exact σ_i match (9).
* **Consequence.** The cuts are adversarial: they may keep exactly the bad offers. So the needed saving is `exp(−C T_{i−1})` with C
  larger than `C₁+2+C_high+O(1)`. That is exactly (RL₁). It is genuinely weaker than MOMENT `1caa8dd6e` (HL) (`exp(−A_i)`,
  `σ_i=o(A_i)`), because `T_{i−1}=σ_i/τ=o(σ_i)`. That paper needed A_i≫σ_i only because REFRESH (11) was stated with O(σ).
* **Constant circularity.** I checked that there is none. C₁ and the high-profile constant are reset by §5 / MOMENT §6.2 with the
  deletion costing ≤ half (log 2), which is independent of C. C is chosen afterwards.
* **Downstream deletions.** These are the MOMENT §§3,5–6 deletions, now compared against the sharper (9). Spot-checks: the sparse
  small-N deletion margin is `.3wδ_i≫σ_i`, and the `O(XL^{−20})` deletions are `exp(−20w)≪exp(−.39w−o(w))`. Both are still negligible.
  I did not re-audit every MOMENT §3 deletion.

### 1.2 §6 pruning of the inverse estimates — CORRECT
The mask `d∉ℬ_g` is a function of the cell (m=dl, with l the largest high prime). It is fixed before any signed expansion and is
independent of the low extra product U. So the MOMENT §6.1 (5) main term stays identical for all U, and Bonferroni is applied to the
masked population. The final BT upper bound drops the mask by positivity. The crowded (B₀) on good d has no exceptional error. This
matches MOMENT §7.2 exactly. Reclassifying sparse/crowded on the remaining cells is harmless, since no argument needs a fixed partition.

### 1.3 §7 composite-anchor list lemma — CORRECT (structure)
* The CRT phase factorisation holds. I replayed it numerically (2000 random cases, exact rationals).
* Zero-sum lemma for composite `a′`: a prime in exactly one of the 2k squarefree products contradicts the cleared relation mod that
  prime. So every union prime occurs ≥2 times, `union²≤∏a′_i≤(2U)^{2k}`, and the union is ≤(2U)^k. The assignment count
  `exp(O(kw log kw))` is right. Replay: all squarefree a′ in (60,120], k=2, 743 zero tuples. Two of them are **non-diagonal**
  (`1/70+1/105=1/78+1/91`), so the "multisets need not agree" remark matters. There were 0 lemma violations and max union/(2U)^k = 0.975.
  A second run on products of two primes from a 14-prime pool had 0 violations.
* Counting the d′ that divide a nonzero jN: `exp(O(w²))`, from subsets of size O(w) out of ≤O(L) primes. The costs `kw`, `kw log kw`
  and `w²` are all `L^{o(1)}·w^{O(1)}≪L e^{−6w^.98}`, with `k≪e^{2w^.98}`.
* The lists depend on d′ but not on z. They are unions over A, K, y, v, the a′-dyads and prefixes, so they are independent of U, B and
  s, as the pruning needs.
* `(d′,AK)=1`: V consists of high primes, while E's primes lie in (w²,2w²] and K's are low.

### 1.4 Intersection test (RL∩) — CORRECT, with one wording fix (F4)
* If `d∉ℬ∩_g`, then every root of `F_g` mod d (in particular `c mod d`, since `d|m|F_g(c)`) has some V|H′ with `c mod qV∉ℱ_{qV}`.
* The upper bound replaces the union indicator by `∑_V`. This is pointwise, with a nonnegative weight, before the even-order upper
  Bonferroni, so the per-V counts J_V(U) have main terms independent of U.
* The inflation is `≤2^{ω(H)}=e^{O(w^.98)}`. That is `o(T_*)` in (S) and is paid once per common m in the crowded moment (where it is
  even divided by n−1 after Hölder).
* The crowded main term with BT in q at fixed H and `∑_HΛ(H)≤e^{O(w^.98)}` fits (B₀) with huge room.
* The errors give the same `O(XZ^{−100})`: only good z are used, so there is no list-hit error.
* The inclusion `ℱ∩_d⊂𝔈_d` needs ℱ at `V=H′` (a′=l prime) to be the §4 list. See F4.

### 1.5 Prime-base alternative — CORRECT
If q is not bad (no root of F_g mod q in ℱ_q, with a′=H the whole high part), then V=1 witnesses every d=qH′. So
`ℬ∩_g⊂{qH′: q bad}`. Also `∑_{H′}1/H′≤exp(∑_{high}1/l)=e^{O(w^.98)}`, since the high log-log width is 9w^.98. Hence
`∑_{ℬ∩}1/d≤e^{−C′T_{i−1}+O(w^.98)}≤e^{−CT_{i−1}}` for `C′≥C+O(1)`, using `w^.98≤T_{i−1}`. As implications:
`RL₀⇒RL₁⇒RL∩` and `RL_q⇒RL∩`, while `RL₁` and `RL_q` are incomparable. The note words this correctly.

### 1.6 Backward selection jointly with MOMENT `1caa8dd6e` §7.3 — CORRECT AS SCOPED, inherits unchecked inputs
* Marking d only when **all** roots lie in ℱ∩_d, and choosing c with `c mod d` a root outside it, keeps the selected record inside the
  ∑_V upper sum.
* Grid count: fix the root at d, the orientation at l and the bands, and vary the J−J_H low orientations. This gives
  `≍e^{σ}(X_i/X₋)2^{−J_H}≥e^{.9σ}`, the same as MOMENT §7.3.
* **However,** this changes the quantifier of REFRESH §1's cut rule: there "choose just one admissible c" is adversarial, while here c
  is chosen by the constructor. The note says "This version does not allow adversarial c" only in the body (F5).
* I did **not** verify that the REFRESH/SMOOTH spacing deletion (MANY §5, `d_sp=⌊3σ⌋`) and the O(L^{−20}) grid-exception budget
  survive with c constrained to one residue mod d. Both CROWD and MOMENT §7.3 assert this rather than prove it.

## 2. Required fixes (by location)
* **F1 (§0 Label).** The §§6–7 handoff is CONDITIONAL on (RL₁), (RL∩) or (RL_q), all **open**.
  * State that it still rests on the REFRESH §4 forward inputs (INTERSECT (9), SIDESTEP (4), the z131 Hughes adaptation, Dirichlet
    GRH, unrefereed) and on MOMENT `b5074d9cb` §§1–6. At present these inputs appear only in the sentence about the §4 handoff.
  * Add the new §7 composite-anchor lemma to the PROVED list.
  * Lead with CONDITIONAL for the handoff parts.
* **F2 (§6 "Forward normalization").** Label it explicitly as a sharpening of REFRESH (10) / SMOOTH (8) and point to the exact bullet.
  Replace "the forward mean, variance and spacing inputs in §0" with "REFRESH §4 forward bullets". State that this sharpening is the
  **sole** reason why `exp(−CT_{i−1})` replaces (HL)'s `exp(−A_i)`. Add a one-line pointer in MOMENT §7, the lane's own note, saying
  that (HL) is superseded by CROWD (RL₁). This avoids two live hypotheses for the same use.
* **F3 (§6 (RL₁)).** Quantify C. Write "C≥C₀, where C₀ depends only on C₁ of REFRESH (8), the carried high-profile constant and
  absolute constants". Alternatively state (RL₁) "for every fixed C" as the clean target. Qualify "(RL₀) certainly implies it": this
  holds on the common d-population and lists. The optional enlargement to every `q∈[p^.049,p^.051]` is not covered by (RL₀) as stated
  in §4.
* **F4 (§7).** Change "on the shape in which only one last-block prime remains" to "at V=H′, i.e. a′=l prime". The §4 lists exist only
  for prime l. A composite a′ with a single last-block prime is a different shape, and `ℱ∩_d⊂𝔈_d` needs the V=H′ identification.
* **F5 (§0 Scope).** State that the "every root" variant of §7 assumes constructor-chosen c, unlike REFRESH §1's adversarial c. Also
  state that it inherits MOMENT §7.3's unproved claim that spacing and grid exceptions survive the root constraint.
* **F6 (form).** Equation labels collide in the same paragraphs:
  * CROWD (8), (9) and (10) against REFRESH (8)–(11), e.g. "the stated exception budget (9) in REFRESH" sits next to CROWD (9), and
    "The comparison (8)" is ambiguous in §6.
  * Symbols are heavily overloaded: B (low product / entropy B_i / hypothesis (B)), U (dyad / low extra product), A (EW / A(u) / A₀),
    K (modulus / K(c,q)), H (high part / H(R) / H_a), D₀ (dyad / MOMENT's low part).

  Prefix every cross-note reference with its note name, and rename at least U and A in §7.

## 3. Challenge and debate (Assessment, not verified)
* **What §§6–7 buy.** They lower the required saving: an `L^{−o(1)}` relative fraction of bad bases in place of `Z^{−120}`. They do not
  give any mechanism for the saving. (6) bounds lists over **all translates**, while the hypothesis concerns the 2^{O(w)} actual roots of
  one polynomial. The note's own "Remaining gap" and "Assessment" paragraphs are accurate. I see no hidden use of independence.
* **Framing.** Via reciprocity, a list test at d is a Weyl-sum statement on normalized roots `ν/(d a′)` of `x²≡−4pg`. These are
  equivalently Heegner forms of discriminant `−16pg` with leading coefficient `m≈p^{.05}≪|Δ|^{1/2}`, i.e. points at height ≈p^{.45},
  deep in the cusp. Two known families of results do not reach this regime: Hooley/DFI-type equidistribution of roots, which is for a
  fixed polynomial with moduli tending to infinity, and Duke-type equidistribution, which is for compact sets. I expect (RL_q) and
  (RL∩) to sit at or beyond strong-subconvexity difficulty. In their favour, the required saving is only a reciprocal mass `e^{−CT}`
  averaged over bases. Literature/priority check owed. Possible leads: large-sieve inequalities for roots of quadratic congruences, and
  Dunn–Kerr–Shparlinski–Zaharescu-type bilinear Weyl sums for modular square roots. I did not check these.
* **Falsifiers.** The hypotheses are asymptotic (w^.98 scales), so no numerical falsifier exists as stated, and the note is right not
  to claim one. A toy EVIDENCE probe would be possible: Weyl sums of roots of `x²≡−4p mod qa′` at `p~10^{12}`, with `a′` products of
  2–3 primes. It is not needed for acceptance.
* **Triage.** NULL is right. Optionally, the orchestrator can record (RL_q)/(RL∩) as the current weakest form of the CROWD/MOMENT list
  test wherever FRONTIER §7 mentions (RL₀). This is not a STATUS item.

## 4. Coverage
**Checked:**
* §§6–7 in full, against MOMENT `b5074d9cb` §6 / `1caa8dd6e` §7 and REFRESH `d1473cfc5` §§1–4 (forward bullets, (8)–(13)).
* The SMOOTH `64dabdfcc` scale display (4) and (8) for the fixed-length schedule.
* The §0 rewrite.
* Hand recomputation of (9), (10), the RL implications and the prime-base sum.
* Two replays: the CRT phase identity, and the composite zero-sum lemma including non-diagonal zeros. Scratch dir via `mktemp -d`,
  `uv`, ulimit 1–2 GB, <45 s each.

**Not checked:**
* CROWD §§1–5 beyond what §§6–7 use. These are pre-diff; I re-read (1)–(8) and §4's (6)–(7) only for interfaces.
* Every MOMENT §§3,5,6 deletion against the sharper (9). I only spot-checked margins.
* The REFRESH lower-sieve/variance internals: I took the `w^{O(1)}` loss and the variance bound as stated there.
* Spacing and grid exceptions under root-constrained c (F5).
* The full (6)-size estimate for composite anchors beyond its structure.
* QUADRATIC/SMOOTH matrix bounds, INTERSECT, SIDESTEP, Hughes and GRH inputs.
* Priority.
