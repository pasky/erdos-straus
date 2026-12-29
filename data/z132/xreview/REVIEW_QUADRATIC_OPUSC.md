# REVIEW — z132 QUADRATIC at `0943ee971` (hostile, cross-lab, Opus C)

Reviewer: Claude Opus 5.5 (Anthropic), reviewing GPT/Astra work. Internal only; not a referee report.
Object: `git show 0943ee971:notes/z132/QUADRATIC.md` (186 lines). The delta `040e3d049..0943ee971` touches only this note
(+96 lines: §§3–6 and the Assessment). It adds no scripts and no data. §§0–2 predate this delta (checkpoint `040e3d049`).
Compared against: SMOOTH at `2529f68c6`, which is identical to `notes/z132/SMOOTH.md` at `2bf51d878`/HEAD of this worktree.
I also checked one line of MESH at `471e59584` (the launch quota).

## Verdict

**ACCEPT-WITH-FIXES** (minor; all fixes are form, pinning and explicit quantifiers). I found **no substantive flaw** in
§§3–6. The conditional implication "(A)+(B), together with SMOOTH's other inputs, give SMOOTH's conditional theorem (1)"
holds at careful-sketch level. Both (A) and (B) follow from SMOOTH's (Q), so they are genuine weakenings of it. Neither is
proved, and the note says so.

**There is no CLAIMED proof of ES here, and no major flaw.** Nothing in this review needs to go to the parent ahead of the
report.

Triage: **NULL** for STATUS. I agree with the note. At export the note can optionally refine the FRONTIER §7 wording of the
SMOOTH (Q) subproblem, which at the moment is not in any master file. STATUS delta: none.

## Coverage

* **Line level:** §§3–6, including every displayed exponent, the diagonal/union logic and the Hölder step.
* **Line level for the moment argument:** the §2 grid lemma, i.e. the rank/column-space count, the Littlewood–Offord step,
  Markov and the Brun–Titchmarsh (BT) transfer.
* **Range level:** §1, i.e. that (A) and (B) follow from (Q), with the moduli and ranges against SMOOTH's Z and (5).
* **Interfaces only, not re-proved:** SMOOTH §3 (6) (the matrix count), §4 (7)–(8) (forward supply), (17), §5's resultant
  argument and §7's selection and lock (CHARGE §3).
* **Not checked:** MESH and MANY internals; INTERSECT (9) and SIDESTEP (4); GRH and Hughes inputs; literature and priority;
  the truth or plausibility of (A) or (B) beyond a toy screen; the §2 GRH asymptotic (2) beyond its error bookkeeping.

## 1. Main deductions checked

**§1, (Q) ⇒ (A) and (B).** Sum (Q) over the `Λ(W)·W` root classes modulo `EW` (`E` is coprime to W).
* For (A) the main terms cancel exactly. The remaining error is `O(L^{−999})·M(PU) ≤ exp(−w^.99) M(PU)`.
* For (B) the main term is bounded by BT.
* The moduli fit inside SMOOTH's Z: `log K ≤ 100 n w L/exp(w^.98) + O(w^1.1)` and `log R ≤ 2nwL/exp(w^.98)`, both `≪ log Z`.
* The dyads `Q≍XS/P` lie in the (Q) range by SMOOTH (5).
* Since `M(PU) ≥ p^{.05−o(1)}` throughout, (A) is never an "integer within ε<1 of a real" statement. I checked this because it
  would have made (A) false outright for small M.

**The ω(s) restriction.** The number of deleted s is at most `2^{−w^.7}·S log S = o(S/log S)`. SMOOTH §4 uses `∑I_s` and
absolute pairwise bounds, so deleting deterministic s keeps (7)–(8).

**§3 (3), checked line by line.**
* With `z_v ≥ 1`, the factors are ≥ 1. Truncating at `100lw` pairs removes nothing on the event (retained t) and only removes
  positive terms elsewhere. So the result is a valid majorant.
* Each term is a sum of single unit classes. Products of hits at one prime are intersections, which are empty for disjoint
  tags.
* The mean bound holds:
  * At a non-exceptional prime, `log E ≤ (z_v−1)·l·ρ_f(r)/(r−1)`.
  * The block-mass error `(100/h)·O(w^.4) = O(w^.5)`.
  * Dividing out gives `l·hw[(z−1) − t log z] = −l·hw𝒟(t)` for `t ≥ 1`.
  * At the exceptional primes, `O(n²L)·n z^n / L^{10⁹}` is negligible.
  * For `t_v<1` the loss is `O(lw/(hw)²)`.
