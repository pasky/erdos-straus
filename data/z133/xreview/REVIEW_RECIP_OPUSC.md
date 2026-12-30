# Hostile cross-lab review: z133 RECIP at `25faefed9` (Opus, round C)

Target: `notes/z133/RECIP.md` at `25faefed9`, i.e. the diff `36690c90e..25faefed9`
(commits `b97d1ff82`, `25faefed9`). This is the only file changed; no scripts or data were added.
Reviewer: Claude Opus (side agent z133-rrecipc). Independent of the Astra author.
Focus as requested: the new §6 (signed switch (SD₀) at CROWD/MOMENT scales), with its frequencies and exponents, plus
the §0/§2/§3 edits in `b97d1ff82`.

**Verdict: ACCEPT-WITH-FIXES** (minor, form and pinning; no mathematical error found).
No CLAIMED proof. No major flaw. **Triage NULL** (agree). **STATUS delta none** (agree).

## 1. Coverage

**Checked line by line:**
* §0 as of `25faefed9`: Result, Label, Scope, Review and the new F1 screen. I hand-checked the Jacobi computation of F1.
* §2: the new Parseval baseline sentence.
* §3: the two new sentences, i.e. the sufficient criterion for (RL) and the "necessary for failure" direction.
* §4: (8), (9), (10), the switch identity, the diagonal and repeated-prime costs, the Markov/mesh step, and the
  rough-q variant.
* §4.1: the Salié identity (11), the Bessel scale `Q^{9+o(1)}`, and the coherent-model counterexample. I hand-checked
  the Ramanujan-sum off-diagonal and the moment size.
* §6: (12), the transfer of (9) to `(U,D₀,Z)`, (SD₀), the composite switch including the j-divisibility, `(t,N)=1`,
  `|t|`, the `exp(O(w²))` d-count, the Markov/list deduction of (RL₀), the harmonic-mass and miss-probability claims, and
  the reconstruction under the largest-eligible rule.

**Checked at the interface level only:**
* CROWD `f3b1a1c2e` §§2–4, (6), (7) and (RL₀).
* MOMENT `1caa8dd6e` §§5–6.1–6.2. I checked their use of the largest prime l, the interval cuts, (5), the BT upper
  bound, and their independence from the choice of l.

**Not checked:**
* §5 steps 1–4: the MESH/SMOOTH/SIDESTEP/QUADRATIC adaptations.
* The REFRESH `d1473cfc5` §4 forward variance and spacing, beyond the point in F4 below.
* SMOOTH §4 signed comparisons.
* The GRH/Hughes inputs.
* §1 and §2 proofs. These were already checked by REVIEW_RECIP_OPUS; I did not redo them.
* Literature and priority.
* Whether (SD) or (SD₀) is true. There is no evidence either way beyond the heuristic below.

## 2. Replay (independent)

Scratch: `mktemp -d` (`/tmp/tmp.xV5gwgTJwR`), `ulimit -v 1000000`, one process, `timeout 45`, run via `uv`. The script
`sw.py` lives in the scratch directory and is not committed.

**Composite switch identity of §6.** I used small composite d (33, 35, 65, 77, 105), `A∈{1,4,8,9}`, `y mod A`,
frequencies `j∈{1,2,6,10,12}` (including j sharing a prime with d, e.g. `j=10, d=65`), five split primes `ℓ∈[17,140)`
for `−4pg` with `p≈10^4` and `g∈{1,3,5}`, and `k=2`.
* Left side: the distinct-tuple part of `∑_{z mod d} |∑_ℓ b_{dℓ} e_d(j z·inv(Aℓ))|^{2k}`, with
  `b_{dℓ}=e_A(jy·inv(dℓ))∑_r e_ℓ(j r·inv(dA))`.
* Right side: `∑_{tuples} [d | jH_*]·d·∑_ξ e_{AN}(tξ)`, with `t=jH_*/d` and ξ by CRT.
* Result: 12 cases, of which 4 have nonzero values (up to |·|≈2167). The maximum difference is `1.0e−12`. The
  assertion `(t,N)=1` held throughout.

This confirms that the signed switch is exact "without an extra j" for composite d, and that `d | jH_*` (not `d | H_*`)
is the right orthogonality condition. It is a toy check of the identity only, not evidence about (SD₀).

## 3. Line-by-line findings

### §6 exponents and frequencies (requested focus): all verified

