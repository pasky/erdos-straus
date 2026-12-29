# Hostile review — z132 QUADRATIC (`0943ee971:notes/z132/QUADRATIC.md`)

Reviewer: Claude Opus (cross-lab; the note is Astra-authored). Read against `cc2067698:notes/z132/SMOOTH.md`, with spot
reads of `471e59584:notes/z131/MESH.md`. The diff `040e3d049..0943ee971` touches only the note: there are no lane scripts
or data to replay.

**Verdict: ACCEPT-WITH-FIXES.** Triage NULL is confirmed. I found no mathematical error in §§1–6 at the depth I checked.
I also found no hidden two-sided AP input beyond (A) and SMOOTH's declared inputs. Every fix below is about form or scope,
not about whether the reduction is valid. No CLAIMED proof, and no major flaw.

## 1. What the note actually achieves (turn by turn against SMOOTH)

| SMOOTH step | what (Q) did there | QUADRATIC replacement | input still needed |
|---|---|---|---|
| (13) one label, (18) bad-output tail | two-sided additive discrepancy `L^−1000` on Bonferroni exact-list cells, compared to the **model** | §3 positive q-mark majorant (3), then a 2k-th moment of the signed block deviation `Z_ε`, then Markov (§4 (5)) | **(A)**: two-sided, but relative to the **empirical** H(P); relative error `exp(−w^.99)`; c-classes only via products U of ≤2w^.99 medium primes. Base `H(P)≪M(P)` is proved (§2, BT plus grid lemma) |
| (19)–(20) two labels, Cauchy, tilt | two-sided (Q) at `R=[P,P′]` | n-th factorial moment with `n=⌈w^.1⌉` distinct tags, (6); Hölder in §6; tilt only in the `K<2n` branch | **(B)**: one-sided, loss `exp(w^1.05)`; needed only when `K>exp(.5w^1.05)` and `RQ/X>exp(.5w^1.05)`; the other ranges are proved in §2 |
| diagonal | single-label count plus tilt | `K(c,q)<2n` branch plus the same tilt (§6) | none new |

There are real gains. The q-asymptotic is never needed to cancel main terms. The crowded side becomes truly one-sided and
crude. The `exp(O(w))` harmonic mass of unobserved primes is affordable because only its n-th root enters (§5 end).

There are also limits, which the note's own Assessment states.
* For a single extra medium prime `r≥L^{10⁹}`, (A) is already the large-discriminant root-equidistribution problem.
  Per q the expected count is `≍exp(σ_i)/r≪1`, so cancellation must come from varying `z_q` with q. No new mechanism is
  offered for that.
* (B) is **not** a sub-case of "(Q) at two labels". It involves lcms R of `w^.1` labels and q-moduli with up to `100nw`
  marked primes and `k₀≤4DS^n`. It does follow from SMOOTH's (Q) as stated (all moduli ≤Z; I checked
  `R≤exp(2w^{1.1}L/exp(w^.98))≤Z=exp(L/exp(.9w^.98))`). So "weaker than (Q)" holds as an implication, but not in every
  parameter: (B) needs more labels than SMOOTH's argument ever used. §0 should say this (Fix 2).

## 2. Hidden two-sided AP input?

I traced every place where a count is subtracted or a lower bound is used.
* **§3 (3)** has nonnegative coefficients only. The truncation removes nonnegative terms, so it remains a majorant
  everywhere. The mean uses the GRH block masses of SMOOTH §2 (declared). It needs no lower bound.
* **§4** is the only signed expansion. Its two-sided content is exactly (A), at `U≠1`. The `U=1` term is charged nothing
  (identical on both sides). `H(P)≪M(P)` is one-sided (BT plus grid lemma).
* **§5** uses (3) (positive), then (B) or the easy ranges (upper bounds), then (7). (7) uses SMOOTH §3's matrix count,
  which uses BT and block masses and is one-sided. No subtraction.
* **§6:** the lower bounds come only from SMOOTH §4's forward supply. Its signed part (10) uses INTERSECT (9) and
  SIDESTEP (4) (Hughes internals, declared in the Label). It does not use (Q). Hölder needs only an upper bound on the
  n-th moment.

So the two-sided content is (A) plus the declared z131 inputs. The commit subject ("trade two-sided AP discrepancy …") can
be read as removing two-sidedness altogether. §0 should say explicitly that (A) is still a two-sided progression estimate
(Fix 1).

## 3. Line-by-line checks of the main deductions

**§1 (sufficiency from (Q)).**
* Summing (Q) over the `WΛ(W)` classes modulo `EW` gives error `L^{−999}M(W)`, which is far below `exp(−w^.99)M(PU)` ✓.
* Modulus sizes: `EPU, ER, K ≤ Z` ✓.
* The q range is inside (Q)'s range ✓.
* `(K,P)=1` for one tag: at `r|P` we get `(1)≡1+64pfs²≢0` by the omission ✓. Each hit class is a unit, since
  `y²≡1` is excluded by the same omission ✓.