* Distinct tags have no common complex root. Equal real parts `−1/P` force `P_a=P_b`, and then the imaginary parts force
  `s_a=s_b`. When `P_a=P_b` the difference is the constant `64pf(s_a²−s_b²)`, which no medium prime divides.
* The invariant `t_v ≥ 1−1/(hw)` holds at launch: MESH sets `j=⌊hw⌋` and uses Δ only for `W>0`, hence `t ≥ a`
  (`471e59584:notes/z131/MESH.md` lines 35, 64). At later steps the mandatory P gives `u_v ≥ a > 1`.

**§4 (4).** On regular u, every `u_v` lies in `[a, a+1+δ_i/(h(log w)²)] ⊂ [1,100/h]` and `|𝒟′| = O(log w)` there. So
`I(u) = (1−η)𝒟(a+1) + o(δ_i) = I₀ + (log 2+o(1))δ_i`, which is at least `I₀+.55δ_i` once `η = o(δ_i)`.

**§4 (5).**
* **Sign choice.** Take `ε_v = sign(u_v−a−1)`. Then
  `Z_ε ≥ w∑h|u_v−a−1| − O(w^.4) − o(1) > T`, since `wδ_i ≥ w^.99 ≫ w^.4`.
* **Expansion against (A).** In `Z^{2k}`, each prime that occurs d times becomes linear in `1_r`. The absolute coefficients
  times Λ are `≤ 2^{d+1}λ`. With the `(2k)^{2k}` partitions and `∑λ = O(w)`, the error is
  `M(P)·exp(−w^.99 + O(k log w))`. U has at most `2k = 2w^β < 2w^.99` primes, which is inside (A)'s range.
* **Model moment.** The cosh/Taylor argument at `θ = √(k/w) ≤ 1` gives `(C₁kw)^k`.
* **Markov ratio.** The ratio is `(O(w^{β−α_i}(log w)^4))^k = exp(−Ω(k log w))`, using `H(P) ≪ M(P)` from §2.
* **Summing over tags.** This uses (3) with `l=1`, `∑_s 1/φ(4Ds) ≪ w^{O(1)}/D` and SMOOTH (17).
* **Room.** `β > .98` beats `O(w^.98)`, and `k ≫ σ_i`, so deleting (5) leaves the supply intact.

**§5 (6)/(7).**
* **Weight.** `exp(−nwI(u)) ≤ exp(−nw·max(.3, I(y)))` holds because `a ≤ y_v ≤ u_v` and 𝒟 is increasing on `[1,∞)`. The
  floor `.3` needs regularity, and the note supplies it.
* **Multipliers.** `∑_{s≤S}(s,H)/s ≤ #{e|H : ω(e) ≤ w^.7}·(1+log S)` is correct; e must divide s. The divisor count is
  `exp(O(w^.7 log w))`.
* **Products.**
  * SMOOTH §3's bound `exp(O(w))·max(1, x^κ)` with `κ ≤ n` is at most `exp(O(w))·max(1, x^n)`, where
    `x = exp(w(Δ+h))/φ(D)`.
  * Multiplying by `exp(−nw·max(.3, I(y)))` and using `Δ(y) ≤ I(y)` gives `D^{−n}exp(O(w))`. The first term is absorbed by
    `.3nw ≫ n log D`.
  * Residue *ratios* instead of equalities are fine: a nonempty fibre is a coset of the kernel, so its proportion is still
    `≤ φ(D)^{−κ}`.
  * Shifted log centres keep the interval lengths.
  * Using a union with no zero columns only shrinks SMOOTH's count at `u = y`.
* **Errors.** `O(nw^.6) + w^1.05 + O(nw^.7 log w) + O(w) ⊂ O(nw^.96)` for `n = ⌈w^.1⌉`.
* **Easy ranges of (B).** `ER = p^{o(1)}` gives `H ≪ XΛ(R)/E ≤ L·φ(K)·M(R)`. The second easy range is BT with
  `KP = p^{o(1)}`.