| claim | check | ok |
|---|---|---|
| `UD₀∈[X/Z,XZ]` | `m=qH≍X_{i−1}S/B`. `B≤Z^{.01}`, `S=L^{O(1)}`, `X/X_{i−1}=exp(o(σ_i))` | ✓ |
| `log U≥L e^{−2w^.98}` | The last block starts at `log log=w−w^.98−hw`, with `hw≈w^.9` | ✓ |
| (9) for `(U,D₀,Z)` | `log D₀/log U={log X/log U}−1+O(log Z/log U)`. The error ratio is `e^{−6w^.98}`. So `U^k/D₀∈[U^{.16−o(1)},U^{.20+o(1)}]⊂[U^{.14},U^{.22}]` | ✓ |
| `k log Z=o(log U)` | `k≤.05e^{2w^.98}(1+o(1))`, so `k log Z≤.05L e^{−6w^.98}` against `log U≥L e^{−2w^.98}`. Ratio `e^{−4w^.98}`; even `520k log Z=o(log U)` | ✓ |
| `k log k=o(log U)` | `exp(2w^.98)w` against `exp(w−2w^.98)` | ✓ |
| fractional part stable on `(U,2U]` | `Δu≈.05L log2/(log U)²≤.05e^{4w^.98}/L→0` | ✓ |
| `(t,N)=1` | `ℓ_i∤H_*`, and `ℓ_i>Y≫Z^{260}≥j`, so `ℓ_i∤j` | ✓ |
| `0<|t|≤D₀U^{−.49}` | `|t|≤j·2k4^kU^{2k−1}/D₀≤D₀U^{−.6+o(1)}`, using `U^{2k}≤D₀²U^{.40+o(1)}` and `j=U^{o(1)}` | ✓ (slack) |
| j may share primes with d | High primes go down to `exp(L e^{−10w^.98})`, which is below `Z^{260}=exp(260L e^{−8w^.98})`, so this genuinely occurs. The note correctly uses `d|jH_*` | ✓ |
| d-count `exp(O(w²))` | d is squarefree, with q plus `O(w^.98)` high primes chosen from the `O(L)` prime factors of `jH_*` | ✓ |
| diagonal | `D₀²4^k k!(2U)^k≤D₀U^{2k−.16+o(1)}`. Repeats: `D₀U^{2k−1+o(1)}` | ✓ |
| (SD₀)⇒(RL₀) | `∑_d|𝔈_d|≤D₀U^{−δ′+o(1)}` (Markov, `Z^{530}(2Z^{260})^{2k}=U^{o(1)}`), and `U^{δ′}≫Z^{120}` since `log U/log Z≥e^{6w^.98}` | ✓ |
| .04 harmonic mass | The last block spans `exp(hw)` in log U, so u spans many unit periods from `u_min≈.05e^{w^.98}`. The `du/u` error is `O(1/u_min)` | ✓ |
| miss probability | `e_j(non-elig)/e_j(all)≈.96^j`. The distinctness correction is `j²∑_{l>Y}l^{−2}→0`. With `j≈hw`, this gives `exp(−Ω(w^.9))` | ✓ |
| reconstruction | `(d,ℓ)→m=dℓ→q` (largest prime) `→H`. Largest eligible means ℓ > the eligible primes of d: an interval in each eligible dyad, handled by prefix differences on the mesh | ✓ |
| superset of carriers | Each d contributes a nonnegative moment, so enlarging the carrier set only weakens (SD₀)'s use | ✓ |

### §4 / §4.1 (re-checked, since now listed PROVED)

* **The T change to `exp(L e^{−1.9w^.98})` is necessary, not cosmetic.** With the original T one gets
  `k log T/log M≈.05e^{.7w^.98}→∞`, and (9) would fail. With the new T the ratio is `e^{−.3w^.98}`. A and K are still
  ≤T, since `P≤exp(wL e^{−2w^.98})`. The note handles this correctly. ✓
* **Rough q.** `Z₀=X^{1/w²}` exceeds `T^{260}`, `Y²` and `h`. So m, A and h are units, and the orthogonality and the
  `exp(O(w²))` divisor count hold. ✓
* **Salié identity (11).** It holds because `G(d;N)=(d/N)τ_N` for odd squarefree N (multiplicativity of Gauss sums),
  and nonunit d vanish because β is a unit. The scale `√(pg)h|t|/N≤2k√(pg)h/(MQ)=Q^{9+o(1)}`. ✓