* The s-restriction `ω(s)≤w^.7` deletes `≤S log S/2^{w^.7}=o(S/log S)` values of s ✓. I accept the claim that SMOOTH
  §4's pairwise variance bounds are absolute per pair, but I did not re-derive SMOOTH §4.

**§2.**
* Easy range 1: `H(R)≪XΛ(R)/E` by c-first CRT (ER≤X) with `O(1)` giant q per c. The ratio to M is `Lφ(K)` ✓.
* Easy range 2: BT in q (`K≤p^{o(1)}`), then CRT endpoint `RΛ(R)` per q, giving `M(1+ERQ/X)` ✓. Here `E=exp(o(w))` ✓.
* CRT subset-sum structure: **replayed exactly**. In a toy with rational arithmetic (p=10007, g=3, E=5, four medium
  primes, one U prime, five q), all 320 translate-plus-subset-sum points are roots modulo qPU. They are distinct and give
  all of them. The shift formula `[2z_l(EqU(P/l))^{−1}]_l/l` is correct.
* Grid lemma, checked by hand:
  * Translation along an integral null vector makes an out-of-span row conditionally Haar, so the term vanishes ✓.
  * Rank k gives a mixed moment `≤2^m a^k`: drop t rows, lose ≤t in rank, gain `a^t` ✓.
  * Column-space count `(1+2^m)^m`, and `|V∩{0,1}^m|≤2^k` ✓.
  * Large d: the bound is `≤exp(−700w)` ✓.
  * Small d: every basis row occurs in some dependent expression (otherwise that row is outside the span of the others).
    So some dependent row has `t≥k/d>2C/1000−1` coefficients. Erdős–Littlewood–Offord then gives `≤4/√t<e^{−200}`
    (needs `log t>402.8`; have `≥493`) ✓.
  * Markov `ε^{−m}≤e^{3w}`, union over `L^6` arcs, `J∼w`: exceptional proportion `≤L^{−20}` ✓.
  * Coupling, mesh `L^{−3}` versus `a≥L^{−.7}`, and transfer of the exceptions to primes by BT modulo `K·P_med` ✓.
  * The exceptions cost relatively `L^{−20}/a`, with `1/a≤2^J=L^{log2+o(1)}` ✓.
  * Position is arbitrary, so no hypothesis on `z_q` is needed — this is the key point, and it is correct ✓.
* Toy normalization (p≈10¹¹, three medium primes): H/main = 1.08. This is only a sanity check of `M`'s shape, not
  asymptotic evidence.

**§3.**
* Tilt `z_v=max(1,t_v)`: dividing by `∏z_v^{lhwt_v}` gives `exp(−lhw𝒟(t_v))` exactly for `t_v≥1` ✓.
* For `t_v<1` the loss is `≤N/(hw)` per tag, by the invariant `t_v≥1−1/(hw)`. **Checked in MESH:** `W>0⇒t_i≥a=⌊hw⌋/(hw)`
  (MESH line 64) ✓. At later landings `u_v≥a>1` ✓.
* Block-mass errors `≤(100/h)·O(w^.4)=O(w^.5)` ✓.
* The two tag quadratics have no common root, so the resultants are nonzero with log size `O(L)` ✓.
* Exceptional primes cost `n³L·exp(O(n log w))/L^{10⁹}` ✓.
* The class at `k₀` is unique: `lcm(4Ds_a)=4D·lcm(s_a)` ✓.

**§4.**
* (4): `𝒟′(2)=log2`, `I₀=2log2−1` (replayed). `(1−η)(I₀+.693δ)−O(δ/log w)≥I₀+.55δ`, because `η=w^{−.02}=o(δ_i)` ✓.
* Threshold T: `∑_v|ω′_v−hw|>wδ/(log w)²` minus `O(w^.6)` mass error ✓.
* `𝔼Z^{2k}≤(C₁kw)^k` via cosh at `λ=√(k/w)≤1` ✓.
* Expansion error: `λ^d+2^dλ`, partitions `(2k)^{2k}`, giving `e^{−w^.99+O(k log w)}M(P)` ✓.
* (A) is used only with `≤2k≤2w^.99` primes ✓.
* `T²/(kw)=w^{α_i−β}/(4(log w)^4)` ✓.
* The sum over tags uses (17) and `β>.98` ✓.
* Exponent bookkeeping was replayed for i=2..8 (`β>.98`, `σ_i<β<α_i<.99`, `δ_{i−1}=o(δ_i)`, `log D=o(wδ_i)`,
  `α_i≥.96`). All pass.

**§5.**
* `a≤y_v≤u_v`, and I is monotone on `[1,∞)` ✓.
* Multipliers: `∑_{s≤S}(s,H)/s≤τ(H)(1+log S)`. Numerically the ratio is ≤0.79 over 200 random (H,S). Only divisors with
  ≤w^.7 distinct primes survive, giving `exp(O(nw^.7 log w))` ✓.