**§6, the diagonal and union logic.**
* **Case `K < 2n` (the diagonal reserve).** Distinct c number at least `N/O(n)`. The step `X/(DE)·e^{−wI} ≥ (X/E)·e^{−wI′}`
  needs `w(I′−I) ≥ .55wδ_i − O(wδ_{i−1}) ≥ log D`, which holds since `log D = O(w^.991)` and `wδ_i ≥ w^.9925`.
* **Case `K ≥ 2n`.**
  * `K^n ≤ 2^n (K)_n` holds.
  * Hölder gives `supp ≥ (N^n / ∑K^n)^{1/(n−1)}`. Recomputing it, the powers of `X/E` sum to 1 and the powers of D cancel
    exactly.
  * The exponent is `−(n/(n−1))(wI′ + B_i + O(σ_i + w^.96))`.
  * The excess `wI′/(n−1) = O(w^.9)` and `w^.96` both fit `O(w^{α_i})`, since `α_i ≥ .985`.
* **Repeated tags** are excluded by `(K)_n`.
* **Selection.** The chosen c's form a subset, and (5) and (6) are proved for all tuples, so there is no selection
  conditioning.

**§2 grid lemma.**
* Rows outside the real span vanish, because Haar measure is invariant under translation by a real null vector.
* Each rank-k term is `≤ 2^m a^k`.
* The column-space count is `exp(O(m²))·2^{kJ}`.
* In the large-d case, `d ≥ 1000w/σ_i` gives `exp(−700w)`.
* In the small-d case some dependent row has `t ≥ k/d > C/1000` coefficients. Erdős–Littlewood–Offord then gives
  `4/√t < e^{−200}` per column.
* Markov costs `ε^{−m} ≤ e^{3w}`, and the union over `O(L⁶)` arcs then gives `L^{−20}`.
* The BT transfer to prime q modulo `K·P_med` is valid. The exceptions cost `L^{−20}/a` with `1/a ≤ 2^J = L^{log 2+o(1)}`.

**The claim "weaker than (Q)" is correct, and the Assessment is honest.** The first U prime is `≥ L^{10⁹} ≫ e^{σ_i}`, so
(A) is still a sub-spacing root-distribution statement.

## 2. Replays

All replays ran with `uv run --offline --no-project`, `ulimit -v 2000000`, `timeout ≤85`, in one process, in the scratch
directory `/tmp/quadrev.mBLYrS` (made with `mktemp -d`). Each ran in under 10 s and under 100 MB.

| check | result |
|---|---|
| Exponents for steps i=2..6 | `β>.98`, `σ_i<β<α_i<.99`, `δ_{i−1}<δ_i`, `η=o(δ_i)` and `.96,.9<α_i` all hold. The margin `α_i−β = .0025/2^{i−2}` is tiny, so the Ω constant in (5) depends on i, which is fine for fixed r. |
| (4) numerics | `𝒟(2)=I₀=.38629`, `𝒟′(2)=log 2`. The lower bound `I₀+.55δ_i` first holds around `w≈10^{100}` (it fails at `w=10^{30}`). This is "numerically vacuous", as in SMOOTH. |
| Littlewood–Offord | `log(4/√t) = −245 < −200` at `t=e^{500}/1000`. `2·binom(t,⌊t/2⌋)/2^t ≤ 4/√t` was verified for t<60. |
| `K^n ≤ 2^n (K)_n` for `K ≥ 2n` | verified for n<30 |
| Multiplier lemma `∑_{s≤S, ω(s)≤m}(s,H)/s ≤ #{e|H : ω(e)≤m}(1+log S)` | holds in 9 cases (S=3000, three H values, m=1..3) |
| **Toy (A) screen.** p=100000000129 (169 mod 840), g=1, E=1, P=5·11·13, q∈(13986, 27972] (1403 primes), `c ≤ 4·10⁶`, `a≈.27`, `2^J a≈2.1`, `H(P)=3054` | Single c-test primes r<400: 35 tests, max\|z\|=1.72, rms z=.85. q-class mod r × c-test at r: 7 cells, max\|z\|=1.46. `U=r₁r₂`: 27 tests, max\|z\|=2.52. **No structural bias.** This is toy-scale only and carries no asymptotic evidence. |

## 3. Stress points that I tried and that held

1. Could (A) be false because a q-mark and a U-test sit at the same prime? No: the q-digit and the c-digit at that prime
   are independent CRT coordinates, and the toy cells agree.