* **Coherent model.** By reciprocity `e_q(m̄)e_m(q̄)=e(1/(qm))`. Over a period mm′ the off-diagonal sum equals
  `c_m(−2)c_{m′}(2)=1`, which gives the `B²(Q/M²+M²)` bound. `(B/2)^{2k}=M^{2k−o(1)}` by `k log log M=o(log M)`. So
  (SD) indeed fails with roots ±1. ✓ The scoping sentence ("eliminates the displayed resonance, not arbitrary
  correlations") is accurate.

### §2 / §3 edits (`b97d1ff82`)

* **Parseval baseline.** Distinct `m<q` give distinct `m̄ mod q`, so `∑_z|·|²=q∑|b|²≤4qM`. The threshold
  `(MT^{−260}/2)²` then gives `|𝔈_q|≤qT^{O(1)}/M=qY^{−1+o(1)}`, since `log T/log Y=e^{−.1w^.98}`. ✓
* **Sufficient criterion for (RL).** `T^{265}·T^{262}·QM²T^{−1500}·4T^{520}/M²=O(QT^{−453})≤QT^{−120}`. ✓
* **Converse.** A failure exceeding `QMT^{−100}` forces `≫QT^{−101}` bad q, by the `≤2T·O(M)` cost per bad q. ✓ The
  logical direction is now stated correctly, resolving the earlier review's F2.

### §0

* **F1 screen.** `(−a²g/n)=(−1/n)(g/n)=−1·(+1)`. Here `n≡3 (4)`, and since `n≡−1 (g)` reciprocity gives
  `(g/n)=(−1)^{(g−1)/2}(−1/g)=1`. ✓ (This is for odd g; the note says "odd g".)
* **Label and Scope.** They are honest. Both (SD) and (SD₀) are explicitly open, and "both hypotheses open" is in
  bold. There is no overclaim anywhere.

### Plausible failure points stressed, none fatal

1. **j not invertible at d.** Handled; see the table and the replay.
2. **Coherent obstruction for (SD₀).** §4.1's obstruction is stated for (SD) only. The same reciprocity resonance at
   z=1 applies to composite carriers. So (SD₀) is equally false for arbitrary root assignments and must use the actual
   roots. The note does not say this for §6 (fix F6).
3. **Forward variance under eligibility.** See F4. This is not an error, but the wording "intersection upper bounds can
   drop it" could be misread as permitting a variance computed by dropping the restriction in the pair term. That
   would leave a relative variance of `≈exp(−Ω(w^.9))`. This need not fit an exception budget at scale
   `exp(−Ω(d_{i−1}))`.
4. **Stale pins.** MOMENT §5's Hölder/selection step was revised at `a7692376a`, after two Opus audits ("selected
   multiplicity `K_sel≤K`", support counted per pair). RECIP §6 pins the pre-audit `1caa8dd6e`. CROWD §§1–6 are
   unchanged between `f3b1a1c2e` and `9ff965f4b` (which only adds §7).
5. **Heuristic plausibility of (SD₀).** Each term is a product of 2k factors `2cos(·)` with independent-looking
   phases, and the trivial size is `D₀U^{2k}ρ_c4^k`, with ρ_c the carrier density, which is `U^{−o(1)}`. Square-root
   heuristics predict a large saving. There is no structural obstruction at the actual roots that I can find (z=0 and
   small-rational translates are harmless by §4.1's last sentences). This is an Assessment only.

## 4. Required fixes (by location)

* **F1 (§0 Result).** The Result sentence describes only the extra-prime route. Add the §6 route: on the original
  CROWD/MOMENT scales, with no extra prime and an eligibility restriction, (SD₀) at the composite modulus d would
  imply (RL₀) on eligible dyads. It is now arguably the more relevant conditional statement.
* **F2 (§0 Label).** Name the §6 implication "(SD₀) ⇒ (RL₀) on the eligible dyads" as PROVED (an unconditional
  implication, exactly like the §4 switch). Name MOMENT §6's remaining inputs explicitly, or point to the exact line of
  its §0, rather than "as specified there".
* **F3 (§6, after (SD₀)).** State that the lists 𝔈_d are redefined as the union over the **eligible** ℓ-dyads only,
  with mesh prefixes. State that CROWD (6) and (7) hold for them verbatim, since they are a sub-family of the parameter
  choices. Say that "(RL₀)" from here on refers to these lists, not to CROWD's all-last-block lists.
* **F4 (§6 first bullet).** Say explicitly that the centered forward second moments carry the eligibility weight in
  **both** the pair term and the product of means. Say that the restriction is dropped only in uncentered upper bounds
  (intersection counts).
* **F5 (§6 header, §0).** Re-pin MOMENT to `a7692376a`, or confirm that its §5 Hölder/selection revision does not
  affect the §6 use. Note that CROWD.md, MOMENT.md and REFRESH.md do not exist on this branch: the relative links are
  dead until those lanes merge, and the merge order must respect this.
* **F6 (§6, after "no root at d occurs").** Add one sentence saying that the §4.1 coherent-model obstruction applies
  verbatim to (SD₀) with composite carriers (the z=1 reciprocity resonance). So (SD₀), like (SD), cannot hold for
  arbitrary root assignments.
* **F7 (form, optional).** There are notation clashes:
  * H (the signed numerator in §4, the high part in §6);
  * j (frequency, quota);
  * U (the ℓ-dyad, the MOMENT extra product);
  * Z₀ (`X^{1/w²}` in RECIP §4 against `exp(L e^{−8w^.98})` in MOMENT §6).

  The first two are flagged in the text; the Z₀ clash is not. Rename RECIP §4's Z₀ (e.g. `Z_s`).

## 5. Triage

NULL (a conditional analytic reduction; the new hypotheses (SD) and (SD₀) are open). There are no STATUS or FRONTIER
edits. At most, a FRONTIER §6 or WAVES mention could note that the list-to-root gap is equivalent to a signed
Salié-kernel dual sum with no q-root, in both the prime and composite forms, and that it is false for coherent root
assignments.