* (7):
  * `Δ(y)≤I(y)` by the `H_a` identity (replayed) ✓.
  * The `max(1,·)` term is absorbed by `e^{−.3nw}` since `log D=o(w)`. This is why the `.3` floor is needed, and it is
    correctly placed ✓.
  * Fibres of a unit-group homomorphism are cosets, so prescribed nonzero ratio centres keep the `φ(D)^{−k′}` fraction ✓.
* Assembled (6) is `X/(ED^n)·exp(−nwI+O(nw^.96))`, with `w^1.05=O(nw^.95)` ✓.
* Heuristic consistency: the average `K≈e^{w(I′−I)−B}/D` gives the same order for (6) ✓.

**§6.**
* Case `K<2n`: lose `O(n)`, and the tilt gives `wI+log D≤wI′` ✓.
* Case `K≥2n`: `K^n≤2^n(K)_n`. Hölder gives `N₂^n/∑K^n`, the `D^n` cancels, and the result is
  `(X/E)exp(−(n/(n−1))(wI′+B_i+O(σ_i+w^.96)))`. Here `wI′/(n−1)=O(w^.9)` and `B_i=O(w^{α_i})` ✓.
* The selected tuples are a subset of those counted in `K(c,q)` ✓.
* (Q) is used nowhere else in SMOOTH (§§2–4 are (Q)-free), so the substitution is complete ✓.

## 4. Required fixes (by location)

1. **§0 Result and commit wording.** State explicitly that (A) is still a **two-sided** progression estimate (an absolute
   difference to `Λ(U)H(P)`), and that only (B) is one-sided. Add one clause that (A) at a single extra medium prime is
   already the large-discriminant problem (now only in the Assessment).
2. **§0 Result / §1 (B).** Say that (B) involves lcms of `n=⌈w^.1⌉` labels and q-moduli with up to `100nw` marked primes
   and `k₀≤4DS^n`. This is a larger configuration than SMOOTH's two-label use. (B) follows from (Q) as stated but not
   from a two-label (Q).
3. **§1 (A),(B): quantifiers.** Say "uniformly in t, f, g, the tags, the dyads and every (K,v) produced by (3)".
   * For (A), note that U may contain primes of K (they occur in §4's `Z_ε`).
   * State that §2's (2) excludes such U, so (2) is not even a partial range of (A) at those primes.
4. **§0 wording.** "loss `exp(w^1.05)`, not even a fixed log power" can be misread. Write
   "`exp(w^{1.05})=L^{w^{.05}}`, larger than any fixed power of L".
5. **Notation clashes** (readability, not validity):
   * `a` is the arc length in §2 and `j/(hw)` in §4;
   * `k` is a rank (§2), a moment order (§4) and SMOOTH's level;
   * `K` is a modulus and a count (flagged in the note), and `K₀` is the band count;
   * `l` is a prime in §2 and a count in §3;
   * `c₀` clashes with SMOOTH (7).

   Rename at least the §2 arc length.
6. **§2.** Mark that the GRH asymptotic (2) is a side result, not used in §§4–6. The chain needs only `H(P)≪M(P)`.
7. **Optional sharpening (§4).** (A) is used only with `≤2⌊w^β⌋` primes, and an error `exp(−Cw^β log w)` would suffice.
   Stating this pins the minimal requirement.
8. **§0 Review line.** Point to this file.

## 5. Coverage and what was not checked

* **Checked:** all of §§1–6 line by line at the level above; the grid lemma in full; the MESH launch quota.
* **Replays** (scratch `mktemp -d`, uv plus sympy, under 90 s, under 1 GB):
  * exact CRT subset-sum structure;
  * the multiplier divisor-sum bound;
  * the Littlewood–Offord constants;
  * the `𝒟` and `H_a` identities;
  * exponent bookkeeping for i=2..8;
  * a toy H/main normalization;
  * a toy subset-sum arc discrepancy (`2^Ja=256`; sup relative deviation is Poisson-like, consistent with no structure).
* **Not checked:**
  * SMOOTH §4's forward supply under the s-restriction (accepted from its absolute pairwise bounds);
  * SMOOTH §3 / MESH §4 matrix counting beyond its structure (the differing-centre adaptation in §5 was checked only at
    the level of fibres and pivot intervals);
  * CHARGE locks;
  * the external inputs (INTERSECT, SIDESTEP, the Hughes internals, GRH);
  * the F1–F4 screens beyond reading (no predictions are made).
* No numerical test of (A) or (B) at realistic scales is possible.

**Triage:** NULL (a conditional reduction to weaker-in-error, still unproved inputs; the obstruction is unchanged).
STATUS delta: none. Label as stated (CONDITIONAL on (A),(B) plus the SMOOTH/z131 inputs). §2's base is PROVED relative
to BT and elementary inputs.