2. Could the §3 truncation be invalid off the event? No: all terms are positive.
3. Could the union-profile substitution lose the `.3` floor? Regularity supplies it.
4. Do the powers of D leak in the Hölder step? They cancel exactly. The reserve is needed only in the `K < 2n` case, where
   it suffices.
5. Could (B)'s `exp(w^1.05)` be too generous? The available room is `O(nw^.96) = w^1.06`, and the margin is real.
6. Are there repeated P's with distinct s? Their resultant is the constant `64pf(s²−s′²)`, which no medium prime divides.

## 4. Required fixes, by location

1. **§0 Label and pin.** Re-pin SMOOTH to `2529f68c6` (the reviewed version, integrated at `2bf51d878`) instead of
   `cc2067698`.
   * I diffed the two. The cited numbers (2)–(5), §3 (6), (7)–(8), (11), (17), §§5 and 7 are unchanged; only notation and
     wording changed.
   * SMOOTH's (Q) now carries an explicit `C_Q`, and its §3 now assumes `D ≤ L` and asserts (6) only in the independent
     model. QUADRATIC's uses are consistent with both, but say so.
2. **§0 Label: missing inputs.** "SMOOTH §§1–4's other inputs" omits several things the proof uses:
   * (17) from SMOOTH §6;
   * the resultant/no-common-root argument from §5, reused in §3;
   * §7's c-choice, g-pigeonhole and lock (CHARGE §3);
   * the MESH launch quota `j=⌊hw⌋`, which gives `t_v ≥ 1−1/(hw)`.

   List them, or point to SMOOTH 2529's input bullet list wholesale.
3. **§1, quantifiers for (A) and (B).** State them explicitly. Both are assumed at the fixed p, uniformly over:
   * steps `2≤i≤r`, keys f, `g|D_{i−1}` and incoming profiles t;
   * profiled P, comparable tag tuples, and s with `ω(s) ≤ w^.7`;
   * the O(1) dyads;
   * every class `v mod K` produced by the §3 expansions (≤100w marks, or ≤100nw), and every admissible U.

   Also state that (B) is for exactly `n = ⌈w^.1⌉` distinct tags, and that its threshold is on the progression modulus K.
4. **Notation clashes.**
   * §4's `λ=ρ_g(r)/r` clashes with SMOOTH's `λ=log 2`. Use SMOOTH 2529's θ.
   * `K(c,q)` collides with the modulus K and with `K₀`. SMOOTH renamed its own count to ℛ(c) for this reason; use ℛ or 𝒦
     here.
   * The moment order k clashes with the level k (SMOOTH §1/§7), and the threshold T with the type T. Rename or flag them.
5. **§0 Scope.** Add SMOOTH's "numerically vacuous" caveat. For example, (4) here needs `η=o(δ_i)`, which takes effect only
   around `w ≈ 10^{100}` by the replay above.
6. **§4, one line.** Give the explicit sign choice `ε_v=sign(u_v−a−1)` and the comparison `O(w^.4) = o(T)`.
7. **§0/§8-style Assessment, recommended.** Say whether (A)+(B) are comparable with SMOOTH's (MT). I believe they are
   incomparable: (A) is two-sided at precision `e^{−w^.99}` against the empirical base, while (MT) bounds concentration.
   That belief is unchecked, so state it as such.
   * **Wording risk:** the commit message says "trade two-sided AP discrepancy". (A) is **still two-sided** (an absolute
     value), but relative to the empirical base. The WAVES line must not call it one-sided.
8. **§0 Review.** Record this review, its coverage and the fact that the §2 grid lemma was checked at line level. Its label
   can then read "PROVED (internal), rel. BT/GRH as stated".

None of these changes a deduction.

## 5. Falsifier screens

The note's screens F1–F4 are the same as SMOOTH's and are appropriate. p stays fixed, and nothing makes a prediction at
131, 241, 4545, 409, 2521 or 3361. The toy screen did not fail.

## Appendix: toy (A) screen core (replayable)

```
p = first prime ≥1e11+1 in {1,121,169,289,361,529} mod 840  → 100000000129
F(c)=c²+4p, P=5·11·13 (split), roots mod P: 8; Q=int(1e7/P), q prime in (Q,2Q]
pairs = {(q,c): c≤4e6, c≡root mod q (Tonelli), c≡root mod P (CRT)}; H(P)=3054
for test prime r∤P: z=(#{pairs: r|F(c)} − ρ(r)/r·H)/sqrt(var)
```
